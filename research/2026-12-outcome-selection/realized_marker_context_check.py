"""Verify compatible early records and the required hidden preparation dependence."""

from itertools import product

import numpy as np
from scipy.optimize import linprog


def projector(state):
    return np.outer(state, state.conj())


def phase_readout(first, second, phase=1):
    paths = np.eye(3)
    remaining = 3 - first - second
    pair = [projector((paths[first] + sign * phase * paths[second]) / np.sqrt(2))
            for sign in (1, -1)]
    return [*pair, projector(paths[remaining])]


def choi_for_operations(operations):
    return sum(projector(operation.ravel()) for operation in operations)


def verify_contexts():
    paths = np.eye(3)
    pointer = np.eye(3)
    marker = np.column_stack([np.kron(paths[j], pointer[j]) for j in range(3)])
    mark_unitary = sum(np.kron(projector(paths[j]), np.roll(pointer, j, axis=0)) for j in range(3))
    inverse = mark_unitary.conj().T
    coarse = [np.diag([1, 1, 0]), np.diag([0, 0, 1])]
    read = [marker.conj().T @ np.kron(np.eye(3), projector(pointer[j])) @ marker for j in range(3)]
    for j in range(3):
        np.testing.assert_array_equal(read[j], projector(paths[j]))

    coherent_contexts = []
    for first, second, phase, keep_coarse in [(0, 1, 1, True), (0, 1, 1j, True), (1, 2, 1, False)]:
        effects = []
        for analyzer in phase_readout(first, second, phase):
            pullback = marker.conj().T @ inverse.conj().T @ np.kron(analyzer, np.eye(3)) @ inverse @ marker
            if keep_coarse:
                effects.extend([block @ pullback @ block for block in coarse])
                for block in coarse:
                    operation = analyzer @ block
                    np.testing.assert_allclose(choi_for_operations([operation]),
                                               choi_for_operations([operation @ b for b in coarse]), atol=1e-12)
            else:
                effects.append(pullback)
        np.testing.assert_allclose(sum(effects), np.eye(3), atol=1e-12)
        coherent_contexts.append(effects)

    partitions = [(0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (0, 1, 2)]

    def compatible(effects):
        return [labels for labels in partitions
                if all(np.max(abs(matrix[np.not_equal.outer(labels, labels)]), initial=0) < 1e-12
                       for matrix in effects)]

    partial_contexts = read + coherent_contexts[0] + coherent_contexts[1]
    assert compatible(partial_contexts) == [(0, 0, 0), (0, 0, 1)]
    assert compatible(partial_contexts + coherent_contexts[2]) == [(0, 0, 0)]
    np.testing.assert_allclose(coherent_contexts[0][0] + coherent_contexts[0][2], coarse[0])
    test_state = (paths[0] + paths[1]) / np.sqrt(2)
    bright = coherent_contexts[0][0]
    assert np.isclose(np.vdot(test_state, bright @ test_state).real, 1)
    assert np.isclose(np.trace(bright @ np.diag(abs(test_state)**2)), 0.5)

    # Refining a coarse recorded value by an independent label leaves its CP operation unchanged.
    for block in coarse:
        choi = np.outer(block.ravel(), block.ravel())
        refined = [np.sqrt(probability) * block.ravel() for probability in (0.2, 0.8)]
        np.testing.assert_allclose(sum(projector(vector) for vector in refined), choi)
    cross = phase_readout(1, 2)[0]
    assert not np.allclose(choi_for_operations([cross]),
                           choi_for_operations([cross @ b for b in coarse]))
    print("Exact compatible partitions: 2 coarse options with the retained copy, 1 with both erase routes")


def parity_linear_program():
    signs = np.array(list(product((1, -1), repeat=2)))
    parity = signs[:, 0] * signs[:, 1] / 2
    payoff = np.sum(signs[:, None, :] == signs[None, :, :], axis=2) / 8
    normalized = np.kron(np.eye(4), np.ones((1, 4)))
    parity_rows = np.kron(parity.reshape(1, 4), np.eye(4))
    classical = linprog(-payoff.ravel(), A_eq=np.vstack((normalized, parity_rows)),
                        b_eq=[1]*4 + [0]*4, bounds=(0, None))
    assert classical.success and np.isclose(-classical.fun, 0.75)

    correct = (1 + 1 / np.sqrt(2)) / 2
    marginals = []
    for row, preparation in enumerate(signs):
        for bit in range(2):
            constraint = np.zeros((4, 4))
            constraint[row] = signs[:, bit] == preparation[bit]
            marginals.append(constraint.ravel())
    equalities = np.column_stack((np.vstack((normalized, marginals)), np.zeros((12, 4))))
    abs_constraints = np.column_stack((np.vstack((parity_rows, -parity_rows)), -np.tile(np.eye(4), (2, 1))))
    leak = linprog([0]*16 + [0.5]*4, A_eq=equalities, b_eq=[1]*4 + [correct]*8,
                   A_ub=abs_constraints, b_ub=np.zeros(8), bounds=(0, None))
    assert leak.success and np.isclose(leak.fun, np.sqrt(2) - 1)
    print(f"Paired readout score: quantum contexts {correct:.8f}, preparation-equivalent joint bound {-classical.fun:.8f}")
    print(f"Minimum total variation between hidden labels for equivalent parity mixtures: {leak.fun:.8f}")


def symmetric_record_frontier():
    for visibility in (0, 0.3, 0.8, 0.96, 1):
        correct = ((np.sqrt(1 + 2 * visibility) + 2 * np.sqrt(1 - visibility)) / 3)**2
        errors = (1 - correct) / 2
        conditional = np.full((3, 3), errors) + (correct - errors) * np.eye(3)
        root = np.sqrt(conditional)
        np.testing.assert_allclose(root.T @ root, (1 - visibility) * np.eye(3) + visibility, atol=1e-12)
        if visibility == 0.96:
            print(f"With all three pair visibilities 0.96, optimal common earlier fine-path guess rate is {correct:.6f}")


if __name__ == '__main__':
    verify_contexts()
    parity_linear_program()
    symmetric_record_frontier()
