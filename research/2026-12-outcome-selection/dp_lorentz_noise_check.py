#!/usr/bin/env python3
"""Check the Lorentz-invariant scalar spectrum and its light-cone contribution."""

from math import cos, exp, log, log1p, pi, sqrt

from numpy.testing import assert_allclose
from scipy.integrate import quad


def pulse_power(frequency, duration, notch=None):
    density = duration * exp(-(duration * frequency)**2) / sqrt(pi)
    if notch is None:
        return density
    delay = pi / notch
    normalization = (1 + exp(-(delay / (2*duration))**2)) / 2
    return density * cos(delay * frequency / 2)**2 / normalization


def response(k, regulator, duration, notch=None):
    """Unit smearing width. Integrate after removing the known logarithm."""
    edge = pulse_power(k, duration, notch)
    regulator_squared = regulator**2

    def integrand(frequency):
        invariant = (k-frequency)*(k+frequency)
        density = pulse_power(frequency, duration, notch)
        return 2 * (exp(-invariant)*density - frequency*edge/k) / (
            invariant + regulator_squared
        )

    remainder = quad(integrand, 0, k, epsabs=5e-11, epsrel=1e-10, limit=400)[0]
    return remainder + edge * log1p(k*k/regulator_squared)/k


def direct_response(k, regulator, duration, notch=None):
    def integrand(frequency):
        invariant = (k-frequency)*(k+frequency)
        return 2 * exp(-invariant)*pulse_power(frequency, duration, notch) / (
            invariant + regulator**2
        )

    return quad(integrand, 0, k, epsabs=1e-11, epsrel=1e-10, limit=400)[0]


def check_regulator():
    k, duration = 1.0, 1.0
    white = exp(-k*k)/k**2
    edge_coefficient = pulse_power(k, duration)/k
    for tune in (None, k):
        area = 2*quad(lambda v: pulse_power(v, duration, tune), 0, float("inf"))[0]
        assert_allclose(area, 1, atol=1e-13)
    ordinary, notched = [], []
    for regulator in (0.1, 0.01, 0.001, 1e-5):
        broad = response(k, regulator, duration)
        notch = response(k, regulator, duration, notch=k)
        if regulator >= 0.001:
            assert_allclose(broad, direct_response(k, regulator, duration), rtol=3e-10)
            assert_allclose(notch, direct_response(k, regulator, duration, notch=k),
                            rtol=3e-10)
        ordinary.append(broad)
        notched.append(notch)
        print(f"mu*sigma={regulator:.0e}: static/DP={1/(1+regulator**2):.9f}, "
              f"finite pulse/white={broad/white:.9f}, notched pulse/white={notch/white:.9f}")
    log_slope = (ordinary[-1]-ordinary[-2])/log((0.001/1e-5)**2)
    assert_allclose(log_slope, edge_coefficient, rtol=1e-5)
    assert_allclose(notched[-1], notched[-2], rtol=3e-6)
    print(f"Coefficient of log(1/mu^2): measured={log_slope:.9f}, exact={edge_coefficient:.9f}")
    white_exponent = 0.1
    returns = [(1 + exp(-white_exponent*weight/white))/2
               for weight in (white, ordinary[2], notched[2])]
    assert returns[1] < returns[2] < returns[0]
    print(f"At mu*sigma=1e-3 and white exponent 0.1: F_white={returns[0]:.9f}, "
          f"F_invariant={returns[1]:.9f}, F_notched={returns[2]:.9f}")


def check_bandwidth_and_hold():
    def coefficient(k, notch=None):
        return pulse_power(k, 1, notch)/k

    for half_width in (0.1, 0.05, 0.025):
        bounds = (1-half_width, 1+half_width)
        ordinary = quad(coefficient, *bounds)[0]
        notched = quad(lambda k: coefficient(k, notch=1), *bounds)[0]
        suppression = notched/ordinary
        assert 1 < suppression/half_width**2 < 2
        print(f"Band half-width={half_width:.3f}: notched/ordinary log coefficient={suppression:.9f}")
    regulator = 0.001
    static = exp(-1)/(1+regulator**2)
    for duration in (3, 10, 30, 100):
        ratio = response(1, regulator, duration)/static
        print(f"Fixed regulator, Gaussian duration={duration:3}: finite pulse/static={ratio:.9f}")
    assert_allclose(ratio, 1, rtol=2e-4)


if __name__ == "__main__":
    check_regulator()
    check_bandwidth_and_hold()
    print("All cone singularity, notch and static-limit checks passed.")
