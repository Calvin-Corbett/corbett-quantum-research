"""Check causality and protected reversal with a retained local marker."""

from math import exp, sqrt

import numpy as np


def projector(vector):
    return np.outer(vector, vector.conj())


def trace_remote(operator, local_size, remote_size):
    return np.trace(operator.reshape(local_size, remote_size, local_size, remote_size), axis1=1, axis2=3)


def trace_distance(left, right):
    return np.linalg.norm(left - right, ord='nuc') / 2


def source_instruments(state, marker_size, remote_flag):
    flag = np.kron(np.eye(marker_size), remote_flag)
    no_flag = np.kron(np.eye(2), np.eye(flag.shape[0]) - flag)
    positive = np.kron(np.diag([1, 0]), flag)
    negative = np.kron(np.diag([0, 1]), flag)
    bypass = projector(no_flag @ state) + projector((positive + negative) @ state)
    objective = projector(no_flag @ state) + projector(positive @ state) + projector(negative @ state)
    return bypass, objective, (positive, negative)


def check_operator_condition():
    rng = np.random.default_rng(1965)
    cases = 64
    for _ in range(cases):
        e_pos = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
        e_neg = rng.normal(size=(3, 4)) + 1j * rng.normal(size=(3, 4))
        e_pos /= np.linalg.norm(e_pos)
        e_neg /= np.linalg.norm(e_neg)
        rotation, _ = np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))
        columns = rotation[:, :rng.integers(1, 4)]
        flag = columns @ columns.conj().T
        prior = rng.uniform(0.05, 0.95)
        state = np.concatenate((sqrt(prior) * e_pos.ravel(), sqrt(1 - prior) * e_neg.ravel()))
        standard, objective, _ = source_instruments(state, 3, flag)
        local_standard = trace_remote(standard, 6, 4)
        local_objective = trace_remote(objective, 6, 4)
        np.testing.assert_allclose(local_standard, trace_remote(projector(state), 6, 4), atol=1e-14)
        expected = sqrt(prior * (1 - prior)) * e_pos @ flag.T @ e_neg.conj().T
        np.testing.assert_allclose((local_standard - local_objective)[:3, 3:], expected, atol=1e-14)
        np.testing.assert_allclose(trace_distance(local_standard, local_objective), np.linalg.norm(expected, ord='nuc'))
    return cases


def inverse_preparation(ready, prepared):
    difference = ready - prepared
    return np.eye(len(ready)) - 2 * projector(difference / np.linalg.norm(difference))


def example():
    q = 0.25
    alpha = 0.2
    overlap = exp(-2 * alpha ** 2)
    u = np.array([1.0, 0.0])
    v = np.array([overlap, sqrt(1 - overlap ** 2)])
    ready = np.kron([1, 0], u)
    u_tag = np.kron([0, 1], u)
    v_tag = np.kron([0, 1], v)
    idle = sqrt(1 - q) * np.kron(ready, [1, 0, 0])
    first = sqrt(q / 2) * np.kron(u_tag, [0, 1, 0])
    second = sqrt(q / 2) * np.kron(v_tag, [0, 0, 1])
    e_pos = idle + first + second
    e_neg = idle + first - second
    state = np.concatenate((e_pos, e_neg)) / sqrt(2)
    flag = np.diag([0, 1, 1])
    standard, objective, path_actions = source_instruments(state, 4, flag)
    local_standard = trace_remote(standard, 8, 3)
    local_objective = trace_remote(objective, 8, 3)
    for local in (local_standard, local_objective):
        np.testing.assert_allclose(trace_remote(local, 2, 4), [[0.5, 0.375], [0.375, 0.5]], atol=1e-14)
    for prior in (0.12, 0.5, 0.78):
        biased_state = np.concatenate((sqrt(prior) * e_pos, sqrt(1 - prior) * e_neg))
        event_weights = [np.linalg.norm(action @ biased_state) ** 2 for action in path_actions]
        np.testing.assert_allclose(event_weights, [q * prior, q * (1 - prior)])

    eigenvalues, eigenvectors = np.linalg.eigh(projector(u) - projector(v))
    sign = (eigenvectors * np.sign(eigenvalues)) @ eigenvectors.T
    x_source = np.array([[0, 1], [1, 0]])
    witness = np.kron(x_source, np.kron(np.diag([0, 1]), sign))
    expected_gap = q * sqrt(1 - overlap ** 2)
    np.testing.assert_allclose(np.trace(local_standard @ witness), expected_gap, atol=1e-14)
    np.testing.assert_allclose(np.trace(local_objective @ witness), 0, atol=1e-14)
    np.testing.assert_allclose(trace_distance(local_standard, local_objective), expected_gap / 2)

    # A no-trigger history leaks into the locally retained ready sector.
    source_eigenvector = np.array([1, 1]) / sqrt(2)
    nuisance = np.kron(source_eigenvector, np.kron([0, 1], eigenvectors[:, 1]))
    idle_local = trace_remote(projector(np.concatenate((idle, idle)) / sqrt(2)), 8, 3)
    epsilon = 0.003
    with_leakage = local_objective + epsilon * (projector(nuisance) - idle_local / (1 - q))
    np.testing.assert_allclose(np.linalg.eigvalsh(with_leakage).min(), 0, atol=1e-14)
    np.testing.assert_allclose(np.trace(with_leakage @ witness), epsilon, atol=1e-14)

    # Late inverse with an explicit isolated reference and a joint ready-state witness.
    initial_mode = np.kron(ready, [1, 0, 0])
    undo = np.zeros((24, 24))
    undo[:12, :12] = inverse_preparation(initial_mode, e_pos)
    undo[12:, 12:] = inverse_preparation(initial_mode, e_neg)
    # The isometry appends a reference bit equal to the source bit.
    reference_encoding = np.zeros((48, 24))
    reference_encoding[:12, :12] = np.eye(12)
    reference_encoding[36:, 12:] = np.eye(12)
    cross = np.zeros((4, 4))
    cross[0, 3] = cross[3, 0] = 1
    early_to_late = reference_encoding @ undo
    late_witness = np.kron(cross, projector(initial_mode))
    coherent_echo = np.trace(late_witness @ early_to_late @ projector(state) @ early_to_late.T)
    projected_echo = np.trace(late_witness @ early_to_late @ objective @ early_to_late.T)
    np.testing.assert_allclose(coherent_echo, 1)
    np.testing.assert_allclose(projected_echo, (1 - q) ** 2)
    print(f"local witness gap={expected_gap:.10f}; trace distance={expected_gap / 2:.10f}")
    print(f"late coherent return={coherent_echo:.6f}; late projected return={projected_echo:.6f}")


if __name__ == '__main__':
    checked = check_operator_condition()
    example()
    print(f'Checked {checked} complex marker preparations and the retained force-marker construction.')
