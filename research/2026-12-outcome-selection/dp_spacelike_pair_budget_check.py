#!/usr/bin/env python3
"""Check a calibrated spacelike band's second-order vacuum-pair contribution."""

from math import asinh, atanh, exp, pi, sqrt

from numpy.testing import assert_allclose
from scipy.integrate import quad


def kinematics(energy, mass, first, second):
    q0 = energy + (second-first)/(4*energy)
    radius = sqrt(q0*q0 + first)
    offset = 2*energy**2 + (first+second)/2
    angular = 2*sqrt(energy**2-mass**2)*radius
    return q0, radius, offset, angular


def spectral_shape(invariant):
    return exp(-invariant)/invariant


def angular_weight(offset, angular):
    ratio = angular/offset
    if ratio == 0:
        return 2/offset**2
    return (1/(1-ratio**2) + atanh(ratio)/ratio)/offset**2


def contribution(mass, energy, lower, upper):
    def kernel(first, second):
        _, radius, offset, angular = kinematics(energy, mass, first, second)
        return pi*radius/(4*energy)*angular_weight(offset, angular)

    return quad(lambda first: spectral_shape(first) * quad(
        lambda second: spectral_shape(second)*kernel(first, second), lower, upper
    )[0], lower, upper)[0]


def check_two_spacelike_modes():
    mass, energy = 1.0, 1.2
    for first, second in ((0.01, 0.04), (0.1, 0.2), (1.0, 3.1)):
        q0, radius, offset, angular = kinematics(energy, mass, first, second)
        assert_allclose((radius**2-q0**2, radius**2-(2*energy-q0)**2), (first, second))
        assert offset > angular > 0
        direct = quad(lambda z: (
            (1/(-offset+angular*z) + 1/(-offset-angular*z))/2
        )**2, -1, 1)[0]
        assert_allclose(direct, angular_weight(offset, angular), rtol=1e-12)
    print("Both invariant transfers are spacelike, their sum is timelike, "
          "and the two internal contributions have the same sign.")


def check_static_band_budget():
    mass = 1.0
    for energy in (1.0, 1.2, 2.0):
        for lower, upper in ((0.01, 0.04), (0.1, 0.4)):
            weight = quad(spectral_shape, lower, upper)[0]
            bound = pi*weight**2/(2*(2*energy**2+upper)**2)
            value = contribution(mass, energy, lower, upper)
            assert value >= bound > 0
            print(f"E/m={energy:.1f}, static invariant band=[{lower:.2f},{upper:.2f}]: "
                  f"spectral weight={weight:.9f}, normalized pair integral={value:.9f}, "
                  f"guaranteed floor={bound:.9f}")


def check_boost_volume():
    pair_mass = 2.4
    for cutoff in (10.0, 100.0, 1000.0):
        closed = pi*(cutoff*sqrt(cutoff**2+pair_mass**2)
                     -pair_mass**2*asinh(cutoff/pair_mass))
        numerical = 2*pi*quad(lambda p: p*p/sqrt(p*p+pair_mass**2), 0, cutoff)[0]
        assert_allclose(closed, numerical, rtol=1e-11)
        print(f"Preferred-frame boost cutoff={cutoff:.0f}: "
              f"boost measure/(pi cutoff^2)={closed/(pi*cutoff**2):.9f}")


if __name__ == "__main__":
    check_two_spacelike_modes()
    check_static_band_budget()
    check_boost_volume()
    print("All double-transfer, calibrated-band and boost-measure checks passed.")
