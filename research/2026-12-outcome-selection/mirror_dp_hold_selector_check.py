#!/usr/bin/env python3
"""Check the Gaussian mass-density rate and the protected-reference echo."""

from math import comb, cos, erf, fsum, log, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import exp1

G = 6.67430e-11
HBAR = 1.054571817e-34
MASS = 1e-14
SUPPORT = 1e-12
SHIFT = 1e-6


def bodies(b):
    recoil = -MASS / SUPPORT * SHIFT
    return [(MASS, 0.0, SHIFT), (SUPPORT / 2, -b, recoil), (SUPPORT / 2, b, recoil)]


def kernel(displacement, sigma):
    if displacement == 0:
        return 1 / (sqrt(pi) * sigma)
    return erf(displacement / (2 * sigma)) / displacement


def pair_rate(b, sigma):
    signed_points = [
        (sign * mass, center + sign * shift)
        for mass, center, shift in bodies(b)
        for sign in (-1, 1)
    ]
    return G / (2 * HBAR) * fsum(
        mass_i * mass_j * kernel(z_i - z_j, sigma)
        for mass_i, z_i in signed_points
        for mass_j, z_j in signed_points
    )


def self_rate(b, sigma):
    return G / HBAR * fsum(
        mass**2 * (kernel(0, sigma) - kernel(2 * shift, sigma))
        for mass, _, shift in bodies(b)
    )


def fourier_rate(b, sigma):
    # Integrate out the two transverse Fourier variables before numerical quadrature.
    def integrand(v):
        kz = v / sigma
        contrast = sin(kz * SHIFT) - SUPPORT / MASS * cos(kz * b) * sin(
            kz * MASS / SUPPORT * SHIFT
        )
        return exp1(v * v) * contrast**2

    integral, error = quad(integrand, 0, 10, epsabs=1e-22, epsrel=2e-11, limit=1600)
    assert error < 3e-10 * integral
    return 2 * G * MASS**2 / (pi * HBAR * sigma) * integral


def moment_difference(b, rank):
    return fsum(
        2 * mass * comb(rank, order) * center ** (rank - order) * shift**order
        for mass, center, shift in bodies(b)
        for order in range(1, rank + 1, 2)
    )


def leading_wide_rate(b, sigma):
    return 5 * G * moment_difference(b, 3) ** 2 / (1344 * sqrt(pi) * HBAR * sigma**7)


def leading_cross_rate(b):
    return 31 * G * MASS**2 * SHIFT**2 / (4 * HBAR * b**3)


def check_protected_reference():
    path_sign = np.diag([1, 1, -1, -1])
    proj_plus = np.diag([1, 1, 0, 0])
    proj_minus = np.eye(4) - proj_plus
    state = np.array([1, 0, 0, 1]) / sqrt(2)
    rho = np.outer(state, state)
    dephased = proj_plus @ rho @ proj_plus + proj_minus @ rho @ proj_minus
    p_still_coherent = 0.5
    p_phase_flip = (1 - p_still_coherent) / 2
    sharp = p_still_coherent * rho + (1 - p_still_coherent) * dephased
    phase = (1 - p_phase_flip) * rho + p_phase_flip * path_sign @ rho @ path_sign
    assert_allclose(sharp, phase, atol=1e-15)

    # Check the environment-tagged phase correction by acting on the flipped state.
    flipped = path_sign @ rho @ path_sign
    corrected = (1 - p_phase_flip) * rho + p_phase_flip * path_sign @ flipped @ path_sign
    unread_fidelity = state @ sharp @ state
    corrected_fidelity = state @ corrected @ state
    assert_allclose((unread_fidelity, corrected_fidelity), (0.75, 1), atol=1e-15)
    print(f"Half-visibility hold: F_unread={unread_fidelity:.6f}, "
          f"F_with_phase_tag={corrected_fidelity:.6f}, F_sharp_upper=0.750000")


def main():
    separations = (50e-6, 100e-6)
    narrow_sigma, wide_sigma = 1e-6, 1e-3
    narrow_rates, wide_rates = [], []
    print("m=1e-14 kg, M=1e-12 kg, x=1e-6 m, Gaussian coordinate width sigma")
    for b in separations:
        assert_allclose(moment_difference(b, 0), 0)
        assert abs(moment_difference(b, 1)) < 1e-13 * MASS * SHIFT
        assert abs(moment_difference(b, 2)) < 1e-13 * MASS * SHIFT * b
        octupole = moment_difference(b, 3)
        formula = 2 * (MASS * (1 - (MASS / SUPPORT) ** 2) * SHIFT**3 - 3 * MASS * b**2 * SHIFT)
        assert_allclose(octupole, formula, rtol=1e-10, atol=0)

        narrow = fourier_rate(b, narrow_sigma)
        direct = pair_rate(b, narrow_sigma)
        assert_allclose(narrow, direct, rtol=1e-9, atol=0)
        interference = direct - self_rate(b, narrow_sigma)
        cross_ratio = interference / leading_cross_rate(b)
        assert 1 < cross_ratio < 1.002
        narrow_rates.append(narrow)

        wide = fourier_rate(b, wide_sigma)
        wide_ratio = wide / leading_wide_rate(b, wide_sigma)
        assert 0.99 < wide_ratio < 1
        wide_rates.append(wide)
        print(f"b={b * 1e6:.0f} um, DeltaC3={octupole:.9e} kg m^3")
        print(f"  sigma=1 um: Gamma={narrow:.9e} 1/s, H_half={log(2)/narrow:.9g} s, "
              f"pair/Fourier={direct/narrow:.12f}, cross/leading={cross_ratio:.9f}")
        print(f"  sigma=1 mm: Gamma={wide:.9e} 1/s, H_half={log(2)/wide:.9g} s, "
              f"full/leading={wide_ratio:.9f}")

    narrow_change = narrow_rates[1] / narrow_rates[0]
    wide_change = wide_rates[1] / wide_rates[0]
    octupole_change = moment_difference(separations[1], 3) / moment_difference(separations[0], 3)
    assert 0.9997 < narrow_change < 1
    assert 15.8 < wide_change < 16
    assert 4 < octupole_change < 4.001
    print(f"Doubling b: Gamma_narrow ratio={narrow_change:.9f}, "
          f"Gamma_wide ratio={wide_change:.9f}, exterior octupole ratio={octupole_change:.9f}")
    check_protected_reference()


if __name__ == '__main__':
    main()
