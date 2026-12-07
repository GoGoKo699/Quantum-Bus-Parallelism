"""Verify the two occupation caps on closed pulses and the mode-count crossover."""

import math
from itertools import product

import numpy as np
from scipy.integrate import simpson

from check_mode_dependent_loss import duration_scale, make_pulses


def check_occupation(pairs, rates, modes, cap, averaged, force=1.0, error=0.2):
    """Compare the analytic maxima to direct occupation of every spin branch."""
    counts = np.bincount(np.arange(pairs) % modes, minlength=modes)
    occupation_offset = (pairs if averaged else 2 * (counts @ counts)) / (3 * cap)
    offset = math.ceil(max(max(counts), occupation_offset,
                           4 * (rates[modes - 1] * pairs / (force * error))**2))
    duration = 6 * math.sqrt(offset) / force
    pulses = make_pulses(pairs, modes, offset)
    peak_amplitudes = np.zeros(modes)
    mean_peak = 0.0
    exposures = []
    signs = np.array(list(product((-1, 1), repeat=2 * pairs)))
    paired_signs = signs[:, :pairs] + signs[:, pairs:]
    # The grid includes the analytic maximizing instant T/2.
    times = np.linspace(0, duration, 33)
    displacements = np.zeros((len(times), len(signs), modes), complex)
    for r, (mode, tones, weights) in enumerate(pulses):
        frequencies = 2 * math.pi * tones / duration
        assert max(frequencies) <= 8 * math.pi * offset / duration + 1e-12
        paid_coefficients = (rates[mode] / 2 + 1j * frequencies) * weights
        assert sum(abs(paid_coefficients)) <= force
        np.testing.assert_allclose(2 * math.pi * tones @ weights**2, math.pi / 8)
        path = np.exp(1j * times[:, None] * frequencies) @ weights
        assert max(abs(path[[0, -1]])) < 1e-12
        displacements[:, :, mode] += np.outer(path, paired_signs[:, r])
        peak_amplitudes[mode] += 8 * weights[0]
        mean_peak += 32 * weights[0]**2
        exposures.append(rates[mode] * duration * (weights @ weights))
    occupations = np.sum(abs(displacements)**2, axis=2)
    peak = peak_amplitudes @ peak_amplitudes
    residual = max(abs(occupations.max() - peak),
                   abs(occupations.mean(axis=1).max() - mean_peak))
    assert residual < 1e-11
    assert (mean_peak if averaged else peak) <= cap + 1e-12
    assert mean_peak <= peak + 1e-12
    x = np.array(exposures)
    assert np.all(np.exp(-2 * x) >= 3 / 4)
    channel_error = -math.expm1(np.log1p(np.expm1(-8 * x) / 2).sum())
    assert channel_error <= error
    return peak, mean_peak, channel_error, residual


def check_mode_crossover():
    for pairs in (16, 81, 256):
        error, force = .2, 1
        rates = [0] + [force * error / pairs**.25] * (pairs - 1)
        scales = [duration_scale(pairs, force, rates, error, q)
                  for q in range(1, pairs + 1)]
        capped = [max(value, pairs / (force * math.sqrt(q)))
                  for q, value in enumerate(scales, start=1)]
        np.testing.assert_allclose(min(scales), math.sqrt(1 + pairs))
        np.testing.assert_allclose(capped[0], pairs)
        np.testing.assert_allclose(min(capped), pairs**.75)
        assert capped[-1] == min(capped)


def check_mixed_drives():
    """Test the subset-phase and projection estimates on simultaneous mixed-mode drives."""
    rng = np.random.default_rng(73)
    pairs, modes = 3, 4
    rates = np.array([0, .03, .9, 4.0])
    selected = np.array([False, False, True, True])
    time = np.linspace(0, 1, 1025)
    shape = (3, modes, 2 * pairs)
    coefficients = rng.normal(size=shape) + 1j * rng.normal(size=shape)
    paths = np.zeros((len(time), modes, 2 * pairs), complex)
    slopes = np.zeros_like(paths)
    for n, coefficient in enumerate(coefficients, start=1):
        frequency = 2j * math.pi * n
        rotation = np.exp(frequency * time)[:, None, None]
        paths += (rotation - 1) * coefficient
        slopes += frequency * rotation * coefficient
    paid = slopes + rates[None, :, None] * paths / 2
    subpath, subpaid = paths[:, selected], paid[:, selected]
    integrand = np.sum(subpath[:, :, :pairs].conj() * slopes[:, selected, pairs:], axis=1)
    areas = simpson(integrand.imag, x=time, axis=0)
    two_orientations = np.sum(subpath[:, :, :pairs].conj() * subpaid[:, :, pairs:] +
                              subpath[:, :, pairs:].conj() * subpaid[:, :, :pairs], axis=1)
    symmetric = simpson(two_orientations.imag / 2, x=time, axis=0)
    np.testing.assert_allclose(areas, symmetric, atol=1e-10, rtol=0)
    exposure = simpson(np.sum(abs(subpath)**2, axis=(1, 2)), x=time)
    fluence = simpson(np.sum(abs(subpaid)**2, axis=(1, 2)), x=time)
    assert sum(abs(areas)) <= math.sqrt(exposure * fluence) / 2 + 1e-10

    signs = np.array(list(product((-1, 1), repeat=2 * pairs)))
    for path in paths[::64]:
        low = path[~selected]
        radius = np.linalg.norm(path @ signs.T, axis=0).max()
        assert np.linalg.norm(low, axis=0).sum() <= 2 * math.sqrt(2) * radius + 1e-12


def run_checks():
    cases = [(4, [0], 1, 1), (5, [0, .125], 2, .5),
             (3, [0, .08, .14, .4], 3, .125), (3, [0, 0, 0], 3, 40)]
    records = [check_occupation(*case, averaged) for case in cases
               for averaged in (False, True)]
    # The average-only schedule can exceed the peak cap, even though it attains the gate.
    assert records[1][0] > cases[0][3] > records[1][1]
    check_mode_crossover()
    check_mixed_drives()
    peak, mean, error, _ = records[2]
    return {
        'enumerated_schedules': len(records), 'time_samples_per_schedule': 33,
        'largest_spin_string_count': 1024, 'crossover_sizes': [16, 81, 256],
        'mixed_mode_phase_and_projection_checked': True,
        'five_pair_example': [round(float(value), 6) for value in (peak, mean, error)],
    }, {'peak_occupation_enumeration_error': max(r[3] for r in records)}


if __name__ == '__main__':
    print(run_checks())
