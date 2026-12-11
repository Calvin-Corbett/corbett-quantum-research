"""Verify the trapped-mass echo, position exposure, and cutoff comparison."""

from math import erf, log, pi, sqrt

import numpy as np
from scipy.constants import G, hbar, physical_constants
from scipy.integrate import quad


def phase_contrast(state, operator):
    """Extract the first harmonic of an unnormalized measurement probability."""
    phases = np.arange(8) * (2 * pi / 8)
    probabilities = []
    for phase in phases:
        rotation = np.diag([1, np.exp(1j * phase)])
        probabilities.append(np.trace(operator @ rotation @ state @ rotation.conj().T))
    return 4 * abs(np.mean(np.array(probabilities) * np.exp(-1j * phases)))


def pure_spin(rng):
    vector = rng.normal(size=2) + 1j * rng.normal(size=2)
    vector /= np.linalg.norm(vector)
    return np.outer(vector, vector.conj())


def check_fringe_bounds(rng):
    count = 80
    for _ in range(count):
        marked_fraction, leakage = rng.uniform(0, 1, size=2)
        unmarked = (1 - marked_fraction) * pure_spin(rng)
        marked_pure = pure_spin(rng)
        marked = marked_fraction * (
            leakage * marked_pure + (1 - leakage) * np.diag(marked_pure.diagonal())
        )
        readout = pure_spin(rng)
        measured = phase_contrast(unmarked + marked, readout)
        bound = 1 - (1 - leakage) * marked_fraction
        assert 0 <= measured <= bound + 5e-15
        plus = np.ones((2, 2)) / 2
        saturation = (1 - marked_fraction) * plus + marked_fraction * (
            leakage * plus + (1 - leakage) * np.eye(2) / 2
        )
        np.testing.assert_allclose(phase_contrast(saturation, plus), bound, atol=1e-14)
    return count


def check_position_windows(rng):
    count = 70
    for _ in range(count):
        amplitude, frequency = rng.uniform(0.1, 8, size=2)
        duration = rng.uniform(0.003, pi / 2) / frequency
        time = np.linspace(-duration / 2, duration / 2, 201)
        assert np.all(np.abs(np.cos(frequency * time)) >= np.abs(np.sin(frequency * time)))
        for sign, trajectory in ((1, np.cos), (-1, np.sin)):
            integral = quad(
                lambda time: (amplitude * trajectory(frequency * time)) ** 2,
                -duration / 2,
                duration / 2,
            )[0]
            exact = amplitude**2 * duration * (1 + sign * np.sinc(frequency * duration / pi)) / 2
            np.testing.assert_allclose(integral, exact, atol=5e-13)
    return count


def check_threshold_exposure():
    count = 35
    angles = (np.arange(400_000) + 0.5) * 2 * pi / 400_000
    separations = np.abs(np.sin(angles))
    for ratio in np.linspace(0, 1, count):
        numerical = np.mean(separations >= ratio)
        formula = 2 * np.arccos(ratio) / pi
        np.testing.assert_allclose(numerical, formula, atol=5.1e-6)
    return count


def check_poisson_phase(rng):
    count = 54
    for _ in range(count):
        # Dimensionless q*d/hbar. The Poisson sum is evaluated directly in each bin.
        rate = rng.uniform(0.01, 0.6, size=10)
        relative_phase = rng.uniform(-pi, pi, size=10)
        conditional_kick = np.cos(relative_phase)
        truncated_average = np.exp(-rate)
        term = np.exp(-rate)
        for arrivals in range(1, 26):
            term = term * rate * conditional_kick / arrivals
            truncated_average += term
        numerical = np.prod(truncated_average)
        exact = np.exp(-np.sum(rate * (1 - conditional_kick)))
        np.testing.assert_allclose(numerical, exact, atol=1e-14, rtol=1e-12)
    return count


def dp_fraction(separation_over_radius):
    u = abs(separation_over_radius)
    if u < 1e-3:
        return u**2 / 12 - u**4 / 160 + u**6 / 2688
    return 1 - sqrt(pi) * erf(u / 2) / u


def check_dp_kernel():
    ratios = np.logspace(-4, 1.8, 56)
    for ratio in ratios:
        integral = 2 / sqrt(pi) * quad(
            lambda w: np.exp(-w**2) * (1 - np.sinc(w * ratio / pi)),
            0,
            np.inf,
            epsabs=1e-13,
            limit=300,
        )[0]
        np.testing.assert_allclose(dp_fraction(ratio), integral, atol=3e-12, rtol=2e-7)
    assert np.all(np.diff([dp_fraction(ratio) for ratio in ratios]) > 0)
    return len(ratios)


def report_ion():
    contrast = 0.19
    uncertainty = 0.03
    duration = 1e-6
    amplitude = 209e-9
    lower_contrast = contrast - 2 * uncertainty
    selected = 1 - lower_contrast
    integrated_hazard = -log(lower_contrast)
    quadratic_rate = 2 * integrated_hazard / (duration * amplitude**2)
    mass = 171 * physical_constants["atomic mass constant"][0]
    radius = 1e-15
    dp_ceiling = G * mass**2 / (sqrt(pi) * hbar * radius)
    print(f"Two-reported-error contrast floor: {lower_contrast:.2f}")
    print(f"Conditional permanent-mark fraction ceiling: {selected:.2f}")
    print(f"Symmetric hazard ceiling: {integrated_hazard / duration:.3e} 1/s")
    print(f"Quadratic position hazard ceiling: {quadratic_rate:.3e} 1/(m^2 s)")
    print(f"Illustrative point-source DP ceiling: {dp_ceiling:.3e} 1/s")
    print(f"Illustrative DP exponent during one period: {duration * dp_ceiling:.3e}")


def main():
    rng = np.random.default_rng(802)
    counts = [
        check_fringe_bounds(rng),
        check_position_windows(rng),
        check_threshold_exposure(),
        check_poisson_phase(rng),
        check_dp_kernel(),
    ]
    print(f"{sum(counts)} checks passed (fringes, exposures, momentum kicks, and DP kernel).")
    report_ion()


if __name__ == "__main__":
    main()
