"""Check protected recovery after a source reset at fixed path disturbance."""

from math import asin, sin, sqrt

import numpy as np


BELL = np.array([1, 0, 0, 1]) / sqrt(2)


def projector(vector):
    return np.outer(vector, vector.conj())


def contrast_bound(accepted_coherent, disturbance):
    spent = min(accepted_coherent / 2, disturbance)
    return 2 * sqrt(spent * (accepted_coherent - spent))


def decoded_state(amplitudes):
    """Amplitudes carry old source, output, two environment legs and input label."""
    reduced = np.einsum('abefj,acefk->jbkc', amplitudes, amplitudes.conj())
    return reduced.reshape(4, 4) / 2


def check_random_channels():
    generator = np.random.default_rng(813)
    cases = 128
    for _ in range(cases):
        input_matrix = generator.normal(size=(12, 2)) + 1j * generator.normal(size=(12, 2))
        write, _ = np.linalg.qr(input_matrix)
        input_matrix = generator.normal(size=(8, 3)) + 1j * generator.normal(size=(8, 3))
        recovery, _ = np.linalg.qr(input_matrix)
        accepted = recovery * np.sqrt(generator.uniform(0, 1, 3))
        amplitudes = np.einsum('bfm,amej->abefj', accepted.reshape(2, 4, 3), write.reshape(2, 3, 2, 2))
        populations = np.sum(np.abs(amplitudes) ** 2, axis=(1, 2, 3))
        state = decoded_state(amplitudes)
        q = populations.sum() / 2
        w = (BELL @ state @ BELL).real
        np.testing.assert_allclose(np.trace(state), q, atol=1e-13)
        cross_limit = np.sqrt(populations[:, 0] * populations[:, 1]).sum()
        assert 2 * w - q <= cross_limit + 1e-13
    return cases


def coherent_write(weight, flip):
    first_source = np.array([sqrt(1 - flip), sqrt(flip)])
    last_source = first_source[::-1]
    # The two carrier reports are orthogonal, while the old source can retain phase information.
    old_carrier = np.kron([1, 0], np.kron(first_source, [1, 0]))
    old_carrier += np.kron([0, 1], np.kron(last_source, [0, 1]))
    state = projector(old_carrier) * weight / 2
    return np.trace(state.reshape(2, 2, 2, 2, 2, 2), axis1=1, axis2=4).reshape(4, 4)


def check_attaining_writes():
    early_projection = np.diag([0.5, 0, 0, 0.5])
    for epsilon in (0, 0.01, 0.1, 0.5):
        for q in (0.008, 0.02, 0.20, 0.80, 1.0):
            for r in (0.0, q / 3, q):
                h = q - r
                delta = min(0.5, epsilon / h) if h else 0
                return_state = coherent_write(h, delta) + r * early_projection
                w = BELL @ return_state @ BELL
                np.testing.assert_allclose(np.trace(return_state), q, atol=1e-13)
                np.testing.assert_allclose(np.diag(return_state), [q / 2, 0, 0, q / 2], atol=1e-13)
                np.testing.assert_allclose(2 * w - q, contrast_bound(h, epsilon), atol=1e-13)
                assert h * delta <= epsilon + 1e-13

    epsilon, accepted, target_fidelity = 0.01, 0.20, 0.70
    contrast = accepted * (2 * target_fidelity - 1)
    coherent = epsilon + contrast ** 2 / (4 * epsilon)
    early = accepted - coherent
    saturation = coherent_write(coherent, epsilon / coherent) + early * early_projection
    np.testing.assert_allclose(BELL @ saturation @ BELL / accepted, target_fidelity, atol=1e-13)
    np.testing.assert_allclose(early / accepted, 0.15, atol=1e-13)
    max_without_event = 0.5 + contrast_bound(accepted, epsilon) / (2 * accepted)
    print(f'accepted Bell ceiling without early choice={max_without_event:.9f}')
    print(f'early-choice ceiling in accepted benchmark={early / accepted:.6f}')


def check_kept_source_control():
    # Reference, source and a blank force record. Source-controlled copy is self-inverse.
    initial = np.kron(BELL, [1, 0])
    copy = np.eye(8)[:, [0, 1, 3, 2, 4, 5, 7, 6]]
    recorded = copy @ initial
    coherent = projector(recorded)
    early = np.diag(np.diag(coherent))
    kept_witness = np.kron(projector(BELL), np.eye(2))
    np.testing.assert_allclose(np.trace(kept_witness @ copy @ coherent @ copy.T), 1, atol=1e-13)
    np.testing.assert_allclose(np.trace(kept_witness @ copy @ early @ copy.T), 0.5, atol=1e-13)
    trace_old = lambda state: np.trace(state.reshape(2, 2, 2, 2, 2, 2), axis1=1, axis2=4)
    np.testing.assert_allclose(trace_old(coherent), trace_old(early), atol=1e-13)


def check_mixing_requirement():
    action = asin(sqrt(0.2))
    disturbance = sin(action) ** 2
    np.testing.assert_allclose((1 + contrast_bound(1, disturbance)) / 2, 0.9, atol=1e-13)
    assert (1 + contrast_bound(1, sin(0.99 * action) ** 2)) / 2 < 0.9


if __name__ == '__main__':
    checked = check_random_channels()
    check_attaining_writes()
    check_kept_source_control()
    check_mixing_requirement()
    print(f'Checked {checked} random accepted channels, 60 attaining cases, and both replacement arms.')
