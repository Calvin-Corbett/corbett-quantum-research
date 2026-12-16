"""Check a stationary two-null-test receiver and its protected echo."""

from math import cos, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import roots_legendre


def receiver(frequency, source_delay, delays_for_tests):
    splitter = np.array([[1, 1], [1, -1]]) / sqrt(2)
    recombiner = np.array([[1, 1], [-1, 1]]) / sqrt(2)
    source = np.kron(np.eye(2), np.diag([1, np.exp(-1j * frequency * source_delay)]))
    references = np.diag(
        [np.exp(-1j * frequency * delays_for_tests[0]), 1,
         np.exp(-1j * frequency * delays_for_tests[1]), 1]
    )
    return np.kron(np.eye(2), recombiner) @ references @ source @ np.kron(splitter, splitter)


def check_exact_ports_and_echo():
    delays = np.array([0.31, 0.31 + pi])
    points, weights = roots_legendre(80)
    frequencies = 1 + 0.2 * points
    port_probabilities = np.zeros((3, 2))
    port_groups = ([1], [3], [0, 2])
    for frequency, weight in zip(frequencies, weights / 2, strict=True):
        for path, delay in enumerate(delays):
            operation = receiver(frequency, delay, delays[::-1])
            np.testing.assert_allclose(operation.conj().T @ operation, np.eye(4), atol=1e-14)
            output = operation[:, 0]
            expected = (np.exp(-1j * frequency * delay) - np.exp(-1j * frequency * delays[::-1])) / sqrt(8)
            np.testing.assert_allclose(output[[1, 3]], expected, atol=1e-14)
            np.testing.assert_allclose(output[1 + 2 * (1 - path)], 0, atol=1e-14)
            for index, ports in enumerate(port_groups):
                # Equals the amplitude of the initial mode after projecting,
                # applying the inverse, and integrating over the input spectrum.
                port_probabilities[index, path] += weight * np.linalg.norm(output[ports]) ** 2

    total_success = np.diag(port_probabilities[:2, :]).mean()
    expected_success = (1 + np.sinc(0.2)) / 4
    np.testing.assert_allclose(port_probabilities[:2, :], expected_success * np.eye(2), atol=1e-14)
    np.testing.assert_allclose(port_probabilities.sum(axis=0), [1, 1], atol=1e-14)
    projected_echo = port_probabilities[:, 0] @ port_probabilities[:, 1]
    coherent_echo = port_probabilities[:, 0].sum() * port_probabilities[:, 1].sum()
    np.testing.assert_allclose(projected_echo, (1 - total_success) ** 2, atol=1e-14)
    np.testing.assert_allclose(coherent_echo, 1, atol=1e-14)
    return total_success, projected_echo


def check_optimality_and_mismatch():
    for frequency in np.linspace(0.5, 1.5, 60):
        phases = np.exp(-1j * pi * frequency * np.arange(2))
        signals = np.column_stack((np.ones(2), phases)) / sqrt(2)
        overlap = abs(np.vdot(signals[0], signals[1]))
        effects = []
        for rival_phase in phases[::-1]:
            dark = np.array([1, -rival_phase]) / sqrt(2)
            effects.append(np.outer(dark, dark.conj()) / (1 + overlap))
        assert np.linalg.eigvalsh(np.eye(2) - sum(effects)).min() >= -3e-15
        for path, signal in enumerate(signals):
            np.testing.assert_allclose(np.vdot(signal, effects[path] @ signal), 1 - overlap, atol=3e-15)
            np.testing.assert_allclose(np.vdot(signal, effects[1 - path] @ signal), 0, atol=3e-15)

    optimum = quad(lambda w: 1 - abs(cos(pi * w / 2)), 0.8, 1.2, points=[1])[0] / 0.4
    misalignment = 0.01 * pi
    false = quad(lambda w: 0.5 * np.sin(w * misalignment / 2) ** 2, 0.8, 1.2)[0] / 0.4
    bound = misalignment**2 * (1.2**3 - 0.8**3) / (8 * 3 * 0.4)
    assert false <= bound
    np.testing.assert_allclose([optimum, false], [0.8442080527247, 0.0001250040277], rtol=2e-9)
    return optimum, false


def main():
    success, echo = check_exact_ports_and_echo()
    optimum, false = check_optimality_and_mismatch()
    print(f"Exact port probability: {success:.8%}, energy-diagonal optimum: {optimum:.8%}")
    print(f"False port at 1% delay error: {false:.8%}, projected return contrast: {echo:.8f}")
    print("Checked 80 spectral modes and the sector-wise discrimination ceiling at 60 frequencies.")


if __name__ == "__main__":
    main()
