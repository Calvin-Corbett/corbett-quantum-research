"""Check exact silent recovery and the no-report coherence test."""

from itertools import product

import numpy as np
from scipy.stats import binom


D = 4
ROOT3 = np.sqrt(3)
FAILURE_WEIGHTS = np.array([1, ROOT3, 3, ROOT3])


def marker_gram():
    phase = np.exp(2j * np.pi / 3)
    markers = np.array(
        [[1, 0]] + [[1 / ROOT3, np.sqrt(2 / 3) * phase**n] for n in range(3)]
    )
    return markers.conj() @ markers.T


def failure(n):
    return FAILURE_WEIGHTS[n % 4] * 3.0 ** (-n / 2)


def normalized_residual(gram, n):
    return (gram**n - (1 - failure(n)) * np.eye(D)) / failure(n)


def check_block_and_residuals(gram):
    cases = 0
    indices = np.arange(D)
    fourier = np.exp(2j * np.pi / D * np.outer(indices[1:], indices))
    rephase = np.diag([1, -1, -1, -1])
    simplex = fourier.conj().T @ fourier / 3
    for n in range(25):
        current = normalized_residual(gram, n)
        assert np.linalg.eigvalsh(current).min() >= -1e-10
        np.testing.assert_allclose(np.diag(current), np.ones(D), atol=1e-11)
        if n % 4 == 0:
            np.testing.assert_allclose(current, np.ones((D, D)), atol=1e-11)
            np.testing.assert_allclose(np.real(current.sum()) / D**2, 1)
        elif n % 4 == 2:
            np.testing.assert_allclose(rephase @ current @ rephase, simplex, atol=1e-11)
            for mode in fourier:
                conditional = np.diag(mode) / np.sqrt(3)
                corrected_channel = np.diag(mode.conj()) @ conditional
                np.testing.assert_allclose(corrected_channel, np.eye(D) / np.sqrt(3))
        else:
            target = gram if n % 4 == 1 else gram.conj()
            np.testing.assert_allclose(current, target, atol=1e-11)
        blocks, remainder = divmod(n, 4)
        np.testing.assert_allclose(failure(n), (1 / 9) ** blocks * failure(remainder))
        cases += 1
    return cases


def check_perturbations(gram, random):
    baseline = gram**4
    q0 = 1 / 9
    plus = np.full(D, 1 / 2)
    cases = 0
    for eta in (0.00025, 0.003, 0.015, 0.05, 0.09):
        for _ in range(30):
            a = random.normal(size=(D, D)) + 1j * random.normal(size=(D, D))
            change = (a + a.conj().T) / 2
            np.fill_diagonal(change, 0)
            change *= eta / np.linalg.norm(change, 2)
            physical_gram = baseline + change
            s = np.linalg.eigvalsh(physical_gram)[0]
            silent = physical_gram - s * np.eye(D)
            q = 1 - s
            fidelity = np.vdot(plus, silent @ plus).real / (D * q)
            assert abs(q - q0) <= eta + 1e-13
            assert 1 - fidelity <= eta / (q0 - eta) + 1e-13
            cases += 1
    return cases


def correlation_projects():
    labels = np.eye(D)
    roots = np.exp(2j * np.pi / D * np.outer(np.arange(D), np.arange(D))) / np.sqrt(D)
    same_z = np.stack([np.kron(col, col) for col in labels.T], axis=1)
    same_f = np.stack([np.kron(col, col.conj()) for col in roots.T], axis=1)
    bell = same_z.sum(axis=1) / np.sqrt(D)
    return (same_z @ same_z.T, same_f @ same_f.conj().T, np.outer(bell, bell.conj()))


def check_silent_witness(random):
    z, fourier, bell = correlation_projects()
    np.testing.assert_allclose(z @ fourier, bell, atol=1e-13)
    np.testing.assert_allclose(fourier @ z, bell, atol=1e-13)
    eigenvalues = np.linalg.eigvalsh(np.eye(D**2) + bell - z - fourier)
    assert eigenvalues.min() >= -1e-13
    cases = 1
    for _ in range(100):
        pure = random.normal(size=D**2) + 1j * random.normal(size=D**2)
        pure /= np.linalg.norm(pure)
        fidelity = np.vdot(pure, bell @ pure).real
        pass_probability = np.vdot(pure, (z + fourier) @ pure).real / 2
        assert fidelity >= 2 * pass_probability - 1 - 1e-13
        cases += 1

    for value, other in product(np.linspace(0, 1, 11), (0, 0.05, 0.32, 1)):
        sharp = np.array([value, other, other, other]) / 4
        leftover = np.sqrt(1 / 4 - sharp)
        density = np.diag(sharp) + np.outer(leftover, leftover)
        probability_silent = np.trace(density) / 9
        sharp_silent = sharp.sum() / 9
        fraction = sharp_silent / probability_silent
        fidelity = np.sum(density) / D
        np.testing.assert_allclose(probability_silent, 1 / 9, atol=1e-13)
        np.testing.assert_allclose(fraction, sharp.sum(), atol=1e-13)
        assert fraction <= (4 / 3) * (1 - fidelity) + 1e-13
        cases += 1
    return cases


def check_statistics():
    accepted = 160
    lower = 0.05 ** (1 / accepted)
    upper = (8 / 3) * (1 - lower)
    np.testing.assert_allclose(binom.sf(accepted - 1, accepted, lower), 0.05)
    np.testing.assert_allclose(upper, 0.0494643575400, atol=1e-13)
    print(f"160/160 passes: one-sided 95% upper bound {upper:.4%} on sharp preselection.")
    return 2


def main():
    random = np.random.default_rng(6934)
    gram = marker_gram()
    cases = (
        check_block_and_residuals(gram)
        + check_perturbations(gram, random)
        + check_silent_witness(random)
        + check_statistics()
    )
    print(f"{cases} cases passed (silent recovery, reset, witness and confidence bound).")


if __name__ == "__main__":
    main()
