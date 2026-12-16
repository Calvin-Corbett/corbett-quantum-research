"""Check confidence limits and echo statistics for differential delay jitter."""

from math import cos, exp, expm1, pi, sin, sqrt

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.linalg import eigh


def rail_state(mean_delay, sigma, frequency):
    phase = np.exp(1j * frequency * mean_delay - 0.5 * (frequency * sigma) ** 2)
    return np.array([[1, phase], [phase.conjugate(), 1]]) / 2


def check_sector_bound(rng):
    for _ in range(96):
        frequency = rng.uniform(0.03, 8)
        separation = rng.uniform(-2, 2)
        sigma = rng.uniform(0.025, 0.7)
        state0 = rail_state(0, sigma, frequency)
        state1 = rail_state(separation, sigma, frequency)
        u = abs(sin(frequency * separation / 2)) / sqrt(expm1((frequency * sigma) ** 2))
        predicted = (sqrt(1 + u**2) + u) ** 2
        realized = eigh(state0, state1, eigvals_only=True)[-1]
        np.testing.assert_allclose(realized, predicted, rtol=7e-11)

        optimum_error = 0.5 * (1 - u / sqrt(1 + u**2))
        universal = 0.5 * (1 - abs(separation) / sqrt(separation**2 + 4 * sigma**2))
        assert optimum_error >= universal - 5e-15
        direction = rng.normal(size=2) + 1j * rng.normal(size=2)
        p0 = np.vdot(direction, state0 @ direction).real
        p1 = np.vdot(direction, state1 @ direction).real
        assert p1 / (p0 + p1) >= optimum_error - 2e-15


def check_ports_and_echo():
    delay, sigma, frequency = pi, 0.5, 1
    nodes, weights = hermgauss(32)
    delays = sqrt(2) * sigma * nodes
    probability_weights = weights / sqrt(pi)
    norm = 2 * sqrt(2)
    rival = np.exp(-1j * frequency * np.array([delay, 0]))
    wrapped = np.exp(-1j * frequency * (np.array([0, delay])[:, None] + delays))
    amplitude = (wrapped[:, :, None] - rival) / norm
    exact_port_data = np.abs(amplitude) ** 2
    integrated = np.einsum("jnk,n->jk", exact_port_data, probability_weights)

    coherence = exp(-0.5 * (frequency * sigma) ** 2)
    expected_true = (1 - coherence * cos(frequency * delay)) / 4
    expected_false = (1 - coherence) / 4
    np.testing.assert_allclose(integrated, [[expected_true, expected_false], [expected_false, expected_true]])

    ready_amplitudes = np.column_stack((integrated, 1 - integrated.sum(axis=1)))
    returned_contrast = ready_amplitudes[0] @ ready_amplitudes[1]
    np.testing.assert_allclose(returned_contrast, 2 * expected_true * expected_false + (1 - expected_true - expected_false) ** 2)

    matched_references = np.exp(-1j * frequency * (np.array([delay, 0])[:, None] + delays))
    common_mode = (wrapped[:, :, None] - matched_references.T) / norm
    common_probabilities = np.einsum("jnk,n->jk", np.abs(common_mode) ** 2, probability_weights)
    np.testing.assert_allclose(common_probabilities, np.eye(2) / 2, atol=1e-14)

    error_given_click = expected_false / (expected_true + expected_false)
    np.testing.assert_allclose(error_given_click, (1 - coherence) / 2)
    return expected_true, expected_false, error_given_click, returned_contrast


def main():
    check_sector_bound(np.random.default_rng(202612162338))
    true, false, error, echo = check_ports_and_echo()
    print(f"True and false dark-port probabilities: {true:.8%}, {false:.8%}")
    print(f"Accepted path error: {error:.8%}; objective port return contrast: {echo:.8f}")
    print("Checked 96 spectral sectors, Gaussian delay integration and exact common-mode cancellation.")


if __name__ == "__main__":
    main()
