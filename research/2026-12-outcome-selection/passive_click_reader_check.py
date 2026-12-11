"""Check passive report timing and gain schedules for the finite-band detector."""

from itertools import product
from math import factorial

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import roots_legendre


def constant_coefficient(y):
    integral = y - 2 * (-np.expm1(-y)) + (-np.expm1(-2 * y)) / 2
    return 2 * integral / y**2


def best_constant_rate():
    def slope_sign(y):
        integral = y - 2 * (-np.expm1(-y)) + (-np.expm1(-2 * y)) / 2
        return y * (-np.expm1(-y)) ** 2 - 2 * integral

    return brentq(slope_sign, 1.5, 2.5)


def waiting_fraction(cap):
    root = brentq(lambda w: (w - 1) ** 2 + np.log(w) - cap, 1, 1 + np.sqrt(cap))
    return (root - 1) ** 2 / cap


def step_envelope(entrance, rate, duration, points, weights):
    if rate == 0:
        return entrance + duration, 0.0
    if duration == 0:
        return entrance, 0.0
    decay = np.exp(-rate * duration)
    evolution_times = duration * (points + 1) / 2
    r = entrance * np.exp(-rate * evolution_times) - np.expm1(-rate * evolution_times) / rate
    contribution = rate * duration * np.dot(weights, r**2)
    return entrance * decay - np.expm1(-rate * duration) / rate, contribution


def envelope(segments, points, weights):
    amplitude, result = 0.0, 0.0
    for duration, rate in segments:
        amplitude, contribution = step_envelope(amplitude, rate, duration, points, weights)
        result += contribution
    return result


def chain(sites):
    n = np.arange(sites, dtype=float)
    diagonal = 0.5 * (1 - 1 / ((2 * n + 1) * (2 * n + 3)))
    link = np.sqrt((n[:-1] + 1) * (n[:-1] + 2)) / (2 * (2 * n[:-1] + 3))
    return np.diag(diagonal) + np.diag(link, 1) + np.diag(link, -1)


def public_report(matrix, first_mark, segments, points, weights):
    marked = np.arange(len(matrix)) >= first_mark
    state = np.eye(len(matrix), dtype=complex)[0]
    result = 0.0
    for duration, rate in segments:
        generator = -1j * matrix - np.diag(rate * marked)
        if rate:
            sample_times = duration * (points + 1) / 2
            probabilities = np.array(
                [np.linalg.norm((expm(generator * t) @ state)[marked]) ** 2 for t in sample_times]
            )
            result += rate * duration * np.dot(weights, probabilities)
        state = expm(generator * duration) @ state
    np.testing.assert_allclose(result, 1 - np.vdot(state, state).real, atol=2e-13)
    return result


def check_optimal_controls(points, weights):
    reference = best_constant_rate()
    np.testing.assert_allclose(reference, 1.8926178, rtol=2e-6)
    np.testing.assert_allclose(constant_coefficient(reference), 0.38113866, rtol=1e-7)
    cases = 2
    for rate in np.geomspace(0.015, 45, 37):
        np.testing.assert_allclose(
            envelope(((1, rate),), points, weights), constant_coefficient(rate), rtol=2e-10
        )
        assert constant_coefficient(rate) <= constant_coefficient(reference) + 1e-12
        cases += 1
    random = np.random.default_rng(34155)
    for cap in (0.2, 0.5, 1, 2, 4, 8, 16):
        wait = waiting_fraction(cap)
        optimum = envelope(((wait, 0), (1 - wait, cap)), points, weights)
        assert 0 < optimum < 1
        for trial_wait in np.linspace(0, 1, 51):
            candidate = envelope(((trial_wait, 0), (1 - trial_wait, cap)), points, weights)
            assert candidate <= optimum + 1e-12
            cases += 1
        for _ in range(15):
            gains = random.uniform(0, cap, 5)
            candidate = envelope([(0.2, gain) for gain in gains], points, weights)
            assert candidate <= optimum + 1e-12
            cases += 1
    wait = waiting_fraction(2)
    np.testing.assert_allclose(wait, 0.624798420552, rtol=1e-10)
    np.testing.assert_allclose(
        envelope(((wait, 0), (1 - wait, 2)), points, weights),
        0.519047018013,
        rtol=1e-10,
    )
    return cases + 2


def check_physical_reader(points, weights):
    matrix = chain(8)
    g_squared = matrix[1, 0] ** 2
    np.testing.assert_allclose(g_squared, 1 / 18, rtol=1e-13)
    cases = 0
    for distance, gain in product((1, 2, 3), (0.2, 1, 4)):
        first_amplitude = np.prod(np.diag(matrix, 1)[:distance])
        expected = gain * first_amplitude**2 / (factorial(distance) ** 2 * (2 * distance + 1))
        errors = []
        for deadline in (0.02, 0.01, 0.005):
            measured = public_report(matrix, distance, ((deadline, gain / 2),), points, weights)
            ratio = measured / (deadline ** (2 * distance + 1) * expected)
            errors.append(abs(ratio - 1))
            cases += 1
        assert errors[2] < errors[1] < errors[0] < 0.08

    wait = waiting_fraction(2)
    two_schedules = (
        ((1, best_constant_rate()),),
        ((wait, 0), (1 - wait, 2)),
    )
    for schedule in two_schedules:
        bound = envelope(schedule, points, weights)
        for deadline in (0.4, 0.1, 0.02, 0.006):
            segments = [(deadline * width, rate / deadline) for width, rate in schedule]
            normalized = public_report(matrix, 1, segments, points, weights) / (g_squared * deadline**2)
            assert normalized <= bound + 1e-12
            if deadline == 0.006:
                np.testing.assert_allclose(normalized, bound, rtol=2e-6)
            cases += 1
    for gain in (0.1, 1, 10, 100):
        deadline = 2
        segments = ((0.8, gain), (1.2, gain / 5))
        result = public_report(matrix, 1, segments, points, weights)
        assert result <= g_squared * envelope(segments, points, weights) + 1e-12
        assert result <= 4 * g_squared * deadline / gain * 5
        cases += 1
    return cases


def main():
    points, weights = roots_legendre(40)
    cases = check_optimal_controls(points, weights) + check_physical_reader(points, weights)
    print(f"{cases} cases passed (early reports, constant gain, and gain-capped scheduling).")
    print("Early constant-gain optimum: 38.114%; gain-capped example: 51.905%.")


if __name__ == "__main__":
    main()
