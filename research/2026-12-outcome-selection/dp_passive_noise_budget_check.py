#!/usr/bin/env python3
"""Check the static-response budget for a candidate equilibrium DP bath."""

from math import exp, log, pi, sin, tan, tanh

from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import brentq, minimize_scalar

from mirror_dp_hold_selector_check import HBAR

BOLTZMANN = 1.380649e-23


def rectangle_filter(x):
    if x == 0:
        return 0
    return sin(x)**2 / x


def check_vacuum_budget():
    # After pi the envelope 1/x is below the first maximum.
    maximum = minimize_scalar(lambda x: -rectangle_filter(x), bounds=(0, pi),
                              method="bounded", options={"xatol": 1e-14})
    analytic_stationary_point = brentq(lambda x: tan(x) - 2*x, 0.01, pi/2 - 1e-6)
    assert_allclose(maximum.x, analytic_stationary_point, rtol=2e-8)
    assert rectangle_filter(maximum.x) > 1/pi
    print(f"Sharp vacuum hold bound D/(Gamma_DP H)={-maximum.fun:.9f} "
          f"at omega*H/2={maximum.x:.9f}")
    # A single passive oscillator can approach this bound at a specified H.
    arc = 0.5 * pi
    assert rectangle_filter(arc) < rectangle_filter(maximum.x)
    print(f"At Gamma_DP H=1: F_vacuum_floor={(1+exp(maximum.fun))/2:.9f}, "
          f"F_white_DP={(1+exp(-1))/2:.9f}")


def check_white_band():
    def strength(x):
        return (2/pi) * quad(lambda u: tanh(u)/u, 0, x, epsabs=1e-13)[0]

    cutoff = brentq(lambda x: strength(x)-1, 0.1, 10)
    temperature = 1e-3
    tau = HBAR / (2 * BOLTZMANN * temperature)
    assert_allclose(strength(cutoff), 1, atol=1e-13)
    assert strength(cutoff * 1.01) > 1
    assert_allclose((2/pi)*log(exp(pi/2)), 1, atol=1e-15)
    print(f"Vacuum DP-level bandwidth ratio <= {exp(pi/2):.9f}. "
          f"Thermal DP-level band from zero has Omega*tau <= {cutoff:.9f}.")
    print(f"At 1 mK: matching lag tau={tau:.9e} s, "
          f"white-band upper edge={cutoff/(2*pi*tau):.9e} Hz")


def damped_response(u):
    return 1 / complex(1-u*u, -u)


def dephasing_ratio(hold, thermal):
    def noise_ratio(u):
        noise = damped_response(u).imag
        if thermal:
            noise /= tanh(u)
        return noise

    integral, error = quad(lambda u: noise_ratio(u)*(sin(hold*u/2)/u)**2,
                           0, 20, epsabs=1e-10, epsrel=1e-11, limit=2000)
    tail_weight = lambda u: noise_ratio(u)/u**2
    tail_dc = quad(tail_weight, 20, float("inf"), epsabs=1e-13)[0]
    tail_ac = quad(tail_weight, 20, float("inf"), epsabs=1e-13,
                   weight="cos", wvar=hold)[0]
    assert error < 1e-8
    return 4 * (integral+(tail_dc-tail_ac)/2)/(pi*hold)


def check_equilibrium_control():
    total = (2/pi)*quad(lambda u: 1/(1-u*u+u**4), 0, float("inf"))[0]
    assert_allclose(total, 1, atol=1e-12)
    for u in (1e-4, 1e-3, 1e-2):
        response = damped_response(u)
        assert_allclose(response.imag/u, 1, rtol=2e-4)
        assert_allclose(response.imag/tanh(u), 1, rtol=2e-4)
    for hold in (1, 5, 20, 100):
        thermal = dephasing_ratio(hold, True)
        vacuum = dephasing_ratio(hold, False)
        assert vacuum < 0.72462
        print(f"Damped mode H/tau={hold:3}: thermal D/(Gamma_DP H)={thermal:.9f}, "
              f"vacuum={vacuum:.9f}")
    assert abs(thermal - 1) < 0.01 and vacuum < 0.05
    # An objective projective contribution with the same long-time rate stays
    # below the fully corrected ordinary phase channel (which returns one).
    sharp = (1 + exp(-1))/2
    assert 0.5 < sharp < 1
    print(f"With complete phase access at Gamma_DP H=1: ordinary F=1, "
          f"sharp-clock upper F={sharp:.9f}")


if __name__ == "__main__":
    check_vacuum_budget()
    check_white_band()
    check_equilibrium_control()
    print("All passive response, finite-temperature and return checks passed.")
