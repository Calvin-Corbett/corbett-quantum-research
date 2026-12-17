"""Verify the tidal mode-exchange record and vacuum-loss filter."""

from math import atan, pi, sin, sqrt

import numpy as np
from scipy.linalg import expm


SIGMA_X = np.array([[0, 1], [1, 0]])
SIGMA_Z = np.diag([1, -1])


def test_tidal_sign():
    radius, transverse, step = 1.0, 0.3, 1e-4
    expected = 3 * transverse * radius / (transverse**2 + radius**2) ** 2.5
    for label in (-1, 1):
        def potential(x, y):
            return -1 / np.hypot(x - label * transverse, y - radius)

        cross = (
            potential(step, step) - potential(step, -step)
            - potential(-step, step) + potential(-step, -step)
        ) / (4 * step**2)
        np.testing.assert_allclose(cross, -label * expected, rtol=1e-7)


def check_controls(rate, detuning, hold, eta_x, eta_y):
    states = np.array([
        expm(-1j * hold * (0.5 * detuning * SIGMA_Z - sign * rate * SIGMA_X))[:, 0]
        for sign in (-1, 1)
    ])
    oscillation = np.hypot(rate, detuning / 2)
    transferred = (rate / oscillation * sin(hold * oscillation)) ** 2
    np.testing.assert_allclose(np.abs(states[:, 1]) ** 2, transferred, atol=1e-14)
    received = states * np.sqrt([eta_x, eta_y])
    retained_weights = [eta_x * (1 - transferred), eta_y * transferred]
    exact = 2 * min(retained_weights)
    overlap = abs(np.vdot(received[0], received[1]))
    np.testing.assert_allclose(np.linalg.norm(received[0]) ** 2 - overlap, exact, atol=2e-14)

    # Both definite inputs share these loss probabilities in each arm.
    # Attenuating the larger output makes the conditional states orthogonal.
    extra_transmission = min(retained_weights) / np.array(retained_weights)
    balanced = received * np.sqrt(extra_transmission)
    np.testing.assert_allclose(np.linalg.norm(balanced, axis=1) ** 2, exact, atol=2e-14)
    np.testing.assert_allclose(np.vdot(balanced[0], balanced[1]), 0, atol=2e-14)
    return exact


def main():
    test_tidal_sign()
    for detuning in (0.0, 0.3, 1.0, 3.4):
        for hold in (0.21, 0.48, 1.22):
            check_controls(0.9, detuning, hold, 0.8, 0.5)

    eta_x, eta_y = 0.8, 0.5
    optimum = check_controls(1.0, 0.0, atan(sqrt(eta_x / eta_y)), eta_x, eta_y)
    np.testing.assert_allclose(optimum, 2 * eta_x * eta_y / (eta_x + eta_y))
    fidelity_ceiling = 1 - optimum / 2
    np.testing.assert_allclose(fidelity_ceiling, 0.6923076923077)

    g, mass, offset, distance = 6.67430e-11, 1e-14, 1e-6, 50e-6
    tidal = 3 * g * mass * offset * distance / np.hypot(offset, distance) ** 5
    rate = tidal / (4 * pi)
    wait = pi / (4 * rate)
    frequency_gap = rate / pi
    np.testing.assert_allclose([tidal, rate, wait, frequency_gap],
                               [3.20046257722e-13, 2.54684719673e-14, 3.08380559465e13, 8.10686641317e-15],
                               atol=0, rtol=2e-10)
    print(f"Optimized exact labels at 80% and 50% transmission: {optimum:.8%}")
    print(f"Bell fidelity ceiling for an actual conclusive record: {fidelity_ceiling:.8%}")
    print(f"Tidal exchange={rate:.8e} s^-1, resonant wait={wait / 31557600:.5f} yr, detuning cap={frequency_gap:.8e} Hz")
    print("Checked both tidal signs, 12 detuned settings, and the balanced filter.")


if __name__ == "__main__":
    main()
