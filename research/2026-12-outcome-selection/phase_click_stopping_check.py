"""Verify first-click evidence, stopping times, and residual path coherence."""

from math import asinh, log, sqrt

import numpy as np
from scipy.optimize import minimize_scalar


def rates(signal, dark, displacement):
    return (
        dark + (displacement + signal) ** 2,
        dark + (displacement - signal) ** 2,
    )


def check_first_click(rng):
    count = 74
    for _ in range(count):
        a = rng.uniform(0.1, 2)
        d = rng.uniform(0.02, 1.5) * a**2
        optimum = sqrt(a**2 + d)
        high, low = rates(a, d, optimum)
        np.testing.assert_allclose(log(high / low), 2 * asinh(a / sqrt(d)), rtol=1e-13)
        numeric = minimize_scalar(
            lambda b: -log(rates(a, d, b)[0] / rates(a, d, b)[1]),
            bounds=(0, 6 * optimum),
            method="bounded",
        )
        np.testing.assert_allclose(numeric.x, optimum, rtol=2e-5)
        np.testing.assert_allclose(low / (high + low), (1 - a / optimum) / 2, rtol=1e-13)
    return count


def check_stopping_law(rng):
    count = 76
    for _ in range(count):
        a, d, b = rng.uniform(0.15, 2, size=3)
        m = rng.integers(1, 13)
        high, low = rates(a, d, b)
        total = high + low
        toward, away = high / total, low / total
        # Solve the boundary-value equations independently for all interior scores.
        transition = (
            np.diag(np.full(2 * m - 2, toward), 1)
            + np.diag(np.full(2 * m - 2, away), -1)
        )
        operator = np.eye(2 * m - 1) - transition
        left_boundary = np.zeros(2 * m - 1)
        left_boundary[0] = away
        wrong = np.linalg.solve(operator, left_boundary)[m - 1]
        duration = np.linalg.solve(operator, np.full(2 * m - 1, 1 / total))[m - 1]
        evidence = m * log(high / low)
        np.testing.assert_allclose(wrong, 1 / (1 + np.exp(evidence)), rtol=2e-12)
        expected_time = m * np.tanh(evidence / 2) / (4 * a * b)
        np.testing.assert_allclose(duration, expected_time, rtol=5e-13)
    return count


def check_information_rate(rng):
    count = 42
    displacement = np.logspace(-2, 3, 800)
    for _ in range(count):
        a = rng.uniform(0.2, 2)
        d = a**2 * rng.uniform(1 / 3, 3)
        b = displacement * a
        high, low = rates(a, d, b)
        np.testing.assert_array_less((high - low) * np.log(high / low), 16 * a**2)
        # For smaller dark noise, the first correction near the large-LO limit is positive.
        d = a**2 * rng.uniform(0.01, 0.32)
        high, low = rates(a, d, 12 * a)
        assert (high - low) * log(high / low) > 16 * a**2
    return count


def check_conditional_coherence(rng):
    count = 60
    for _ in range(count):
        a, d, b = rng.uniform(0.05, 2.4, size=3)
        plus, minus = rng.integers(0, 11, size=2)
        high, low = rates(a, d, b)
        coherent = b**2 - a**2 + d
        n = plus + minus
        score = plus - minus
        first_diagonal = high**plus * low**minus
        second_diagonal = low**plus * high**minus
        overlap = abs(coherent)**n / (first_diagonal + second_diagonal)
        visibility = abs(coherent) / sqrt(high * low)
        prediction = visibility**n / np.cosh(score * log(high / low) / 2)
        np.testing.assert_allclose(2 * overlap, prediction, atol=1e-13, rtol=1e-12)
        np.testing.assert_allclose(high * low - coherent**2, 4 * a**2 * d, atol=3e-13)
    return count


def report_example():
    a, d = 1, 0.1
    b = sqrt(a**2 + d)
    high, low = rates(a, d, b)
    ratio = high / low
    first_error = 1 / (1 + ratio)
    m = 2
    stop_error = 1 / (1 + ratio**m)
    stop_time = m * (1 - 2 * stop_error) / (4 * a * b)
    print(f"d/a^2=0.1: best first-click error {first_error:.6f}")
    print(f"Stop at |score|=2: error {stop_error:.6f}, mean time {stop_time:.6f}/a^2")


def main():
    rng = np.random.default_rng(881)
    count = (
        check_first_click(rng) + check_stopping_law(rng)
        + check_information_rate(rng) + check_conditional_coherence(rng)
    )
    print(f"{count} checks passed (first clicks, stopping, information rate, and coherence).")
    report_example()


if __name__ == "__main__":
    main()
