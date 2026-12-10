"""Check a gravity-noise test with two locally balanced mechanical modules."""

from math import atanh, cos, erf, exp, pi, sin, sinh, sqrt

import numpy as np
from scipy.constants import G, hbar
from scipy.special import eval_legendre


def offsets(a, d):
    return np.array([a + d / 2, -a - d / 2, a - d / 2, -a + d / 2])


WEIGHTS = np.array([1, 1, -1, -1])


def distances(radius, cosine, positions):
    direction = np.array([sqrt(1 - cosine**2), 0, cosine])
    shifts = positions[None, :] - positions[:, None]
    return np.linalg.norm(radius * np.array([0, 0, 1]) + shifts[..., None] * direction, axis=2)


def cross_inner_product(radius, cosine, a, d, sigma=None):
    separations = distances(radius, cosine, offsets(a, d))
    if sigma is None:
        kernel = 1 / separations
    else:
        gaussian = np.vectorize(erf)(separations / (2 * sigma))
        kernel = gaussian / separations
    return WEIGHTS @ kernel @ WEIGHTS


def leading_quadrupoles(radius, cosine, a, d):
    return 96 * a**2 * d**2 * eval_legendre(4, cosine) / radius**5


def remainder_bound(radius, a, d):
    ratio = 2 * (a + d / 2) / radius
    square = ratio**2
    tail = square**2 * (30 - 34 * square + 12 * square**2) / (1 - square)**3
    return 4 * d**2 / radius**3 * tail


def newton_phase(energies, duration):
    return duration * (energies[0, 0] + energies[1, 1] - energies[0, 1] - energies[1, 0])


def check_kernels(rng):
    count = 96
    for _ in range(count):
        a = rng.uniform(0.7, 1.3)
        d = rng.uniform(0.05, 0.5) * a
        radius = rng.uniform(3, 14) * a
        cosine = rng.uniform(-1, 1)
        position = offsets(a, d)
        kernel = 1 / distances(radius, cosine, position)
        observed = cross_inner_product(radius, cosine, a, d)
        approximation = leading_quadrupoles(radius, cosine, a, d)
        assert abs(observed - approximation) <= remainder_bound(radius, a, d) + 1e-14

        energies = np.empty((2, 2))
        for first in range(2):
            for second in range(2):
                energies[first, second] = -kernel[
                    2 * first : 2 * first + 2, 2 * second : 2 * second + 2
                ].sum()
        duration = rng.uniform(0.1, 2)
        np.testing.assert_allclose(newton_phase(energies, duration), -duration * observed, atol=1e-14)

        # A matched narrow Gaussian smearing makes a negligible change across modules.
        smearing = cross_inner_product(radius, cosine, a, d, sigma=0.05 * a)
        np.testing.assert_allclose(smearing, observed, atol=1e-14)
        assert abs(WEIGHTS @ position) < 1e-14
        np.testing.assert_allclose(WEIGHTS @ position**2, 4 * a * d, atol=1e-14)
    return count


def rate_difference(covariance, first_sign, second_sign):
    gravity_first = np.array([1, 0, first_sign, 0])
    gravity_second = np.array([0, 1, 0, second_sign])
    common = gravity_first + gravity_second
    differential = gravity_first - gravity_second
    common_exponent = common @ covariance @ common / 2
    differential_exponent = differential @ covariance @ differential / 2
    return common_exponent - differential_exponent


def check_charge_controls(rng):
    count = 90
    for _ in range(count):
        noise = rng.normal(size=(4, 4))
        covariance = noise @ noise.T
        observations = [
            rate_difference(covariance, first, second)
            for first in (-1, 1)
            for second in (-1, 1)
        ]
        np.testing.assert_allclose(np.mean(observations), 2 * covariance[0, 1], atol=2e-14)
        np.testing.assert_allclose(
            rate_difference(covariance, 0, 0), 2 * covariance[0, 1], atol=2e-14
        )
    return count


def check_fringe_optimization(rng):
    count = 62
    for _ in range(count):
        mean_rate = rng.uniform(0.1, 4)
        relative_split = rng.uniform(1e-5, 0.95)
        half_difference = mean_rate * relative_split
        best_time = atanh(relative_split) / half_difference
        gap = 2 * exp(-mean_rate * best_time) * sinh(half_difference * best_time)
        times = best_time * np.linspace(0.01, 5, 501)
        samples = 2 * np.exp(-mean_rate * times) * np.sinh(half_difference * times)
        assert float(np.max(samples)) <= gap + 1e-14
    return count


def report_reference():
    mass, a, d, radius, bead_radius = 1e-14, 50e-6, 10e-6, 500e-6, 1e-6
    positions = offsets(a, d)
    separations = np.abs(positions[:, None] - positions)
    nonzero = separations > 0
    # For each bead use a uniform sphere. Every unequal center within a module
    # is more than two sphere radii away, so the mutual potential is 1/r.
    np.testing.assert_array_less(2 * bead_radius, separations[nonzero])
    assert radius - 2 * (a + d / 2) > 2 * bead_radius
    self_kernel = np.full((4, 4), 6 / (5 * bead_radius))
    self_kernel[nonzero] = 1 / separations[nonzero]
    self_norm = mass**2 * (WEIGHTS @ self_kernel @ WEIGHTS)
    mean_rate = G * self_norm / hbar
    angles = [0, pi / 4, pi / 2]
    for angle in angles:
        cross = mass**2 * cross_inner_product(radius, cos(angle), a, d)
        print(f"{angle * 180 / pi:.0f} deg contrast-log rate: {2 * G * cross / hbar:+.4e} 1/s")
    half_difference = G * mass**2 * cross_inner_product(radius, 1, a, d) / hbar
    best_time = atanh(half_difference / mean_rate) / half_difference
    gap = 2 * exp(-mean_rate * best_time) * sinh(half_difference * best_time)
    print(f"Mean DP decay: {mean_rate:.4e} 1/s")
    print(f"Largest axial absolute contrast difference: {gap:.4e} at {best_time:.4e} s")


def main():
    rng = np.random.default_rng(471)
    count = check_kernels(rng) + check_charge_controls(rng) + check_fringe_optimization(rng)
    print(f"{count} checks passed (Newton kernel, balanced modules, charge reversal, and echoes).")
    report_reference()


if __name__ == "__main__":
    main()
