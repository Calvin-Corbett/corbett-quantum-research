"""Check the monitored one-quantum loss receiver using oscillator matrices."""

from math import exp, sqrt

import numpy as np
from scipy.linalg import expm


SIZE = 32


def displacement(amplitude):
    diagonal = np.sqrt(np.arange(1, SIZE))
    annihilation = np.diag(diagonal, 1)
    return expm(amplitude * (annihilation.T - annihilation))


def branch_state(eta, amplitude):
    before_displacement = np.zeros((SIZE, SIZE))
    before_displacement[1, 0] = sqrt(eta)
    before_displacement[0, 1] = sqrt(1 - eta)
    signal = displacement(sqrt(eta) * amplitude)
    bath = displacement(sqrt(1 - eta) * amplitude)
    return signal @ before_displacement @ bath.T


def check_herald(eta):
    amplitude = sqrt(eta) / (1 + eta)
    plus = branch_state(eta, amplitude)
    minus = branch_state(eta, -amplitude)
    parity = (-1) ** np.arange(SIZE)
    np.testing.assert_allclose(minus, -parity[:, None] * plus * parity, atol=1e-14)
    probability = np.linalg.norm(plus, axis=0) ** 2
    np.testing.assert_allclose(probability, np.linalg.norm(minus, axis=0) ** 2, atol=1e-14)
    np.testing.assert_allclose(probability.sum(), 1, atol=1e-14)
    expected = exp(-(1 - eta) * amplitude**2) * (eta + (1 - eta) ** 2 * amplitude**2)
    np.testing.assert_allclose(probability[0], expected, atol=1e-13)
    np.testing.assert_allclose(minus[:, 0] @ plus[:, 0], 0, atol=1e-14)

    for candidate in (0.24, 0.5, 0.73):
        plus = branch_state(eta, candidate)
        minus = branch_state(eta, -candidate)
        closed_form = exp(-(1 + eta) * candidate**2) * (eta - (1 + eta) ** 2 * candidate**2)
        np.testing.assert_allclose(minus[:, 0] @ plus[:, 0], closed_form, atol=1e-14)

    if eta < 1:
        plus_at_root = branch_state(eta, 0.5)
        minus_at_root = branch_state(eta, -0.5)
        np.testing.assert_allclose(np.sum(minus_at_root * plus_at_root), 0, atol=1e-14)
        assert abs(minus_at_root[:, 0] @ plus_at_root[:, 0]) > 1e-6
    return probability[0]


def check_missed_counts():
    eta = 0.8
    amplitude = sqrt(eta) / (1 + eta)
    for unobserved in (0.08, 0.01, 0.0002):
        monitored = 1 - eta - unobserved
        before = np.array([[-monitored * amplitude, sqrt(unobserved)], [sqrt(eta), 0]])
        assert np.linalg.matrix_rank(before) == 2
        reduced = before @ before.T
        assert np.linalg.eigvalsh(reduced).min() > 0

        displacement_plus = displacement(sqrt(eta) * amplitude)
        displacement_minus = displacement(-sqrt(eta) * amplitude)
        shared_overlap = displacement_plus[:, 0] @ displacement_minus[:, 0]
        np.testing.assert_allclose(shared_overlap, exp(-2 * eta * amplitude**2), atol=1e-14)
        assert shared_overlap > 0


def main():
    rates = [check_herald(eta) for eta in (0.5, 0.8, 0.95, 1.0)]
    np.testing.assert_allclose(rates, [0.497132953786, 0.770854087138, 0.938823456265, 1.0])
    check_missed_counts()
    print(f"Exact vacuum-herald fraction at 50% and 80% transmission: {rates[0]:.8%}, {rates[1]:.8%}")
    print(f"All-trial Bell fidelity ceiling for an actual late choice at 80%: {1 - rates[1] / 2:.8%}")
    print("Checked four transmissions, bath-count parity, tuned overlaps and three missed-loss supports.")


if __name__ == "__main__":
    main()
