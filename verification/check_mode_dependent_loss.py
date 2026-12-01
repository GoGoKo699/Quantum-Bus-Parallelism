"""Check mode selection, priced area directions and heterogeneous closed pulses."""

import math

import numpy as np
from scipy.integrate import simpson, solve_ivp

from check_noisy_matching import check_channel, schedule
from check_spectral_frontier import difference_spectrum


def select_modes(pairs, force, rates, error):
    ordered = sorted(rates)
    size = min(
        range(1, len(ordered) + 1),
        key=lambda count: duration_scale(pairs, force, ordered, error, count),
    )
    return ordered[:size]


def duration_scale(pairs, force, ordered, error, count):
    return max(
        math.sqrt(1 + pairs / count) / force,
        ordered[count - 1] * pairs / (force**2 * error),
    )


def priced_slots(rates, duration, price, harmonics):
    slots = []
    for mode, rate in enumerate(rates):
        for harmonic in range(1, harmonics + 1):
            base = harmonic * math.pi / duration
            frequency = math.sqrt(base**2 + rate**2 / 4 + price * rate)
            slots.extend((2 * frequency, mode, harmonic, sign, quadrature)
                         for sign in (1, -1) for quadrature in (1, 1j))
    return sorted(slots, key=lambda slot: slot[0])


def check_slot_counts():
    rate_profiles = ((0,), (3, 3), (0, .005, .04, .9), (12, 0, 1, 70, .002))
    count = 0
    minimum_relative_geometric_mean = math.inf
    for rates in rate_profiles:
        for duration, price in ((.3, 0), (1.8, .2), (4.7, 15), (20, 130)):
            slots = priced_slots(rates, duration, price, 64)
            costs = np.array([slot[0] for slot in slots])
            for pairs in (1, 4, 5, 16, 17, 61, 127, 256):
                first = costs[:pairs]
                relative = first / first[-1]
                np.testing.assert_array_less(np.arange(1, pairs + 1) / (2 * pairs),
                                             relative + 1e-13)
                geometric_mean = math.exp(np.log(relative).mean())
                assert geometric_mean >= 1 / (2 * math.e)
                minimum_relative_geometric_mean = min(minimum_relative_geometric_mean,
                                                      geometric_mean)
                count += 1
    return count, minimum_relative_geometric_mean


def check_priced_paths():
    duration, price = 1.6, 2.3
    rates = np.array([0.0, 0.33, 1.3])
    slots = priced_slots(rates, duration, price, 4)[:17]
    time = np.linspace(0, duration, 8193)
    rng = np.random.default_rng(20261025)
    path = np.zeros((len(time), len(rates), 12), dtype=complex)
    derivative = np.zeros_like(path)
    area, priced_cost = np.zeros((12, 12)), 0.0

    for cost, mode, harmonic, sign, quadrature in slots:
        vector = rng.normal(scale=.2, size=12)
        frequency = cost / 2
        base = harmonic * math.pi / duration
        phase = np.exp(1j * sign * frequency * time)
        sine = np.sin(base * time)
        scale = math.sqrt(2 / (duration * frequency)) * quadrature
        shape = scale * phase * sine
        slope = scale * phase * (base * np.cos(base * time) + 1j * sign * frequency * sine)
        path[:, mode, :] += shape[:, None] * vector
        derivative[:, mode, :] += slope[:, None] * vector
        area += sign * np.outer(vector, vector)
        priced_cost += cost * (vector @ vector)

    measured_area = simpson(np.einsum('tmi,tmj->tij', path.conj(), derivative),
                            x=time, axis=0).imag
    physical_force = derivative + rates[None, :, None] * path / 2
    measured_cost = simpson(np.sum(abs(physical_force)**2
                                   + price * rates[None, :, None] * abs(path)**2,
                                   axis=(1, 2)), x=time)
    singular_values = np.linalg.svd(measured_area[:6, 6:], compute_uv=False)
    cross_block_bound = 2 * singular_values @ np.array([slot[0] for slot in slots[:6]])
    assert cross_block_bound <= measured_cost + 1e-10
    area_residual = float(np.max(abs(measured_area - area)))
    cost_residual = abs(priced_cost - measured_cost)
    assert area_residual < 1e-9
    assert cost_residual < 1e-8
    assert np.max(abs(path[[0, -1]])) < 1e-12

    grid_errors = []
    for rate in rates:
        weight = rate**2 / 4 + price * rate
        coarse = difference_spectrum(120, duration, weight)['max_relative_error']
        fine = difference_spectrum(240, duration, weight)['max_relative_error']
        assert fine < coarse / 3
        grid_errors.append(fine)
    return len(rates), area_residual, cost_residual, max(grid_errors)


