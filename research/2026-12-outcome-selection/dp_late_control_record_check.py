#!/usr/bin/env python3
"""Check how late bounded reversals constrain an earlier exact path record."""

from math import comb, exp, expm1, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from dp_finite_band_event_check import white_fraction


def signs(level):
    if level == 0:
        return np.ones(1)
    previous = signs(level - 1)
    return np.r_[previous, -previous]


def product_filter_squared(t, level):
    if t == 0:
        return 1.0 if level == 0 else 0.0
    factors = [(2*sin(t/2)/t)**2]
    factors.extend((2*sin((2**j)*t/2))**2 for j in range(level))
    return float(np.prod(factors))


def explicit_filter(t, amplitudes):
    # Unit initial hold. This also checks the sign sequence without its recursion.
    slots = np.arange(len(amplitudes))
    return np.sinc(t/(2*pi))*(amplitudes @ np.exp(1j*t*(slots+0.5)))


def exact_exponent(cutoff, level):
    return quad(lambda t: product_filter_squared(t, level)/pi,
                0, cutoff, epsabs=1e-30, epsrel=1e-12)[0]


def check_bounded_sequence():
    cutoff = 0.2
    direct = exact_exponent(cutoff, 0)
    assert_allclose(direct, white_fraction(cutoff), atol=1e-14)
    early_clock_probability = -expm1(-direct)
    print(f"Shared prefix Omega*t0={cutoff}, Gamma_DP*t0=1: exponent={direct:.9f}, "
          f"prefix-saturating clock probability={early_clock_probability:.9f}")
    for level in range(1, 6):
        amplitudes = signs(level)
        assert amplitudes[0] == 1
        for point in np.linspace(0.02, cutoff, 11):
            explicit = abs(explicit_filter(point, amplitudes))**2
            assert_allclose(explicit, product_filter_squared(point, level), rtol=1e-7)
        residual = exact_exponent(cutoff, level)
        estimate = (2**(level*(level-1))*cutoff**(2*level+1))/(pi*(2*level+1))
        allowed_early = -expm1(-residual)
        assert 0 < allowed_early < residual <= estimate
        fidelity = (1 + exp(-residual))/2
        print(f"Level {level}, total holds={len(amplitudes):2d}: exponent={residual:.9e}, "
              f"upper={estimate:.9e}, reference={fidelity:.9f}, "
              f"early event ceiling={allowed_early:.9e}")
        if level == 3:
            total_variation = sqrt(-expm1(-2*residual))
            assert total_variation < 0.009
            print(f"Level 3 early record: total variation <= {total_variation:.9f}, "
                  f"best balanced path guess <= {(1+total_variation)/2:.9f}")


def check_scaled_continuation():
    # The first cell stays fixed, even when later controls use larger amplitudes.
    cutoff = 0.4
    for order in (2, 4, 8):
        amplitudes = np.array([(-1)**j * comb(order, j) for j in range(order+1)])
        expected = quad(lambda t: (
            (2*sin(t/2)/t)**2 * (2*sin(t/2))**(2*order)/pi
        ), 0, cutoff, epsabs=1e-24, epsrel=1e-12)[0]
        actual = quad(lambda t: abs(explicit_filter(t, amplitudes))**2/pi,
                      0, cutoff, epsabs=1e-24, epsrel=1e-12)[0]
        upper = cutoff**(2*order+1)/(pi*(2*order+1))
        assert_allclose(expected, actual, rtol=2e-6)
        assert expected <= upper
        print(f"Scaled continuation: order={order}, peak amplitude={max(abs(amplitudes))}, "
              f"exponent={expected:.9e}")


def check_mismatch_bound():
    cutoff, level = 0.2, 3
    nominal = signs(level)
    deviated = nominal.copy()
    deviated[1] += 0.01
    duration_weight = np.sum(abs(deviated-nominal))
    actual = quad(lambda t: abs(explicit_filter(t, deviated))**2/pi, 0, cutoff)[0]
    limit = (sqrt(exact_exponent(cutoff, level)) + sqrt(cutoff/pi)*duration_weight)**2
    assert actual <= limit
    print(f"One late cell error 0.01: simulated exponent={actual:.9e}, "
          f"triangle bound={limit:.9e}")


if __name__ == "__main__":
    check_bounded_sequence()
    check_scaled_continuation()
    check_mismatch_bound()
    print("All shared-prefix, finite reversal and calibration checks passed.")
