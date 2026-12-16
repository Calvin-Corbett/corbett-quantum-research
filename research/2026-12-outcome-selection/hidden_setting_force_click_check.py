"""Check the classical frontier and the matched coherent-program click circuit."""

from itertools import product
from math import sqrt

import numpy as np
from scipy.optimize import linprog


IDENTITY = np.eye(2)
BIT_FLIP = IDENTITY[::-1]
HADAMARD = np.array([[1, 1], [1, -1]]) / sqrt(2)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)


def classical_ceiling(yield_rate, same, split):
    if yield_rate <= same:
        return yield_rate
    return same * (split - yield_rate) / (split - same)


def check_classical_frontier():
    rng = np.random.default_rng(1124)
    cases = 48
    for _ in range(cases):
        overlaps = rng.uniform(0.02, 0.98, 2)
        same = max(1 - overlaps)
        split = np.mean(1 - overlaps ** 2)
        options = [(0, 0), (split, 0)]
        for overlap in overlaps:
            options.append((1 - overlap, 1 - overlap))
            for a in np.linspace(0, 1 - overlap ** 2, 21):
                for ratio in (0, 0.5, 1):
                    b = ratio * max(0.0, 1 - overlap ** 2 / (1 - a))
                    options.append(((a + b) / 2, sqrt(a * b)))
        rates, contrasts = np.array(options).T
        requested = rng.uniform(0, max(same, split))
        result = linprog(-contrasts, A_eq=[np.ones_like(rates), rates], b_eq=[1, requested])
        assert result.success
        np.testing.assert_allclose(-result.fun, classical_ceiling(requested, same, split), atol=1e-9)
    return cases


def conditional_gate(overlap, target):
    """Build the one-sided filter as a unitary from its two specified outputs."""
    source = np.array([[1, overlap], [0, sqrt(1 - overlap ** 2)]])
    recorded = np.stack([[1.0, 0], [1.0, 0]], axis=1)
    recorded[:, target] = [overlap, sqrt(1 - overlap ** 2)]
    gate = np.linalg.solve(source.T, recorded.T).T
    np.testing.assert_allclose(gate.T @ gate, IDENTITY, atol=1e-12)
    return source, gate


def launch(s_a, s_b, coherence, prior, source_factor=1):
    """Density matrix on reference, program A, flag A, program B, flag B."""
    vectors = {}
    for program in (0, 1):
        words_a, gate_a = conditional_gate(s_a, program)
        words_b, gate_b = conditional_gate(s_b, 1 - program)
        for path in (0, 1):
            local_a = np.kron(IDENTITY[program], gate_a @ words_a[:, path])
            local_b = np.kron(IDENTITY[program], gate_b @ words_b[:, path])
            probability = [prior, 1 - prior][path] / 2
            vectors[program, path] = sqrt(probability) * np.kron(IDENTITY[path], np.kron(local_a, local_b))
    result = np.zeros((32, 32))
    for (setting, path), left in vectors.items():
        for (other_setting, other_path), right in vectors.items():
            program_factor = 1 if setting == other_setting else coherence
            path_factor = 1 if path == other_path else source_factor
            result += program_factor * path_factor * np.outer(left, right)
    return result


def flag_state(state, first, second):
    kept = np.arange(32).reshape((2,) * 5)[:, :, first, :, second].ravel()
    return state[np.ix_(kept, kept)]


def recover(accepted, receiver):
    if receiver == 1:
        accepted = accepted.reshape((2,) * 6).transpose(0, 2, 1, 3, 5, 4).reshape(8, 8)
    decoded = np.zeros((4, 4))
    for bit in (0, 1):
        erase = np.kron(np.eye(4), HADAMARD[bit])
        correction = np.diag([1, (-1) ** bit])
        if receiver == 1:
            correction = correction @ BIT_FLIP
        operation = np.kron(IDENTITY, correction) @ erase
        decoded += operation @ accepted @ operation.T
    return decoded


def check_circuit():
    rng = np.random.default_rng(744)
    cases = [(0.6, 0.8, 1.0, 1.0), (0.6, 0.8, 0.0, 1.0)]
    cases.extend(tuple(row) for row in rng.uniform(0.03, 0.97, size=(32, 4)))
    for s_a, s_b, phase, source_factor in cases:
        p_a, p_b = (1 - s_a ** 2) / 2, (1 - s_b ** 2) / 2
        raw = [1 - p_a - p_b, p_b, p_a, 0]
        for prior in (0.0, 0.5, 1.0):
            state = launch(s_a, s_b, phase, prior, source_factor)
            observed = [np.trace(flag_state(state, a, b)) for a, b in product((0, 1), repeat=2)]
            np.testing.assert_allclose(observed, raw, atol=1e-13)
            for site, flag, probability in ((0, (1, 0), p_a), (1, (0, 1), p_b)):
                decoded = recover(flag_state(state, *flag), site)
                expected = np.diag([prior, 0, 0, 1 - prior])
                expected[0, 3] = expected[3, 0] = sqrt(prior * (1 - prior)) * phase * source_factor
                np.testing.assert_allclose(decoded / probability, expected, atol=1e-13)
                if prior == 0.5:
                    fidelity = BELL @ decoded @ BELL / probability
                    np.testing.assert_allclose(fidelity, (1 + phase * source_factor) / 2, atol=1e-13)
    return len(cases)


if __name__ == '__main__':
    frontiers = check_classical_frontier()
    circuits = check_circuit()
    yield_rate = 0.46
    fidelity = (1 + classical_ceiling(yield_rate, 0.4, 0.5) / yield_rate) / 2
    print(f'classical accepted fidelity ceiling={fidelity:.9f} at yield={yield_rate:.2f}')
    print('matched exclusive flag rates=0.32, 0.18; full recovery fidelity=1 with coherent program, 0.5 with classical program')
    print(f'Checked {frontiers} classical frontier optima and {circuits} full program circuits.')
