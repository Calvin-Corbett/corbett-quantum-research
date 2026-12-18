#!/usr/bin/env python3
"""Check the rate of a sharp white clock and the optimal late OU continuation."""

from math import exp, expm1, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad


def continuation(gamma_white, gamma_color, omega, prefix):
    r = sqrt(1 + gamma_color/gamma_white)
    buildup = -expm1(-omega*prefix)
    amplitude = (r-1)*buildup
    exponent = gamma_white*prefix + gamma_color*(prefix-buildup/omega)
    minimum = exponent - gamma_color*buildup**2*(r-1)/(2*omega*(r+1))
    return amplitude, omega*r, exponent, minimum


def future_cost(gamma_white, gamma_color, omega, prefix, amplitude, decay, duration):
    _, _, baseline, _ = continuation(gamma_white, gamma_color, omega, prefix)
    buildup = -expm1(-omega*prefix)
    cross = -gamma_color*buildup*amplitude*(-expm1(-(decay+omega)*duration))/(decay+omega)
    white = gamma_white*amplitude**2*(-expm1(-2*decay*duration))/(2*decay)

    def triangle(t):
        # Evaluate the quadratic form using just one triangle of its symmetric kernel.
        integrated = quad(lambda u: exp(-omega*(t-u)-decay*u), 0, t)[0]
        return exp(-decay*t)*integrated

    colored = gamma_color*omega*amplitude**2*quad(triangle, 0, duration)[0]
    return baseline + cross + white + colored


def check_optimal_future():
    gamma_white, gamma_color, omega, prefix = 0.01, 1, 1, 0.1
    amplitude, decay, baseline, minimum = continuation(
        gamma_white, gamma_color, omega, prefix
    )
    assert 0 < amplitude < 1
    cost = future_cost(gamma_white, gamma_color, omega, prefix, amplitude, decay, 8/decay)
    truncation_bound = (gamma_white+gamma_color)*amplitude**2*exp(-16)/(2*decay)
    assert minimum <= cost <= minimum + truncation_bound
    for scale in (0.5, 0.8, 1.2):
        comparison = future_cost(gamma_white, gamma_color, omega, prefix,
                                 amplitude*scale, decay, 8/decay)
        assert comparison > cost
    conditioned_floor = gamma_color*(prefix-(-expm1(-prefix))-(-expm1(-prefix))**2/2)
    no_white_limit = continuation(1e-20, gamma_color, omega, prefix)[3]
    assert_allclose(conditioned_floor, no_white_limit, rtol=1e-8)
    print(f"OU with white floor {gamma_white}, Gamma_color=Omega=1, Omega*t0={prefix}:")
    print(f"  optimal late amplitude={amplitude:.9f}, decay/Omega={decay:.9f}")
    print(f"  prefix exponent={baseline:.9e}, optimal exponent={minimum:.9e}, "
          f"truncated exponent={cost:.9e}")
    print(f"  early event ceiling falls from {-expm1(-baseline):.9e} to "
          f"{-expm1(-minimum):.9e}, white clock probability={-expm1(-gamma_white*prefix):.9e}")
    print(f"  OU conditional exponent with zero white floor={conditioned_floor:.9e}")


def check_spectral_limit():
    # A zero-mean Gaussian cosine with many cycles is a calibrated narrowband
    # coupling sequence. Integrate its spectrum, rather than infer it from peaks.
    duration = 8.0
    gamma_white, gamma_color = 0.01, 1.0
    for carrier in (0, 1, 8, 40):
        def power(omega):
            return (exp(-0.5*(duration*(omega-carrier))**2)
                    + exp(-0.5*(duration*(omega+carrier))**2))**2

        low = max(0, carrier-1)
        high = carrier+1
        normalization = quad(power, low, high, epsabs=1e-13)[0]
        average = quad(lambda omega: power(omega) * (
            gamma_white + gamma_color/(1+omega**2)
        ), low, high, epsabs=1e-13)[0]/normalization
        assert average > gamma_white
        print(f"Carrier/Omega={carrier:2}: measured exponent per squared coupling={average:.9f}")
    assert average < 0.011


if __name__ == "__main__":
    check_optimal_future()
    check_spectral_limit()
    print("All white clock, finite continuation and zero-white limit checks passed.")
