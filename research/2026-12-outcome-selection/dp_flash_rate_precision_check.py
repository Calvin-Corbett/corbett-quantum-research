#!/usr/bin/env python3
"""Check the optimal flash position variance under the 3D DP kick spectrum."""

from math import cos, erfc, exp, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import brentq

from dp_flash_spectral_limit_check import spatial_limit

HEIGHT2 = 2 / sqrt(pi)


def boundary_solution(radius):
    # The boundary condition is z*cot(z) = -radius**2.
    z = brentq(lambda z: z * cos(z) + radius**2 * sin(z), pi / 2, pi, xtol=1e-15)
    wave = z / radius
    amplitude = sqrt(HEIGHT2) * exp(-radius**2 / 2) / sin(z)
    return wave, amplitude


def rate_and_energy(radius):
    wave, amplitude = boundary_solution(radius)
    oscillation = sin(2 * wave * radius) / (4 * wave)
    rate = amplitude**2 * (radius / 2 - oscillation) + erfc(radius)
    energy = amplitude**2 * wave**2 * (radius / 2 + oscillation)
    energy += radius * exp(-radius**2) / sqrt(pi) + erfc(radius) / 2
    return rate, energy


def check_optimality_certificate(radius):
    wave, amplitude = boundary_solution(radius)
    for r in np.linspace(0, radius, 120):
        assert 0 <= amplitude * sin(wave * r) <= sqrt(HEIGHT2) * exp(-r*r / 2) + 2e-12
    assert_allclose(amplitude * sin(wave * radius), sqrt(HEIGHT2) * exp(-radius**2 / 2))
    assert_allclose(amplitude * wave * cos(wave * radius),
                    -radius * sqrt(HEIGHT2) * exp(-radius**2 / 2))
    assert 1 - radius**2 - wave**2 < 0
    mass_inside = quad(lambda r: (amplitude * sin(wave*r))**2, 0, radius)[0]
    energy_inside = quad(lambda r: (amplitude*wave*cos(wave*r))**2, 0, radius)[0]
    mass_outside = quad(lambda r: HEIGHT2 * exp(-r*r), radius, np.inf)[0]
    energy_outside = quad(lambda r: HEIGHT2 * (r*r) * exp(-r*r), radius, np.inf)[0]
    assert_allclose(rate_and_energy(radius), (mass_inside + mass_outside,
                                              energy_inside + energy_outside), rtol=2e-10)


def check_echo(radius, hold, separation):
    fraction, _ = rate_and_energy(radius)
    wave, amplitude = boundary_solution(radius)

    def dephasing_integrand(r):
        return 1 - np.sinc(r * separation / pi)

    flash = quad(lambda r: (amplitude*sin(wave*r))**2 * dephasing_integrand(r),
                 0, radius)[0]
    flash += quad(lambda r: HEIGHT2*exp(-r*r)*dephasing_integrand(r), radius, 12)[0]
    residual = quad(
        lambda r: (HEIGHT2*exp(-r*r) - (amplitude*sin(wave*r))**2) * dephasing_integrand(r),
        0, radius,
    )[0]
    whole = quad(lambda r: HEIGHT2*exp(-r*r)*dephasing_integrand(r), 0, 12)[0]
    assert_allclose(whole, flash + residual, atol=1e-13)
    unread = (1 + exp(-hold * whole)) / 2
    corrected = (1 + exp(-hold * flash)) / 2
    assert 0.5 < unread < corrected < 1.0
    print(f"Echo at kappa/C={fraction:.2f}, CH={hold:.1f}, d/sigma={separation:.1f}: "
          f"unread={unread:.9f}, flash_residual_only_corrected={corrected:.9f}, "
          "phase_only_corrected=1.000000000")


def main():
    for radius in (0.005, 0.05, 0.3, 1.0, 2.5, 4.0):
        check_optimality_certificate(radius)
    rates = [rate_and_energy(radius)[0] for radius in np.geomspace(0.001, 4, 100)]
    assert np.all(np.diff(rates) < 0)
    gaussian_fraction = spatial_limit(sqrt(1.5))
    for target in (gaussian_fraction, 0.75, 0.9, 0.99, 0.999):
        radius = brentq(lambda r: rate_and_energy(r)[0] - target, 1e-6, 4)
        check_optimality_certificate(radius)
        rate, energy = rate_and_energy(radius)
        coordinate_sd = sqrt(energy / (3 * rate))
        print(f"kappa/C={rate:.9f}, core={radius:.9f}, optimal coordinate SD/sigma="
              f"{coordinate_sd:.9f}, scaled total variance={(1-rate)*energy/rate:.9f}")
        if target == gaussian_fraction:
            assert coordinate_sd < sqrt(1.5)
        if target == 0.9:
            check_echo(radius, hold=1.0, separation=4.0)
    rate, energy = rate_and_energy(1e-5)
    assert_allclose((1-rate)*energy/rate, pi / 4, rtol=2e-5)
    print(f"Near-full-rate limit: scaled variance={(1-rate)*energy/rate:.9f}, pi/4={pi/4:.9f}")
    print("All variance, optimality certificate and reference return checks passed.")


if __name__ == "__main__":
    main()
