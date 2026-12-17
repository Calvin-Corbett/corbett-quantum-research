"""Check force-selective number states and their loss and geometry limits."""

from math import exp, pi, sin, sqrt

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq
from scipy.special import eval_laguerre, jn_zeros


def displacement(distance, size=44):
    annihilation = np.diag(np.sqrt(np.arange(1, size)), 1)
    return expm(distance * (annihilation.T - annihilation))


def check_overlaps():
    for distance in (0.12, 0.7, 1.0, 1.4):
        computed = np.diag(displacement(distance))[:9]
        expected = exp(-distance**2 / 2) * eval_laguerre(np.arange(9), distance**2)
        np.testing.assert_allclose(computed, expected, atol=2e-14)

    scaled_roots = [n * brentq(lambda x: eval_laguerre(n, x), 0, 2 / n) for n in (1, 32, 512, 4096)]
    bessel_limit = jn_zeros(0, 1)[0] ** 2 / 4
    np.testing.assert_allclose(scaled_roots[0], 1, atol=1e-14)
    assert np.all(np.diff(scaled_roots) > 0)
    np.testing.assert_allclose(scaled_roots[-1], bessel_limit, rtol=1.5e-4)
    return bessel_limit


def check_loss():
    full = displacement(1.0)
    np.testing.assert_allclose(full[1, 1], 0, atol=2e-14)
    limits = []
    for transmission in (0.95, 0.99, 0.9999, 0.999999):
        displaced = displacement(sqrt(transmission))
        outputs = displaced[:, :2]
        state = (outputs * np.array([1 - transmission, transmission])) @ outputs.T
        assert abs(displaced[0, 0]) > 0
        limits.append(1 - np.trace(state[:2, :2]))
    np.testing.assert_allclose(limits[-1], 1 - exp(-1), rtol=2e-6)
    np.testing.assert_allclose(abs(full[0, 1]) ** 2, exp(-1), rtol=1e-13)
    return limits[-1]


def physical_scale(bessel_limit):
    gravitational_constant, hbar = 6.67430e-11, 1.054571817e-34
    source_mass = probe_mass = 1e-14
    range_to_probe, source_offset = 50e-6, 1e-6
    angular_frequency, duration = 2 * pi, 0.1
    force = gravitational_constant * source_mass * probe_mass * (
        (range_to_probe - source_offset) ** -2 - (range_to_probe + source_offset) ** -2
    )
    zero_point = sqrt(hbar / (2 * probe_mass * angular_frequency))
    drive_integral = force * (2 * sin(angular_frequency * duration / 2) / angular_frequency)
    amplitude = zero_point * drive_integral / hbar
    count = bessel_limit / amplitude**2
    spread = zero_point * sqrt(2 * count + 1)
    minimum_duration = pi * hbar / (2 * force * 1e-6)
    np.testing.assert_allclose(
        [force, amplitude, count, spread, minimum_duration],
        [2.1374856465e-31, 5.7755411972e-9, 4.3343282072e16, 0.008529214633, 774.9841685],
        atol=0,
        rtol=2e-9,
    )
    return count, spread, minimum_duration


def main():
    limit = check_overlaps()
    ceiling = check_loss()
    count, spread, duration = physical_scale(limit)
    print(f"First-root large-number scale: {limit:.10f}")
    print(f"Single-quantum exact-success ceiling at transmission 0.999999: {ceiling:.8%}")
    print(f"Gravity extrapolation: {count:.8e} quanta, position rms {spread:.8e} m")
    print(f"Bounded linear-force model minimum hold time: {duration:.7f} s")
    print("Checked the displacement matrix, four first zeros, and the nonzero-loss support ceiling.")


if __name__ == "__main__":
    main()
