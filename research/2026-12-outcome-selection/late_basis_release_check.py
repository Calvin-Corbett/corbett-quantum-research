"""Verify one-excitation transfer and the limits of an early classical record."""

from math import log, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh


def psd_root(matrix):
    values, basis = eigh(matrix)
    assert values.min() > -1e-11
    return (basis * np.sqrt(np.maximum(values, 0))) @ basis.conj().T


def check_classical_bound(rng):
    count = 64
    for _ in range(count):
        probabilities = rng.dirichlet(np.ones(12))
        bloch = rng.normal(size=(12, 3))
        bloch *= rng.uniform(0, 1, 12)[:, None] / np.linalg.norm(bloch, axis=1)[:, None]
        report = rng.uniform(0, 1, (12, 2))
        error = (1 - abs(bloch[:, [0, 2]])) / 2
        q_sum = probabilities @ report.sum(axis=1)
        e_sum = probabilities @ (report * error).sum(axis=1)
        assert q_sum <= 1 + 2 * e_sum / (2 - sqrt(2)) + 1e-14
        # A mixture of random basis and bisector measurements saturates the bound.
        bisector_fraction = rng.uniform()
        q_sum = 1 + bisector_fraction
        e_sum = bisector_fraction * (1 - 1 / sqrt(2))
        np.testing.assert_allclose(q_sum, 1 + 2 * e_sum / (2 - sqrt(2)))
    return count


def check_single_rail(rng):
    count = 54
    for _ in range(count):
        emitted = rng.uniform(0.02, 0.98)
        population = rng.uniform(0.02, 0.98)
        a = sqrt(1 - population)
        b = sqrt(population) * np.exp(1j * rng.uniform(0, 2 * np.pi))
        joint = np.array([[a, sqrt(emitted) * b], [sqrt(1 - emitted) * b, 0]])
        received = joint.T @ joint.conj()
        np.testing.assert_allclose(np.linalg.det(received), emitted * (1 - emitted) * population**2)
        assert min(np.linalg.eigvalsh(received)) > 0
    return count


def causal_release(segments, targets):
    memories = np.zeros((2, 2), dtype=complex)
    memory_map = np.zeros((2, 0), dtype=complex)
    prior = 0
    gram = np.zeros((2, 2), dtype=complex)
    released = []
    for segment, target in zip(segments, targets, strict=True):
        incoming = np.vstack((memories, segment))
        gram += segment.conj().T @ segment
        memories = psd_root(gram - target * np.eye(2))
        outgoing = np.vstack((sqrt(target - prior) * np.eye(2), memories))
        step = outgoing @ np.linalg.pinv(incoming)
        assert np.linalg.norm(step, ord=2) <= 1 + 1e-12
        span = np.block([
            [memory_map, np.zeros((2, segment.shape[0]))],
            [np.zeros((segment.shape[0], memory_map.shape[1])), np.eye(segment.shape[0])],
        ])
        response = step @ span
        released.append(response[:2])
        memory_map = response[2:]
        prior = target
    size = sum(len(segment) for segment in segments)
    return np.vstack([np.pad(block, ((0, 0), (0, size - block.shape[1]))) for block in released])


def check_quantum_release(rng):
    count = 70
    for _ in range(count):
        segments = [
            0.1 * (rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2)))
            for _ in range(4)
        ]
        full = np.vstack(segments)
        full /= max(1, 1.02 * np.linalg.norm(full, ord=2))
        segments = np.split(full, len(segments))
        targets = np.array([
            min(np.linalg.eigvalsh(full[:3 * step].conj().T @ full[:3 * step]))
            for step in range(1, 5)
        ])
        released = causal_release(segments, targets)
        assert np.linalg.norm(released, ord=2) <= 1 + 1e-12
        for row in range(4):
            np.testing.assert_allclose(released[2 * row:2 * row + 2, 3 * (row + 1):], 0)
        delta = np.diff(np.r_[0, targets])
        desired = np.vstack([sqrt(change) * np.eye(2) for change in delta])
        np.testing.assert_allclose(released @ full, desired, atol=2e-12)
    return count


def check_no_memory(rng):
    count = 48
    for _ in range(count):
        fast, slow = sorted(rng.uniform(0.3, 4, size=2), reverse=True)
        cross = log(fast / slow) / (fast - slow)
        numeric = (
            quad(lambda t: slow * np.exp(-slow * t), 0, cross)[0]
            + quad(lambda t: fast * np.exp(-fast * t), cross, np.inf)[0]
        )
        expected = 1 - np.exp(-slow * cross) + np.exp(-fast * cross)
        np.testing.assert_allclose(numeric, expected, atol=1e-13)
    return count


def main():
    rng = np.random.default_rng(915)
    count = sum([
        check_classical_bound(rng), check_single_rail(rng),
        check_quantum_release(rng), check_no_memory(rng),
    ])
    slow_time, fast_time = 347, 109
    cross = log(slow_time / fast_time) / (1 / fast_time - 1 / slow_time)
    direct = 1 - np.exp(-cross / slow_time) + np.exp(-cross / fast_time)
    print(f"{count} checks passed (late choice, single-rail rank, causal transfer, and filtering).")
    print(f"Illustrative published lifetimes: crossover at {cross:.3f} microseconds.")
    print(f"Ideal direct universal transfer ceiling: {direct:.6f}.")


if __name__ == "__main__":
    main()
