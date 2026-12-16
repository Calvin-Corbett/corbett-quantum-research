"""Verify compact-pointer selection times and the reversal benchmark."""

from math import cos, exp, gamma, pi, sin

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson


def mark_rate_fraction(distance):
    """Distance is in units of the half-width of the response window."""
    if distance >= 2:
        return 1.0
    if distance < 0.001:
        x = pi * distance
        return distance * (x**2 / 12 - x**4 / 240 + x**6 / 10080)
    return distance / 2 - sin(pi * distance) / (2 * pi)


def overlap(distance):
    if distance >= 2:
        return 0.0
    angle = pi * distance / 2
    return (1 - distance / 2) * cos(angle) + sin(angle) / pi


def check_pointer():
    for distance in (0.0008, 0.03, 0.2, 0.5, 1.0, 1.9, 2.0):
        exclusive = quad(lambda x: cos(pi * x / 2) ** 2, 1 - distance, 1, epsabs=1e-15)[0]
        inner = quad(lambda x: cos(pi * x / 2) * cos(pi * (x + distance) / 2), -1, 1 - distance)[0]
        np.testing.assert_allclose(mark_rate_fraction(distance), exclusive, rtol=1e-11, atol=1e-15)
        np.testing.assert_allclose(overlap(distance), inner, rtol=1e-11, atol=1e-15)


def boundary_survival(time, gap=0.0):
    """Uniform initial density on the two symmetric allowed intervals."""
    return quad(lambda x: exp(-time * mark_rate_fraction(x)), gap, 1, epsabs=3e-13)[0] / (1 - gap)


def check_timing(rng):
    large_time = 1_000_000.0
    exact = boundary_survival(large_time)
    leading = gamma(4 / 3) / ((pi**2 / 12 * large_time) ** (1 / 3))
    np.testing.assert_allclose(exact, leading, rtol=2e-4)
    gap = 0.25
    assert boundary_survival(400, gap) < exp(-400 * mark_rate_fraction(gap))

    shots = 300_000
    positions = rng.uniform(size=shots)
    q = positions / 2 - np.sin(pi * positions) / (2 * pi)
    waiting_time = rng.exponential(size=shots) / q
    for time in (1, 10, 100, 1000, 10_000):
        predicted = boundary_survival(time)
        simulated = np.mean(waiting_time > time)
        uncertainty = np.sqrt(predicted * (1 - predicted) / shots)
        assert abs(simulated - predicted) <= 6 * uncertainty
    return exact, leading


def check_echo():
    count = np.arange(100)
    distribution = poisson.pmf(count, 10)
    q = mark_rate_fraction(0.5)
    a = overlap(0.5)
    selection = 1 - exp(-10 * q)
    recovery = (1 + exp(-10 * (1 - a))) / 2
    np.testing.assert_allclose(selection, distribution @ (1 - (1 - q) ** count))
    np.testing.assert_allclose(recovery, distribution @ ((1 + a**count) / 2))
    np.testing.assert_allclose((selection, recovery), (0.5968516091, 0.5433236965), rtol=1e-9)
    return selection, recovery


def main():
    rng = np.random.default_rng(202612161634)
    check_pointer()
    survival, leading = check_timing(rng)
    selection, recovery = check_echo()
    print(f"Survival at normalized hold 1e6: {survival:.8%}, cubic-edge approximation {leading:.8%}")
    print(f"Exact path declared: {selection:.8%}. Best irreversible Bell recovery: {recovery:.8%}.")
    print("Checked 14 pointer integrals, 300,000 simulated waits, gap preparation and Poisson recovery.")


if __name__ == "__main__":
    main()
