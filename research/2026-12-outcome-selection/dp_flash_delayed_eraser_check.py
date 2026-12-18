#!/usr/bin/env python3
"""Check the fully matched DP flash and a delayed read of its conjugate record."""

from math import cos, erf, exp, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.special import dawsn
from scipy.stats import poisson

from dp_flash_spectral_limit_check import axial_kick_density


def radial_amplitude(r):
    if r == 0:
        return pi**(-1.25)
    return sqrt(2) * pi**(-1.25) * dawsn(r / sqrt(2)) / r


def radial_probability(r):
    return 4 * pi * (r * radial_amplitude(r))**2


def mark_error(displacement):
    midpoint = displacement / 2
    return quad(lambda r: radial_probability(r) * (1 - midpoint / r) / 2,
                midpoint, np.inf, epsabs=1e-12)[0]


def overlap_in_position(displacement):
    def integrand(r):
        inner = quad(lambda s: s * radial_amplitude(s), abs(r - displacement),
                     r + displacement, epsabs=1e-12)[0]
        return r * radial_amplitude(r) * inner

    inner = quad(integrand, 0, displacement, epsabs=1e-11)[0]
    outer = quad(integrand, displacement, np.inf, epsabs=1e-11)[0]
    return (2 * pi / displacement) * (inner + outer)


def overlap_closed(displacement):
    return sqrt(pi) * erf(displacement / 2) / displacement


def binned_recovery(displacement, bin_width):
    total = 0
    # Symmetric positive-side bins with negligible tail beyond t=12.
    for j in range(round(12 / bin_width)):
        low, high = j * bin_width, (j + 1) * bin_width
        re = quad(lambda k: axial_kick_density(k) * cos(displacement*k),
                  low, high, epsabs=1e-12)[0]
        im = quad(lambda k: axial_kick_density(k) * sin(displacement*k),
                  low, high, epsabs=1e-12)[0]
        total += 2 * abs(complex(re, im))
    return total


def check_position():
    integral = quad(radial_probability, 0, np.inf, epsabs=1e-11)[0]
    assert_allclose(integral, 1, atol=1e-10)
    for displacement in (1.0, 4.0):
        observed = overlap_in_position(displacement)
        assert_allclose(observed, overlap_closed(displacement), atol=1e-9)
    asymptotic_coefficient = 2 / pi**1.5
    print(f"Position mark normalization={integral:.12f}, SD is infinite for the full-rate profile.")
    for displacement in (4, 8, 30, 100):
        error = mark_error(displacement)
        print(f"d/sigma={displacement:3}: mark wrong-side probability={error:.9f}, "
              f"error/asymptotic={error*displacement/asymptotic_coefficient:.9f}")
    assert_allclose(mark_error(100)*100, asymptotic_coefficient, rtol=3e-4)


def check_delayed_read():
    displacement = 4
    overlap = overlap_closed(displacement)
    widths = (1.0, 0.5, 0.2, 0.05)
    corrected = [binned_recovery(displacement, width) for width in widths]
    assert all(overlap < value < 1 for value in corrected)
    assert np.all(np.diff(corrected) > 0)
    for width, value in zip(widths, corrected):
        assert value >= cos(displacement * width / 2)
        print(f"Momentum bin width sigma*Delta_k={width:.2f}: factor={value:.9f}")

    mean = 1
    capture = 0.8
    usable = corrected[2]
    counts = np.arange(34)
    for finish_fraction in (0, 0.25, 1):
        factor = overlap + (1 - finish_fraction) * capture * (usable - overlap)
        fidelity = (1 + exp(-mean*(1 - factor))) / 2
        assert_allclose(poisson.pmf(counts, mean) @ ((1 + factor**counts) / 2), fidelity)
        fraction_bound = 1 - (np.log(2*fidelity-1)/mean + 1 - overlap) / (
            capture * (usable - overlap)
        )
        assert_allclose(fraction_bound, finish_fraction, atol=1e-14)
        print(f"Prior position marking fraction={finish_fraction:.2f}, CH=1, "
              f"capture=0.8, bin width=0.2: all-trial return ceiling={fidelity:.9f}")
    print(f"One-tag position copy return ceiling={(1+overlap)/2:.9f}; "
          "one-tag coherent fine-momentum return=1.000000000")


if __name__ == "__main__":
    check_position()
    check_delayed_read()
    print("All radial mark, conjugate readout and Poisson return checks passed.")
