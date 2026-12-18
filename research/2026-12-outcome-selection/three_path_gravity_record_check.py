#!/usr/bin/env python3
"""Compare a two-count receiver and direct sharp events on three mirror paths."""

from itertools import combinations
from math import exp, expm1, fsum, pi

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import exp1

from mirror_dp_hold_selector_check import G, HBAR, MASS, SUPPORT, kernel

POSITIONS = np.array([-1, 0, 1])
SEPARATION = 50e-6
SIGMA = 1e-6


def recoil_centers(position):
    recoil = -MASS / SUPPORT * position
    return (position, -SEPARATION + recoil, SEPARATION + recoil)


def pair_rate(first, second):
    mass = (MASS, SUPPORT / 2, SUPPORT / 2)
    z = recoil_centers(first)
    w = recoil_centers(second)
    # Integrate the error-function kernel difference to avoid subtracting two
    # large self terms when a counterweight shifts by a fraction of a nanometer.
    self_energy = fsum(
        m**2 * kernel(0, SIGMA)
        * quad(lambda t: -expm1(-((z_i - w_i) * t / (2 * SIGMA)) ** 2), 0, 1)[0]
        for m, z_i, w_i in zip(mass, z, w)
    )
    cross_energy = fsum(
        mass[i] * mass[j] * fsum((
            kernel(z[i] - z[j], SIGMA), kernel(w[i] - w[j], SIGMA),
            -kernel(z[i] - w[j], SIGMA), -kernel(w[i] - z[j], SIGMA),
        ))
        for i, j in combinations(range(3), 2)
    )
    return G / HBAR * (self_energy + cross_energy)


def fourier_rate(first, second):
    def integrand(v):
        k = v / SIGMA
        ratio = MASS / SUPPORT
        signal = np.expm1(1j * k * first) - np.expm1(1j * k * second)
        recoil = np.expm1(-1j * k * ratio * first) - np.expm1(-1j * k * ratio * second)
        return exp1(v * v) * abs(signal + np.cos(k * SEPARATION) * recoil / ratio) ** 2

    integral, error = quad(integrand, 0, 10, epsabs=1e-21, epsrel=2e-11, limit=1600)
    assert error < 3e-10 * integral
    return G * MASS**2 / (2 * pi * HBAR * SIGMA) * integral


def instrument(a, beta, i, j):
    """Generator for a single Schur coefficient across the classical receiver states."""
    # 0 ready, 1 excluded the left path, 2 excluded the right, 3..5 selected a path.
    generator = np.zeros((6, 6))
    even_rate = (beta / 2) * ((i == 0) != (j == 0))

    def add_counter(stage, destination, nulled):
        left, right = i - nulled, j - nulled
        generator[stage, stage] -= a * (left**2 + right**2) / 2
        generator[destination, stage] += a * left * right

    for stage, pair in enumerate(((-1, 1), (0, 1), (-1, 0))):
        generator[stage, stage] -= even_rate
        if stage == 0:
            for destination, nulled in enumerate(pair, start=1):
                add_counter(stage, destination, nulled)
        else:
            first, second = pair
            add_counter(stage, 3 + first + 1, second)
            add_counter(stage, 3 + second + 1, first)

    # Continue the same averaged dynamics after the latch. An exact selected
    # result has support only on its own path and is unchanged by this generator.
    for selected in range(3, 6):
        generator[selected, selected] -= a * (i - j) ** 2 + even_rate
    return generator


def closed_deadlines(x):
    center = expm1(-x) ** 2
    endpoints = (-4 * expm1(-x) + expm1(-4 * x)) / 3
    return np.array([endpoints, center, endpoints])


def check_counting(a, beta):
    for x in (0.001, 0.1, 1.0, 5.0):
        hold = x / a
        exact = closed_deadlines(x)
        for i in POSITIONS:
            for j in POSITIONS:
                blocks = expm(hold * instrument(a, beta, i, j))[:, 0]
                expected_rate = a * (i - j) ** 2 + beta / 2 * ((i == 0) != (j == 0))
                assert_allclose(np.sum(blocks), exp(-hold * expected_rate), atol=1e-14)
                expected_labels = np.zeros(3)
                if i == j:
                    expected_labels[i + 1] = exact[i + 1]
                assert_allclose(blocks[3:], expected_labels, atol=1e-14)
    example = 0.1
    endpoint, center, _ = closed_deadlines(example)
    print(f"aH={example}: exact center={center:.9f}, exact endpoint={endpoint:.9f}")


def check_first_record(a, beta):
    for x in (0.0, 0.01, 0.1, 1.0):
        t = x / a
        center, endpoint = exp(-x), 2 * exp(-2 * x)
        visibility = exp(-beta * t / 2)
        expected = (1 + 2 * visibility * center * endpoint / (center**2 + endpoint**2)) / 3
        first_click = np.zeros((3, 3))
        for i in POSITIONS:
            for j in POSITIONS:
                generator = instrument(a, beta, i, j)
                first_click[i + 1, j + 1] = generator[1, 0] * exp(t * generator[0, 0])
        normalizer = np.trace(first_click)
        # The coefficient matrix is the density operator on the matched |jj> subspace.
        fidelity = np.sum(first_click) / (3 * normalizer)
        assert_allclose(fidelity, expected, atol=1e-15)
        assert fidelity > 1 / 3
        if x in (0, 0.1):
            print(f"first mark at a*t={x:.1f}: reference F={fidelity:.9f}, "
                  "sharp-first-mark bound=0.333333333")


def main():
    print("Recoil-balanced three-body mirror apparatus, b=50 um, sigma=1 um")
    for shift in (0.1e-6, 0.05e-6, 0.025e-6):
        adjacent = fourier_rate(0, shift)
        ends = fourier_rate(-shift, shift)
        assert_allclose(adjacent, pair_rate(0, shift), rtol=1e-8)
        assert_allclose(ends, pair_rate(-shift, shift), rtol=1e-8)
        a = ends / 4
        beta = 2 * (adjacent - a)
        assert beta > 0
        sharp_max = min(ends, 2 * beta / 3)
        print(f"d/sigma={shift/SIGMA:.3f}, A={adjacent:.9e} 1/s, B={ends:.9e} 1/s, "
              f"kappa_max/a={sharp_max/a:.9e}, H(aH=0.1)={0.1/a:.6f} s")
        if shift == 0.1e-6:
            print(f"  independent sharp event upper probability at aH=0.1: "
                  f"{-expm1(-0.1 * sharp_max / a):.9f}")
            check_counting(a, beta)
            check_first_record(a, beta)
    print("All recoil rates, marked trajectories, unread channels and reference checks passed.")


if __name__ == '__main__':
    main()
