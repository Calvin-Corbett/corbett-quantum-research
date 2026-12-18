#!/usr/bin/env python3
"""Test the kick spectrum and first-count instrument of Newtonian scattering."""

from math import asin, exp, pi, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad

from mirror_dp_hold_selector_check import G, HBAR, MASS, SUPPORT

LOW_BAND = (0.4, 0.5)
HIGH_BAND = (1.0, 1.2)
SIGMA = 1e-6


def speed_weight(k, speeds):
    """The entries give the maximum dimensionless transfer, v, and density."""
    return sum(density / speed for limit, speed, density in speeds if k <= limit)


def radial_band(bounds, speeds):
    low, high = bounds
    breaks = [limit for limit, _, _ in speeds if low < limit < high]
    return quad(lambda k: exp(-k*k)*speed_weight(k, speeds)/k**3,
                low, high, points=breaks, epsabs=1e-13)[0]


def angular_band(bounds, speeds):
    """Evaluate the original flux-weighted Rutherford angular integral."""
    low, high = bounds
    total = 0
    for limit, speed, density in speeds:
        if low >= limit:
            continue
        first = 2 * asin(low / limit)
        last = 2 * asin(min(high / limit, 1))

        def angular_integrand(angle):
            transfer = limit * sin(angle / 2)
            return sin(angle) * exp(-transfer**2) / transfer**4

        total += (density/speed) * (limit**2/4) * quad(angular_integrand, first, last)[0]
    return total


def check_spectral_shape():
    dp_low = quad(lambda k: exp(-k*k), *LOW_BAND)[0]
    dp_high = quad(lambda k: exp(-k*k), *HIGH_BAND)[0]
    print(f"DP rate weights: low={dp_low:.9f}, high={dp_high:.9f}, ratio={dp_high/dp_low:.9f}")
    for speeds in (((4, 1, 1),), ((0.45, 0.1125, 0.4), (1.1, 0.275, 0.3), (4, 1, 0.3))):
        low = radial_band(LOW_BAND, speeds)
        high = radial_band(HIGH_BAND, speeds)
        assert_allclose((low, high), (angular_band(LOW_BAND, speeds),
                                      angular_band(HIGH_BAND, speeds)), rtol=2e-12)
        ratio = (high/dp_high) / (low/dp_low)
        assert 0 < ratio <= 1/8
        print(f"{len(speeds)} incident speed component(s): high/low raw={high/low:.9f}, "
              f"DP-normalized high/low={ratio:.9f}")


def check_illustrative_counts():
    speed, density = 100.0, 1e12
    projectile = 87 * 1.66053906660e-27
    reduced = projectile * MASS / (projectile + MASS)
    somf = G * MASS * projectile / (HBAR * speed)
    max_transfer = 2 * reduced * speed * SIGMA / HBAR
    np.testing.assert_array_less(1.2, max_transfer)
    prefactor = 8*pi*G**2*MASS**2*projectile**2*SIGMA**2/HBAR**2
    rate = prefactor * radial_band(LOW_BAND, ((max_transfer, speed, density),))
    dp_total = G*MASS**2/(sqrt(pi)*HBAR*SIGMA)
    dp_rate = dp_total * (2/sqrt(pi)) * quad(lambda k: exp(-k*k), *LOW_BAND)[0]
    print(f"Illustrative 87 u gas: max transfer k*sigma={max_transfer:.6e}, "
          f"Sommerfeld parameter={somf:.6e}")
    print(f"Low band counts per second: Newtonian={rate:.9e}, DP={dp_rate:.9e}")


def mirror_amplitude(transfer, branch):
    # k is in inverse meters. The argument also contains the directional cosine.
    shift = branch * 1e-6
    recoil = -MASS/SUPPORT * shift
    axial = transfer * 0.63
    form = MASS*np.exp(1j*axial*shift) + (
        SUPPORT*np.cos(axial*50e-6)*np.exp(1j*axial*recoil)
    )
    # Common radial coupling factors are irrelevant to the conditioned update.
    return form * exp(-0.5*(transfer*SIGMA)**2)


def check_first_count():
    target = np.array([1, 1], dtype=complex)/sqrt(2)
    raw_fidelities = []
    for transfer in np.linspace(0.4, 1.2, 100) / SIGMA:
        left, right = (mirror_amplitude(transfer, branch) for branch in (-1, 1))
        assert_allclose(left, np.conj(right), rtol=1e-13)
        assert_allclose(abs(left)**2, abs(right)**2, rtol=2e-13)
        tagged_state = np.array([left, right]) * target
        tagged_state /= np.linalg.norm(tagged_state)
        undo = np.conj(np.array([left, right])) / np.array([abs(left), abs(right)])
        recovered = tagged_state * undo
        assert_allclose(abs(np.vdot(target, recovered))**2, 1, atol=3e-15)
        raw_fidelities.append(abs(np.vdot(target, tagged_state))**2)
    projective_mixture = np.eye(2)/2
    fidelity = np.vdot(target, projective_mixture @ target).real
    assert_allclose(fidelity, 0.5)
    print(f"Mirror first counts: raw reference fidelity in sampled channel "
          f"[{min(raw_fidelities):.9f}, {max(raw_fidelities):.9f}], "
          "corrected=1.000000000, sharp-first-count ceiling=0.500000000")


if __name__ == "__main__":
    check_spectral_shape()
    check_illustrative_counts()
    check_first_count()
    print("All recoil spectrum and first-count reference checks passed.")
