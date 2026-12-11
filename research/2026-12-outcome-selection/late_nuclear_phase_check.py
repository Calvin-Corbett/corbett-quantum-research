"""Check the late phase intervention and its independent leakage bound."""

from itertools import product
from math import cos, pi, sqrt

import numpy as np


def trace_distance(first, second):
    return np.abs(np.linalg.eigvalsh(first - second)).sum() / 2


def spin_phase(mask):
    return np.array([
        (-1) ** sum(bit * phase for bit, phase in zip(state, mask))
        for state in product((0, 1), repeat=len(mask))
    ])


def masked_outputs(state, spins, side_states=None):
    spin_dim = 2**spins
    memory_dim = len(state) // spin_dim
    side_dim = 1 if side_states is None else len(side_states[0][0])**spins
    averages = np.zeros((2, len(state) * side_dim, len(state) * side_dim), dtype=complex)
    for mask in product((0, 1), repeat=spins):
        phases = np.repeat(spin_phase(mask), memory_dim)
        encoded = phases[:, None] * state * phases[None, :]
        if side_states is not None:
            for site, bit in enumerate(mask):
                encoded = np.kron(encoded, side_states[site][bit])
        averages[sum(mask) % 2] += encoded / 2**(spins - 1)
    return averages


def dephase_sites(state, spins, selected):
    memory_dim = len(state) // 2**spins
    words = list(product((0, 1), repeat=spins))
    keep = np.array([
        [all(a[site] == b[site] for site in selected) for b in words]
        for a in words
    ])
    return state * np.repeat(np.repeat(keep, memory_dim, axis=0), memory_dim, axis=1)


def verify_coherence_and_memory():
    rng = np.random.default_rng(76)
    for _ in range(12):
        spins, memory = 3, 3
        dimension = 2**spins * memory
        raw = rng.normal(size=(dimension, 7)) + 1j * rng.normal(size=(dimension, 7))
        state = raw @ raw.conj().T
        state /= np.trace(state)
        even, odd = masked_outputs(state, spins)
        complementary_norm = 0.0
        for word in range(2**(spins - 1)):
            opposite = 2**spins - 1 - word
            block = state[
                word * memory:(word + 1) * memory,
                opposite * memory:(opposite + 1) * memory,
            ]
            complementary_norm += np.linalg.svd(block, compute_uv=False).sum()
        np.testing.assert_allclose(trace_distance(even, odd), 2 * complementary_norm)
        for selected in (0, 1, 2):
            after_choice = dephase_sites(state, spins, (selected,))
            even, odd = masked_outputs(after_choice, spins)
            np.testing.assert_array_equal(even, odd)


def verify_leakage_bound():
    spins = 3
    advantages = (0.33, 0.56, 0.18)
    side_states = [
        (np.diag([(1 + d) / 2, (1 - d) / 2]), np.diag([(1 - d) / 2, (1 + d) / 2]))
        for d in advantages
    ]
    for count in (1, 2, 3):
        selected = set(range(count))
        # Unselected coherent spins reveal their own masks perfectly. A
        # selected eigenstate leaves the side channel as its sole signal.
        prepared = np.array([1])
        for site in range(spins):
            spin = np.array([1, 0]) if site in selected else np.array([1, 1]) / sqrt(2)
            prepared = np.kron(prepared, spin)
        even, odd = masked_outputs(np.outer(prepared, prepared), spins, side_states)
        bound = np.prod([advantages[site] for site in selected])
        np.testing.assert_allclose(trace_distance(even, odd), bound)

    # Locally invisible leakage can reveal the entire phase bit in a joint read.
    even_record = np.diag([0.5, 0, 0, 0.5])
    odd_record = np.diag([0, 0.5, 0.5, 0])
    for subsystem in ((0, 2), (1, 3)):
        even_marginal = np.trace(even_record.reshape(2, 2, 2, 2), axis1=subsystem[0], axis2=subsystem[1])
        odd_marginal = np.trace(odd_record.reshape(2, 2, 2, 2), axis1=subsystem[0], axis2=subsystem[1])
        np.testing.assert_array_equal(even_marginal, odd_marginal)
    np.testing.assert_allclose(trace_distance(even_record, odd_record), 1)


def verify_diamond_readouts():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    identity = np.eye(2)
    p2 = np.kron(np.kron(y, x), y)
    p3 = np.kron(np.kron(y, y), x)
    p4 = np.kron(np.kron(x, x), x)
    pair = np.kron(np.kron(identity, z), z)
    np.testing.assert_array_equal(pair @ p3, p2)

    for recorded in (1, -1):
        state = (np.eye(8) + recorded * p2) / 8
        for selected_fraction in (0, 0.31, 1):
            effective = (1 - selected_fraction) * state + selected_fraction * np.diag(np.diag(state))
            even, odd = masked_outputs(effective, 3)
            direct_score = recorded * np.trace(p2 @ (even - odd)).real / 2
            joint_score = recorded * np.trace(pair @ p3 @ (even - odd)).real / 2
            np.testing.assert_allclose([direct_score, joint_score], 1 - selected_fraction, atol=1e-14)
            # The pair of all-site reports flips sign twice under an odd mask.
            np.testing.assert_allclose(np.trace((p3 @ p4) @ (even - odd)), 0, atol=1e-14)

    angle_error = 5 * pi / 180
    phase_average = np.mean([1, 1, np.exp(1j * angle_error), np.exp(-1j * angle_error)])
    np.testing.assert_allclose(phase_average**3, cos(angle_error / 2)**6)
    print(f"Three-site score factor for 5-degree randomized-sign pulse errors: {phase_average.real**3:.4f}")
    print(f"Illustrative early-selection bound at score 0.6833 and leakage 0.05: {(1 - 0.6833) / 0.95:.4f}")


if __name__ == "__main__":
    verify_coherence_and_memory()
    verify_leakage_bound()
    verify_diamond_readouts()
    print("Verified the exact null with memory, the tight leakage bound, and both diamond decoders.")
