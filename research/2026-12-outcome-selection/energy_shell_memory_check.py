"""Verify capacity formulas for stationary, energy-conserving detector memories."""
import itertools
import math

import numpy as np


def top_weight(eigenvalues, filled):
    whole = int(filled)
    fraction = filled-whole
    extra = fraction*eigenvalues[whole] if whole < len(eigenvalues) else 0.
    return float(sum(eigenvalues[:whole]) + extra)


def exact_capacity(d, rank, labels, eigenvalues):
    dimensions = min(labels*rank, labels*(d-rank)//(labels-1))
    return top_weight(eigenvalues, dimensions/labels), dimensions


def always_guess_memory(d, labels, eigenvalues):
    whole, residual = divmod(d, labels)
    effects, states = [], []
    for label in range(labels):
        effect = np.zeros((d, d), complex)
        exclusive = np.arange(label*whole, (label+1)*whole)
        effect[exclusive, exclusive] = 1
        if residual:
            frame = np.exp(2j*np.pi*label*np.arange(residual)/labels)/math.sqrt(residual)
            effect[-residual:, -residual:] = residual/labels*np.outer(frame, frame.conj())
        _, basis = np.linalg.eigh(effect)
        basis = basis[:, ::-1]
        states.append((basis*eigenvalues) @ basis.conj().T)
        effects.append(effect)
    return states, effects


def exact_memory(d, rank, labels, eigenvalues):
    _, count = exact_capacity(d, rank, labels, eigenvalues)
    quotient, remainder = divmod(count, labels)
    sizes = [quotient+int(label < remainder) for label in range(labels)]
    states, effects = [], []
    offset = 0
    for size in sizes:
        diagonal = np.zeros(d)
        diagonal[offset:offset+size] = eigenvalues[:size]
        diagonal[count:count+rank-size] = eigenvalues[size:rank]
        effect = np.zeros(d)
        effect[offset:offset+size] = 1
        states.append(np.diag(diagonal))
        effects.append(np.diag(effect))
        offset += size
    return states, effects


def probabilities(states, effects):
    return np.array([[np.trace(effect@state).real for state in states] for effect in effects])


def check_constructions():
    rng = np.random.default_rng(4544)
    max_error = 0.
    for _ in range(320):
        d = int(rng.integers(1, 21))
        rank = int(rng.integers(1, d+1))
        labels = int(rng.integers(2, 12))
        spectrum = np.r_[np.sort(rng.dirichlet(np.ones(rank)))[::-1], np.zeros(d-rank)]
        states, effects = always_guess_memory(d, labels, spectrum)
        np.testing.assert_allclose(sum(effects), np.eye(d), atol=3e-14)
        for state in states:
            np.testing.assert_allclose(np.linalg.eigvalsh(state)[::-1], spectrum, atol=3e-14)
        observed = np.trace(probabilities(states, effects))/labels
        max_error = max(max_error, abs(top_weight(spectrum, d/labels)-observed))

        states, effects = exact_memory(d, rank, labels, spectrum)
        np.testing.assert_array_less(-1e-13, np.linalg.eigvalsh(np.eye(d)-sum(effects)))
        for state in states:
            np.testing.assert_allclose(np.linalg.eigvalsh(state)[::-1], spectrum, atol=3e-14)
        readout = probabilities(states, effects)
        np.testing.assert_allclose(readout, np.diag(np.diag(readout)), atol=3e-14)
        maximum, _ = exact_capacity(d, rank, labels, spectrum)
        max_error = max(max_error,abs(maximum-np.trace(readout)/labels))
    print(f'320 seeded stationary apparatuses, largest construction error {max_error:.3g}')


def check_rank_bound():
    cases = 0
    for d in range(1, 11):
        for rank in range(1, d+1):
            spectrum = np.r_[np.geomspace(1, .01, rank), np.zeros(d-rank)]
            spectrum /= sum(spectrum)
            for labels in range(2, 6):
                # Order the ranks because the message priors are equal.
                possible = (allocation for allocation in
                            itertools.combinations_with_replacement(range(rank+1), labels)
                            if sum(allocation)-allocation[0] <= d-rank)
                maximum = max(sum(top_weight(spectrum,k) for k in allocation)/labels
                              for allocation in possible)
                np.testing.assert_allclose(
                    maximum, exact_capacity(d, rank, labels, spectrum)[0], atol=3e-15)
                cases += 1
    print(f'{cases} exhaustively enumerated rank-allocation problems')


def report_examples():
    for d, labels, spectrum in (
        (2, 2, [1., 0.]),
        (2, 2, [.99, .01]),
        (2, 2, [.5, .5]),
        (5, 3, [.6, .4, 0., 0., 0.]),
        (5, 3, [.4, .3, .2, .1, 0.]),
        (8, 4, [.7, .3, 0., 0., 0., 0., 0., 0.]),
    ):
        rank = sum(p > 0 for p in spectrum)
        exact, _ = exact_capacity(d, rank, labels, spectrum)
        print(f'{d=}, {labels=}, rank={rank}: exact label {exact:.6f}, '
              f'always answer {top_weight(spectrum,d/labels):.6f}')
    binary_deficit = math.log(2)+.99*math.log(.99)+.01*math.log(.01)
    print(f'Entropy deficit of the 99% binary memory in nats: {binary_deficit:.6f}')


if __name__ == '__main__':
    check_constructions()
    check_rank_bound()
    report_examples()