def make_pulses(pairs, modes, offset):
    pulses = []
    occupied_tones = set()
    for pair in range(pairs):
        mode = pair % modes
        first = offset + 3 * (pair // modes)
        tones = np.arange(first, first + 3)
        weights = np.array([1, -2, 1]) / math.sqrt(96 * (first + 1))
        assert not any((mode, int(tone)) in occupied_tones for tone in tones)
        occupied_tones.update((mode, int(tone)) for tone in tones)
        pulses.append((mode, tones, weights))
    return pulses


def check_schedules():
    profiles = (
        (0,), (0.03,) * 4, (0,) * 5, (0.003, 0.003, 0.007, 0.9),
        (0.03, 0.001, 0.001, 0.004, 5.0), (0.002, 0.004, 0.01, 1e6),
    )
    ratios = []
    for pairs in (1, 3, 12, 44):
        for rates in profiles:
            for force, error in ((0.9, 0.25), (1.6, 0.03)):
                selected = select_modes(pairs, force, rates, error)
                modes = len(selected)
                offset, time = schedule(pairs, modes, force, selected[-1], error)
                scale = duration_scale(pairs, force, selected, error, modes)
                assert time <= 18 * scale
                exposures = []
                for mode, tones, weights in make_pulses(pairs, modes, offset):
                    rate = selected[mode]
                    assert abs(weights.sum()) < 1e-14
                    assert abs((tones - tones[0]) @ weights) < 1e-14
                    np.testing.assert_allclose(2 * math.pi * tones @ weights**2,
                                               math.pi / 8, atol=1e-14, rtol=0)
                    angular = 2 * math.pi * tones / time
                    peak_bound = np.sum(abs((rate / 2 + 1j * angular) * weights))
                    assert peak_bound <= force
                    exposures.append(rate * time * (weights @ weights))
                x = np.array(exposures)
                assert np.all(np.exp(-2 * x) >= 3 / 4)
                error_from_product = -math.expm1(np.log1p(np.expm1(-8 * x) / 2).sum())
                assert error_from_product <= 4 * x.sum() + 1e-15 <= 3 * error / 4 + 2e-15
                ratios.append(error_from_product / error)

    # The two-population profile chooses opposite ends as the lossy rate crosses over.
    pairs, force, error = 256, 1, .02
    assert len(select_modes(pairs, force, [0] + [.0001] * 63, error)) == 64
    assert select_modes(pairs, force, [.01] * 63 + [0], error) == [0]
    assert select_modes(20, 1, [0.001, 0.002], .2) == select_modes(
        20, 1, [1e10, 0.001, 0.002], .2
    )
    assert len(select_modes(50, 1, [0, 0, 0], .2)) == 3
    return len(ratios), max(ratios)


def check_integrated_pulse(pairs, rates):
    force, error = 4.0, .1
    selected = select_modes(pairs, force, rates, error)
    assert len(selected) == len(rates)
    offset, duration = schedule(pairs, len(selected), force, selected[-1], error)
    pulses = make_pulses(pairs, len(selected), offset)
    pair_rates = np.array([selected[mode] for mode, _, _ in pulses])
    time = np.linspace(0, duration, 4097)

    def derivatives(t):
        paths = []
        slopes = []
        for _, tones, weights in pulses:
            omega = 2 * math.pi * tones / duration
            rotation = np.exp(1j * omega * t)
            paths.append(rotation @ weights)
            slopes.append(rotation @ (1j * omega * weights))
        return np.array(paths), np.array(slopes)

    def damped_motion(t, state):
        target_path, slope = derivatives(t)
        paid_force = slope + pair_rates * target_path / 2
        return paid_force - pair_rates * state / 2

    integrated = solve_ivp(damped_motion, (0, duration), np.zeros(pairs, dtype=complex),
                           t_eval=time, rtol=2e-11, atol=2e-13)
    assert integrated.success, integrated.message
    actual = integrated.y.T
    derivative = np.array([damped_motion(t, state) for t, state in zip(time, actual)])
    target = np.array([derivatives(t)[0] for t in time])
    displacement_residual = float(np.max(abs(actual - target)))
    assert displacement_residual < 1e-9
    assert np.max(abs(actual[-1])) < 1e-10

    mode_indices = np.array([mode for mode, _, _ in pulses])
    same_mode = mode_indices[:, None] == mode_indices[None, :]
    area = same_mode * simpson(actual.conj()[:, :, None] * derivative[:, None, :],
                               x=time, axis=0).imag
    gram = same_mode * pair_rates[:, None] * simpson(
        actual.conj()[:, :, None] * actual[:, None, :], x=time, axis=0
    )
    exposures = np.array([selected[mode] * duration / (16 * (tones[0] + 1))
                          for mode, tones, _ in pulses])
    np.testing.assert_allclose(area, math.pi * np.eye(pairs) / 8, rtol=0, atol=2e-9)
    np.testing.assert_allclose(gram, np.diag(exposures), rtol=0, atol=1e-10)
    channel_residual = check_channel(np.diag(gram).real)
    return displacement_residual, channel_residual


def run_checks():
    counts, geometric_mean = check_slot_counts()
    modes, area, cost, spectrum = check_priced_paths()
    schedules, budget_fraction = check_schedules()
    integrated = [check_integrated_pulse(3, rates)
                  for rates in ((.002, .01), (0.0, .008))]
    return {
        'slot_count_cases': counts,
        'area_spectrum_modes': modes,
        'mixed_rate_schedules': schedules,
        'integrated_pulse_channels': len(integrated),
        'two_population_and_unused_mode_checks': True,
    }, {
        'heterogeneous_min_relative_geometric_mean': geometric_mean,
        'heterogeneous_priced_area_error': area,
        'heterogeneous_priced_cost_error': cost,
        'heterogeneous_max_finite_difference_relative_error': spectrum,
        'heterogeneous_max_error_budget_fraction': budget_fraction,
        'heterogeneous_integrated_displacement_error': max(item[0] for item in integrated),
        'heterogeneous_channel_optimization_residual': max(item[1] for item in integrated),
    }


if __name__ == '__main__':
    summary, diagnostics = run_checks()
    print(summary)
    for name, value in diagnostics.items():
        print(f'{name}: {value:.3e}')
