#!/usr/bin/env python3
"""Check smooth damped matching pulses and their whole-layer channel."""

import math

import numpy as np
from scipy.optimize import minimize


def schedule(pairs, modes, force, loss, error, bandwidth=None):
    filling = math.ceil(pairs / modes)
    if bandwidth is None:
        offset = math.ceil(max(filling, 4 * (loss * pairs / (force * error)) ** 2))
        time = 6 * math.sqrt(offset) / force
    else:
        assert bandwidth >= 32 * math.pi * loss * pairs / error
        time = max(16 * math.sqrt(filling) / force,
                   128 * loss * pairs / (error * force**2),
                   32 * math.pi * filling / bandwidth)
        offset = math.ceil(max(filling, loss * pairs * time / error))
    return offset, time


def check_schedule(pairs, modes, force, loss, error, bandwidth=None):
    offset, time = schedule(pairs, modes, force, loss, error, bandwidth)
    coefficients = {}
    for pair in range(pairs):
        first_tone = offset + 3 * (pair // modes)
        amplitude = 1 / math.sqrt(96 * (first_tone + 1))
        pair_coefficients = {}
        for tone, weight in enumerate((1, -2, 1), start=first_tone):
            key = (pair % modes, tone)
            assert key not in coefficients
            pair_coefficients[tone] = coefficients[key] = amplitude * weight
        assert abs(sum(pair_coefficients.values())) < 1e-14
        # Work in relative frequencies to avoid cancellation at large offsets.
        first_moment = sum((t - first_tone) * a for t, a in pair_coefficients.items())
        assert abs(first_moment) < 1e-14
        actual_area = 2 * math.pi * sum(t * a**2 for t, a in pair_coefficients.items())
        np.testing.assert_allclose(actual_area, math.pi / 8, atol=1e-14, rtol=0)
        actual_gram = time * sum(a**2 for a in pair_coefficients.values())
        np.testing.assert_allclose(actual_gram, time / (16 * (first_tone + 1)), rtol=1e-14)
        peak_bound = sum(abs(complex(loss / 2, 2 * math.pi * t / time) * a)
                         for t, a in pair_coefficients.items())
        assert peak_bound <= force
        if bandwidth is not None:
            assert 2 * math.pi * (first_tone + 2) / time <= bandwidth
    x = loss * time / (16 * (offset + 3 * (np.arange(pairs) // modes) + 1))
    assert np.all(np.exp(-2 * x) >= 3 / 4)
    channel_error = -math.expm1(np.log1p(np.expm1(-8 * x) / 2).sum())
    fraction = 3 / 4 if bandwidth is None else 1 / 4
    assert channel_error <= 4 * x.sum() + 1e-15
    assert 4 * x.sum() <= fraction * error + 1e-15
    return channel_error / error


def check_channel(exposures):
    gram = np.ones((1, 1))
    levels = np.array([2, 0, -2])
    for exposure in exposures:
        pair_gram = np.exp(-exposure * (levels[:, None] - levels[None, :])**2 / 2)
        gram = np.kron(gram, pair_gram)
    size = len(gram)
    optimizer = minimize(
        lambda p: p @ gram @ p, np.full(size, 1 / size),
        jac=lambda p: 2 * gram @ p, bounds=[(0, 1)] * size,
        constraints=({'type': 'eq', 'fun': lambda p: p.sum() - 1,
                      'jac': lambda p: np.ones(size)},),
        method='SLSQP', options={'ftol': 1e-13},
    )
    assert optimizer.success, optimizer.message
    exact_error = 1 - np.prod((1 + np.exp(-8 * np.array(exposures))) / 2)
    direct_error = 1 - optimizer.fun
    # The product superposition of the two endpoint labels witnesses the bound.
    state = np.ones(1)
    for _ in exposures:
        state = np.kron(state, np.array([1, 0, 1]) / np.sqrt(2))
    difference = np.outer(state, state) * (1 - gram)
    witness_error = np.abs(np.linalg.eigvalsh(difference)).sum() / 2
    residual = max(abs(exact_error - direct_error), abs(exact_error - witness_error))
    assert residual < 1e-9
    return residual


def run_checks():
    ratios = []
    for pairs in (1, 5, 32, 101):
        for modes in (1, 3, 128):
            for loss in (0, 0.001, 0.29, 2):
                for error in (0.007, 0.25):
                    force = 0.7 + modes / 100
                    ratios.append(check_schedule(pairs, modes, force, loss, error))
                    cap = max(force / 6, 32 * math.pi * loss * pairs / error)
                    ratios.append(check_schedule(pairs, modes, force, loss, error, cap))

    channel_cases = ((0,), (0.023,), (0.14,), (0.003, 0.114), (0.14, 0.14),
                     (0.01, 0.04, 0.08))
    residual = max(check_channel(case) for case in channel_cases)
    return {'schedules': len(ratios), 'channel_cases': len(channel_cases)}, {
        'smooth_matching_max_error_budget_fraction': max(ratios),
        'smooth_matching_channel_optimization_residual': residual,
    }


if __name__ == '__main__':
    summary, diagnostics = run_checks()
    print(summary)
    print(diagnostics)
