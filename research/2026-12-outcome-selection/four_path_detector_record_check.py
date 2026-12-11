"""Check the four-path detector witness and its controlled quantum eraser."""

from itertools import combinations
import math

import numpy as np


def record_states():
    angle = 2 * np.pi * np.arange(3) / 3
    lower_latitude = np.column_stack((np.ones(3) / math.sqrt(3),
                                      math.sqrt(2 / 3) * np.exp(1j * angle)))
    return np.vstack(([1, 0], lower_latitude))


def least_residual(projector, candidate_paths):
    return 1 - np.linalg.eigvalsh(projector[np.ix_(candidate_paths, candidate_paths)])[-1]


def check_reversal(states, channel):
    controlled = np.zeros((8, 8), dtype=complex)
    for index, (ground, excited) in enumerate(states):
        subspace = slice(2 * index, 2 * index + 2)
        controlled[subspace, subspace] = [[ground, -excited.conjugate()],
                                         [excited, ground.conjugate()]]
    np.testing.assert_allclose(controlled.conj().T @ controlled, np.eye(8), atol=1e-12)
    initial = np.kron(np.full(4, 0.5), [1, 0])
    after = controlled @ initial
    np.testing.assert_allclose(after.reshape(4, 2) @ after.reshape(4, 2).conj().T, channel / 4)
    reversal = controlled.conj().T
    np.testing.assert_allclose(reversal @ after, initial, atol=1e-12)

    # A prior complete path projection deletes the off-diagonal path blocks.
    projected = np.zeros((8, 8), dtype=complex)
    for index in range(4):
        subspace = slice(2 * index, 2 * index + 2)
        projected[subspace, subspace] = np.outer(after[subspace], after[subspace].conj())
    after_inverse = reversal @ projected @ controlled
    assert np.isclose(np.vdot(initial, after_inverse @ initial).real, 1 / 4)

    # Directly verify population-preserving tomography of each pair on |+_4>.
    for first, second in combinations(range(4), 2):
        basis = np.eye(4)
        eigenstate = (basis[first] + 1j * basis[second]) / math.sqrt(2)
        probability = np.vdot(eigenstate, (channel / 4) @ eigenstate).real
        assert np.isclose(probability, (1 - channel[first, second].imag) / 4)


def check_classical_phases(states, channel, projector):
    distance = 1 - math.sqrt(3) / 2
    score_limit = 1 - distance / 2
    phase_vectors = channel / abs(channel)
    np.testing.assert_allclose(phase_vectors @ phase_vectors.conj().T / 4,
                               (1 - distance) * channel + distance * np.eye(4))
    unit_vectors = states.conj().T
    np.testing.assert_allclose(unit_vectors @ unit_vectors.conj().T, 2 * np.eye(2), atol=1e-12)

    # The tetrahedral POVM, followed by a phase correction for each outcome.
    effects = np.stack([np.outer(state, state.conj()) / 2 for state in states])
    np.testing.assert_allclose(effects.sum(axis=0), np.eye(2), atol=1e-12)
    conditioned_amplitudes = abs(channel) / math.sqrt(2)
    corrected = conditioned_amplitudes @ conditioned_amplitudes.T
    entanglement_fidelity = corrected.sum() / 16
    assert np.isclose(entanglement_fidelity, score_limit)

    rng = np.random.default_rng(7054827)
    samples = np.exp(2j * np.pi * rng.random((4, 20000)))
    scores = (samples.conj() * (projector @ samples)).sum(axis=0).real / 4
    assert scores.max() <= score_limit
    print(f"Random phase score and measured-record recovery limit={score_limit:.9f}; "
          f"exact diamond norm distance={distance:.9f}")


def check_path_selection(channel, projector):
    identity = np.eye(4)
    excluded = identity - projector
    pairs = list(combinations(range(4), 2))
    unit_pairs = np.zeros((4, len(pairs)), dtype=complex)
    for index, (first, second) in enumerate(pairs):
        unit_pairs[first, index] = channel[first, second] / abs(channel[first, second]) / math.sqrt(2)
        unit_pairs[second, index] = 1 / math.sqrt(2)
    pair_channel = 2 / 3 * unit_pairs @ unit_pairs.conj().T
    pair_visibility = 1 / math.sqrt(3)
    np.testing.assert_allclose(pair_channel, pair_visibility * channel + (1 - pair_visibility) * identity)
    for paths_count, threshold in [(1, 0), (2, pair_visibility)]:
        residual = (1 - threshold) / 2
        assert all(np.isclose(least_residual(projector, paths), residual)
                   for paths in combinations(range(4), paths_count))
        saturating_channel = identity if paths_count == 1 else pair_channel
        assert np.isclose(np.trace(excluded @ saturating_channel).real / 4, residual)
        for visibility in (0, 0.4, 0.7, 0.96, 1):
            observed = visibility * channel + (1 - visibility) * identity
            score = np.trace(projector @ observed).real / 4
            upper = min(1, (1 - score) / residual)
            if upper < 1:
                np.testing.assert_allclose(observed, upper * saturating_channel + (1 - upper) * channel)
            else:
                # At or below threshold the whole channel can be decomposed into these events.
                fraction = visibility / threshold if threshold else 0
                np.testing.assert_allclose(observed, fraction * saturating_channel + (1 - fraction) * identity)
        print(f"At 96% retained tetrahedral term, trials reduced to at most {paths_count} "
              f"path(s) are bounded by {0.04 / (1-threshold):.6f}")

        # Rotate toward the projector range with a controlled leakage outside the selected set.
        selected = np.arange(paths_count)
        values, vectors = np.linalg.eigh(projector[np.ix_(selected, selected)])
        in_set = np.zeros(4, dtype=complex)
        in_set[selected] = vectors[:, -1]
        in_range = projector @ in_set / math.sqrt(values[-1])
        out_of_set = in_range.copy()
        out_of_set[selected] = 0
        out_of_set /= np.linalg.norm(out_of_set)
        for leakage in (0, 0.01, residual):
            nearly_selected = math.sqrt(1 - leakage) * in_set + math.sqrt(leakage) * out_of_set
            angle_bound = (math.sqrt(residual * (1 - leakage)) - math.sqrt((1 - residual) * leakage))**2
            assert np.isclose(np.linalg.norm(excluded @ nearly_selected)**2, angle_bound)


def check_readout(projector):
    identity = np.eye(2)
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    signed_terms = [np.kron(identity, x + y), np.kron(x - y, identity),
                    np.kron(x + y, x - y + z), np.kron(z, x - y)]
    reconstructed = np.eye(4) / 2 + sum(signed_terms) / (4 * math.sqrt(3))
    np.testing.assert_allclose(reconstructed, projector, atol=1e-12)


def main():
    states = record_states()
    channel = states @ states.conj().T
    projector = channel / 2
    np.testing.assert_allclose(projector @ projector, projector, atol=1e-12)
    np.testing.assert_allclose(np.diag(channel), np.ones(4))
    np.testing.assert_allclose(abs(channel - np.eye(4)), (np.ones((4, 4)) - np.eye(4)) / math.sqrt(3), atol=1e-12)
    check_reversal(states, channel)
    print("Joint return probability is 1 for a coherent record and 1/4 after sharp path projection")
    check_classical_phases(states, channel, projector)
    check_path_selection(channel, projector)
    check_readout(projector)


if __name__ == "__main__":
    main()
