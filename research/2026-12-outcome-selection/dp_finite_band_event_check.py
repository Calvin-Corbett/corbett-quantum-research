#!/usr/bin/env python3
"""Check the vacuum threshold and the event/echo constraints of a finite band."""

from fractions import Fraction
from itertools import permutations
from math import cos, exp, floor, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import sici


def white_fraction(x):
    return (2/pi)*(sici(x)[0] - (1-cos(x))/x)


def echoes(x):
    # Units of Gamma_DP*H for both exponents.
    direct = white_fraction(x)
    reversed_ = 2*white_fraction(x/2)-direct
    return direct, reversed_


def check_noise_and_clock():
    for x in (0.05, 0.4, 1.0, 2.0, 8.0):
        direct, reversed_ = echoes(x)
        numerical = (4/pi)*quad(lambda t: (sin(t/2)/t)**2, 0, x)[0]
        echo_integral = (16/pi)*quad(lambda t: sin(t/4)**4/t**2, 0, x)[0]
        assert_allclose((direct, reversed_), (numerical, echo_integral), rtol=3e-8)
        assert direct > reversed_ >= 0
        survival = exp(-direct)
        # The no-event state plus the two Born-weighted projectors equals the
        # finite-band unread state at the same uninterrupted hold deadline.
        state = np.array([[0.7, sqrt(0.21)], [sqrt(0.21), 0.3]])
        mixed = survival*state+(1-survival)*np.diag(np.diag(state))
        expected = state * np.array([[1, survival], [survival, 1]])
        assert_allclose(mixed, expected, atol=1e-14)
        print(f"Omega*H={x:.2f}, Gamma_DP*H=1: D_hold={direct:.9f}, "
              f"F_colored_echo={(1+exp(-reversed_))/2:.9f}, "
              f"F_sharp_clock={(1+survival)/2:.9f}")
    small = 0.02
    direct, reversed_ = echoes(small)
    assert_allclose(direct, small/pi, rtol=2e-5)
    assert_allclose(reversed_, small**3/(48*pi), rtol=2e-5)
    for target in (0.9, 0.99):
        cutoff = brentq(lambda x: white_fraction(x)-target, 0.01, 200)
        print(f"Minimum Omega*H for {target:.0%} of white exponent={cutoff:.9f}")


def minkowski_square(vector):
    return vector[0]**2 - np.dot(vector[1:], vector[1:])


def check_order_hierarchy():
    mass = 1.0
    for bandwidth in map(Fraction, ("1.3", "0.8", "0.51", "0.2")):
        order = max(2, floor(2/bandwidth)+1)
        assert order*bandwidth > 2
        assert (order-1)*bandwidth <= 2 or order == 2
        energy = min(1.04, (1 + float(order*bandwidth)/2)/2)
        transfer_frequency = 2*energy/order
        assert 0 < transfer_frequency < bandwidth
        radius = 1.25*transfer_frequency
        angles = 2*pi*np.arange(order)/order
        transfers = np.column_stack((np.full(order, transfer_frequency),
                                     radius*np.cos(angles), radius*np.sin(angles),
                                     np.zeros(order)))
        goal = np.array([2*energy, 0, 0, 0])
        assert_allclose(np.sum(transfers, axis=0), goal, atol=1e-14)
        assert all(minkowski_square(q) < 0 for q in transfers)
        outgoing = np.array([energy, 0, 0, sqrt(energy**2-mass**2)])
        assert_allclose(minkowski_square(outgoing), mass**2, atol=1e-14)
        # The temporal part is bounded for every partial sum, even at N=11.
        assert all(abs(energy-j*transfer_frequency) < mass for j in range(1, order))

        if order <= 4:
            ordered_amplitudes = []
            for sequence in permutations(transfers):
                intermediate = np.cumsum(sequence, axis=0)[:-1]
                denominators = [minkowski_square(outgoing-partial)-mass**2
                                for partial in intermediate]
                assert all(value < 0 for value in denominators)
                ordered_amplitudes.append(np.prod(1/np.array(denominators)))
            assert all(np.sign(value) == (-1)**(order-1) for value in ordered_amplitudes)
            print(f"Omega/m={float(bandwidth):.2f}: first pair probability order g^{2*order}, "
                  f"stripped mean amplitude={np.mean(ordered_amplitudes):.9f}")
        else:
            print(f"Omega/m={float(bandwidth):.2f}: first pair probability order g^{2*order}, "
                  "partial-energy sign bound verified")


if __name__ == "__main__":
    check_noise_and_clock()
    check_order_hierarchy()
    print("All finite-band, selection-clock and perturbative-order checks passed.")
