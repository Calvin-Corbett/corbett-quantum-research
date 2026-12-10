"""Check the angular and spectral controls for radiative gravity noise."""

from math import pi, sqrt

import numpy as np
from scipy.constants import G, c, hbar
from scipy.integrate import quad
from scipy.special import eval_legendre, spherical_jn


def cross_factor(z, cosine):
    return (
        spherical_jn(0, z)
        + 10 / 7 * spherical_jn(2, z) * eval_legendre(2, cosine)
        + 3 / 7 * spherical_jn(4, z) * eval_legendre(4, cosine)
    )


def check_cross_factor(rng):
    quadrature_nodes, weights = np.polynomial.legendre.leggauss(100)
    azimuth = 2 * pi * np.arange(96) / 96
    direction_around_baseline = np.sqrt(1 - quadrature_nodes**2)[:, None] * np.cos(azimuth)
    count = 84
    for _ in range(count):
        z = rng.uniform(0, 35)
        cosine = rng.uniform(-1, 1)
        projection = (
            cosine * quadrature_nodes[:, None]
            + sqrt(1 - cosine**2) * direction_around_baseline
        )
        quadrupole_weight = np.mean((1 - projection**2) ** 2, axis=1)
        integrated = np.dot(weights, quadrupole_weight * np.cos(z * quadrature_nodes)) / (16 / 15)
        np.testing.assert_allclose(cross_factor(z, cosine), integrated, atol=1e-13, rtol=0)

        z_small = rng.uniform(1e-3, 0.04)
        quadratic = 1 / 6 - 2 / 21 * eval_legendre(2, cosine)
        difference = cross_factor(z_small, cosine) - 1 + quadratic * z_small**2
        assert -5e-15 <= difference <= z_small**4 / 24 + 5e-15
        assert abs(spherical_jn(4, z)) <= z**4 / 945 + 5e-15
    return count


def pulse_transform_square(frequency, timescale):
    """Squared Fourier transform of a unit-peak Gaussian pulse."""
    return 2 * pi * timescale**2 * np.exp(-(timescale * frequency) ** 2)


def check_time_scaling(rng):
    count = 74
    for _ in range(count):
        timescale = rng.uniform(0.3, 4)
        peak_scaled = lambda u: pulse_transform_square(u / timescale, timescale)
        white = quad(lambda u: peak_scaled(u) / (pi * timescale), 0, 14)[0]
        vacuum = quad(lambda u: u**5 * peak_scaled(u) / timescale**6, 0, 14)[0]
        np.testing.assert_allclose(white, sqrt(pi) * timescale, rtol=2e-12)
        np.testing.assert_allclose(vacuum, 2 * pi / timescale**4, rtol=2e-12)

        beta_half = rng.uniform(0.001, 0.6)
        # beta_half is beta*hbar/2 in the chosen time unit.
        thermal = quad(
            lambda u: u**5 * peak_scaled(u) / (
                timescale**6 * np.tanh(beta_half * u / timescale)
            ),
            0,
            14,
        )[0]
        low_frequency = quad(
            lambda u: u**4 * peak_scaled(u) / (timescale**5 * beta_half), 0, 14
        )[0]
        error_bound = beta_half / 3 * quad(
            lambda u: u**6 * peak_scaled(u) / timescale**7, 0, 14
        )[0]
        assert low_frequency <= thermal <= low_frequency + error_bound + 1e-12
    return count


def check_finite_energy(rng):
    count = 80
    for _ in range(count):
        frequency = np.exp(rng.uniform(-8, 5, 120))
        energies = rng.uniform(0, 1, frequency.size)
        ramp_width = rng.uniform(0.1, 2)
        hold_duration = np.exp(rng.uniform(-3, 10))
        derivative_square = (
            np.exp(-(ramp_width * frequency) ** 2)
            * abs(1 - np.exp(1j * frequency * hold_duration)) ** 2
        )
        assert energies @ derivative_square <= 4 * np.sum(energies) + 1e-13
        angle_difference = abs(
            cross_factor(frequency, 1) - cross_factor(frequency, 1 / sqrt(2))
        )
        assert np.all(angle_difference <= np.minimum(2, 3 * frequency**2 / 14) + 1e-14)
    return count


def report_example():
    bead_mass, a, displacement, separation = 1e-14, 50e-6, 10e-6, 500e-6
    quadrupole_norm_squared = 2 / 3 * (4 * bead_mass * a * displacement) ** 2
    rate = 278.5 / 2
    low, high = 2 * pi * 100, 2 * pi * 1_000
    energy_per_volume = (
        5 * hbar**2 * c**2 * rate / (pi**2 * G * quadrupole_norm_squared)
        * (1 / low - 1 / high)
    )
    angular_coefficient = 3 / 7 * ((high * separation / c) ** 4 / 945)
    energy_bound_per_unit_density = 4 * pi * G * quadrupole_norm_squared / (5 * hbar**2 * c**2)
    print(f"One-module quadrupole norm squared: {quadrupole_norm_squared:.4e} kg^2 m^4")
    print(f"1-hold exponent bound per J/m^3 of free-wave energy: {energy_bound_per_unit_density:.4e}")
    print(f"Energy density for white {rate:.2f}/s over 100 Hz to 1 kHz: {energy_per_volume:.4e} J/m^3")
    print(f"Max in-band P4 coefficient of radiative cross factor: {angular_coefficient:.4e}")


def main():
    rng = np.random.default_rng(864)
    counts = [check_cross_factor(rng), check_time_scaling(rng), check_finite_energy(rng)]
    print(f"{sum(counts)} checks passed (angular integration, pulse scaling, and finite energy).")
    report_example()


if __name__ == "__main__":
    main()
