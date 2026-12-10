"""Verify program coherence after a controlled measurement records a label."""

from math import sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh


Y = np.array([[0, -1j], [1j, 0]])
H = np.array([[1, 1], [1, -1]]) / sqrt(2)


def vector(rng, dim):
    state = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    return state / np.linalg.norm(state)


def projector(state):
    return np.outer(state, state.conj())


def psd_root(matrix):
    values, basis = eigh(matrix)
    assert values.min() > -1e-10
    return (basis * np.sqrt(np.maximum(values, 0))) @ basis.conj().T


def check_record_agreement(rng):
    count = 68
    q0 = np.diag([1, 0])
    q1 = np.diag([0, 1])
    for _ in range(count):
        basis = vector(rng, 2)
        for label in range(2):
            zb = np.diag([1 - label, label])
            xb = H @ zb @ H
            first = np.kron(q0, zb)
            second = np.kron(q1, xb)
            recorded = first + second
            rho = projector(np.kron(basis, vector(rng, 2)))
            coherent = recorded @ rho @ recorded
            resolved = first @ rho @ first + second @ rho @ second
            np.testing.assert_allclose(np.trace(coherent), np.trace(resolved), atol=1e-14)
            np.testing.assert_allclose(resolved[:2, 2:], 0, atol=1e-14)
            expected = np.sqrt(np.trace(coherent[:2, :2]).real * np.trace(coherent[2:, 2:]).real)
            np.testing.assert_allclose(np.linalg.norm(coherent[:2, 2:], ord="nuc"), expected, atol=1e-14)
    return count


def check_environment_visibility(rng):
    count = 64
    for _ in range(count):
        a, b = [vector(rng, 12).reshape(4, 3) for _ in range(2)]
        weights = rng.uniform(0.04, 1, size=2)
        a, b = a * sqrt(weights[0]), b * sqrt(weights[1])
        env_a, env_b = a.conj().T @ a, b.conj().T @ b
        root_a = psd_root(env_a)
        expected = np.trace(psd_root(root_a @ env_b @ root_a)).real
        cross = a @ b.conj().T
        left, singular, right = np.linalg.svd(cross)
        rotation = right.conj().T @ left.conj().T
        numerical = abs(np.trace(rotation @ cross))
        np.testing.assert_allclose(numerical, expected, atol=1e-13)
        np.testing.assert_allclose(singular.sum(), expected, atol=1e-13)
    return count


def check_two_reference_eraser(rng):
    count = 48
    for _ in range(count):
        theta = rng.uniform(0.01, np.pi - 0.01)
        left = np.array([1, 0])
        right = np.array([np.cos(theta / 2), np.sin(theta / 2)])
        distance = abs(np.vdot(left, right))
        # The two eigenvectors of Y have identical probabilities for either real state.
        eraser = eigh(Y)[1]
        amplitudes = eraser.conj().T @ np.column_stack([left, right])
        np.testing.assert_allclose(abs(amplitudes[:, 0]), abs(amplitudes[:, 1]))
        coherent = (1 + distance) / 2
        corrected = np.sum(abs(amplitudes[:, 0] * amplitudes[:, 1]))
        np.testing.assert_allclose(corrected, 1)
        assert 0.5 < coherent < 1
    return count


def check_timing(rng):
    count = 58
    for _ in range(count):
        first, second = sorted(rng.uniform(0.04, 8, size=2))
        hold = rng.uniform(0.01, 4)
        middle = (first + second) / 2
        survival_overlap = np.exp(-middle * hold)
        integral = quad(lambda t: sqrt(first * second) * np.exp(-middle * t), 0, hold)[0]
        expected = survival_overlap + sqrt(first * second) / middle * (1 - survival_overlap)
        np.testing.assert_allclose(expected, integral + survival_overlap, atol=1e-13)

        cross = np.log(second / first) / (second - first)
        cutoff = min(cross, hold)
        record_distance = np.exp(-first * cutoff) - np.exp(-second * cutoff)
        min_integral = quad(
            lambda t: min(first * np.exp(-first*t), second * np.exp(-second*t)),
            0, hold, points=[cutoff],
        )[0]
        np.testing.assert_allclose(
            min_integral + np.exp(-second * hold), 1 - record_distance, atol=1e-13,
        )
    return count


def main():
    rng = np.random.default_rng(656)
    total = sum([
        check_record_agreement(rng), check_environment_visibility(rng),
        check_two_reference_eraser(rng), check_timing(rng),
    ])
    print(f"{total} checks passed (sharp effects, environment overlap, erasure, and clock timing).")
    print(f"Two-reference X/Z case without erasure: F={(1 + 1/sqrt(2))/2:.6f}.")
    print("Matched basis clocks: full program Bell fidelity after a click is 1 in the ideal model.")
    print("4:1 clock rates: long-window program visibility is 0.8 even without extra leakage.")


if __name__ == "__main__":
    main()
