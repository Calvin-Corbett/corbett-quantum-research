"""Check two-pulse extraction of Bell correlations from two Gaussian field modes."""

import itertools

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq


IDENTITY = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULI = (X, Y, Z)
PROJECTORS_X = {s: (IDENTITY + s * X) / 2 for s in (-1, 1)}
PROJECTORS_Y = {s: (IDENTITY + s * Y) / 2 for s in (-1, 1)}
HISTORIES = np.array(list(itertools.product((-1, 1), repeat=4)))
DIFFERENCES = HISTORIES[:, None, :] - HISTORIES[None, :, :]
PHASE_A = (HISTORIES[:, None, 0] + HISTORIES[None, :, 0]) * DIFFERENCES[:, :, 1] / 2
PHASE_B = (HISTORIES[:, None, 2] + HISTORIES[None, :, 2]) * DIFFERENCES[:, :, 3] / 2
ZERO = np.array([1, 0])
PATHS = np.array([
    np.kron(PROJECTORS_Y[b] @ PROJECTORS_X[a] @ ZERO,
            PROJECTORS_Y[d] @ PROJECTORS_X[c] @ ZERO)
    for a, b, c, d in HISTORIES
])


def covariance(squeezing, transmission):
    local = (1 - transmission + transmission * np.cosh(2 * squeezing)) / 2
    cross = transmission * np.sinh(2 * squeezing) / 2
    matrix = local * np.eye(4)
    matrix[0, 2] = matrix[2, 0] = cross
    matrix[1, 3] = matrix[3, 1] = -cross
    return matrix


def qubit_state(matrix, first, second, collapse=0.0, classical=False):
    differences = DIFFERENCES * np.array([first, second, first, second])
    exponent = -np.einsum("...i,ij,...j->...", differences, matrix, differences) / 2
    if not classical:
        exponent = exponent + 1j * first * second * (PHASE_A + PHASE_B)
    changed_first_labels = np.count_nonzero(DIFFERENCES[:, :, (0, 2)], axis=-1)
    kernel = np.exp(exponent) * (1 - collapse) ** changed_first_labels
    return PATHS.T @ kernel @ PATHS.conj()


def correlation_matrix(state):
    return np.array([
        [np.trace(state @ np.kron(a, b)).real for b in PAULI] for a in PAULI
    ])


def closed_form(matrix, first, second, collapse=0.0, classical=False):
    q, p = matrix[0, 0], matrix[1, 1]
    c_q, c_p = matrix[0, 2], matrix[1, 3]
    u = np.exp(-2 * first**2 * q)
    u_minus, u_plus = np.exp(-4 * first**2 * np.array([q - c_q, q + c_q]))
    v_minus, v_plus = np.exp(-4 * second**2 * np.array([p - c_p, p + c_p]))
    sine = 0.0 if classical else np.sin(2 * first * second)
    k = 1 - collapse
    factor = sine**2 / 2 + k * sine * u + k**2 * (u_minus + u_plus) / 4
    return np.diag([
        factor * (v_minus - v_plus),
        k**2 * (u_minus - u_plus) / 2,
        factor * (v_minus + v_plus),
    ])


def chsh(matrix):
    singular_values = np.linalg.svd(matrix, compute_uv=False)
    return 2 * np.linalg.norm(singular_values[:2])


def oscillator_state(squeezing, first, second, collapse, cutoff):
    """Use explicit truncated quadrature matrices, independent of the Weyl formula."""
    lower = np.diag(np.sqrt(np.arange(1, cutoff)), 1)
    q = (lower + lower.T) / np.sqrt(2)
    p = (lower - lower.T) / (1j * np.sqrt(2))
    gate_q = expm(-1j * first * np.kron(X, q))
    gate_p = expm(-1j * second * np.kron(Y, p))
    terms = np.tanh(squeezing) ** np.arange(cutoff)
    coefficients = np.zeros((2 * cutoff, 2 * cutoff), dtype=complex)
    coefficients[:cutoff, :cutoff] = np.diag(terms / np.linalg.norm(terms))
    after_q = gate_q @ coefficients @ gate_q.T
    weights = (1 - collapse / 2, collapse / 2)
    flip = (np.eye(2 * cutoff), np.kron(X, np.eye(cutoff)))
    output = np.zeros((4, 4), dtype=complex)
    for a, b in itertools.product(range(2), repeat=2):
        after_p = gate_p @ flip[a] @ after_q @ flip[b].T @ gate_p.T
        amplitudes = after_p.reshape(2, cutoff, 2, cutoff).transpose(0, 2, 1, 3)
        amplitudes = amplitudes.reshape(4, cutoff**2)
        output += weights[a] * weights[b] * (amplitudes @ amplitudes.conj().T)
    return output


def main():
    tests = tuple(itertools.product(
        (0.0, 0.4, 1.0, 2.0, 3.0), (0.75, 0.99, 1.0),
        ((0.15, 0.25), (0.5, 1.0), (0.89, 0.81), (0.6, -0.3)),
        (0.0, 0.25, 0.75, 1.0), (False, True),
    ))
    for r, transmission, (first, second), collapse, classical in tests:
        matrix = covariance(r, transmission)
        state = qubit_state(matrix, first, second, collapse, classical)
        assert np.allclose(state, state.conj().T, atol=1e-12)
        assert np.isclose(np.trace(state), 1, atol=1e-12)
        assert np.linalg.eigvalsh(state)[0] > -1e-10
        exact = closed_form(matrix, first, second, collapse, classical)
        assert np.allclose(correlation_matrix(state), exact, atol=1e-12)
        if classical or collapse == 1.0:
            assert chsh(exact) <= 2 + 1e-12
    direct = tuple(itertools.product(
        (0.0, 0.15, 0.36, 0.56), ((0.2, 0.35), (0.66, 0.74), (0.89, -0.73)),
        (0.0, 0.31, 1.0),
    ))
    max_error = 0.0
    for r, (first, second), collapse in direct:
        direct_state = oscillator_state(r, first, second, collapse, cutoff=32)
        exact_state = qubit_state(covariance(r, 1.0), first, second, collapse)
        max_error = max(max_error, float(np.max(np.abs(direct_state - exact_state))))
    assert max_error < 1e-9
    print(f"{len(tests)} covariance and {len(direct)} direct oscillator controls passed")
    print(f"maximum direct density matrix entry error {max_error:.4g}")
    gain = np.sqrt(np.pi) / 2
    for transmission in (1.0, 0.99, 0.98, 0.975):
        root = brentq(
            lambda r: chsh(closed_form(covariance(r, transmission), gain, gain)) - 2,
            1.0, 5.0,
        )
        print(f"transmission={transmission:.3f}, crossing r={root:.9f}")
    ideal_score = 3 / np.sqrt(2)
    sharp_event_limit = 1 - np.sqrt(2 * np.sqrt(2) - 2)
    energy, duration, hbar = 2.12e-49, 1e-6, 1.054571817e-34
    difference_quanta = duration * energy / (2 * np.pi * hbar)
    commutator = difference_quanta / 2
    excess = 8 * commutator + 8 * commutator**2
    print(f"limiting score {ideal_score:.9f}, projection threshold {sharp_event_limit:.9f}")
    print(f"quadrupole commutator <= {commutator:.5g}; CHSH excess <= {excess:.5g}")
    print("r    coherent     same classical drive    half early projection    full early projection")
    for squeezing in (0.0, 1.0, 2.0, 3.0, 6.0):
        matrix = covariance(squeezing, 1.0)
        cases = ((0.0, False), (0.0, True), (0.5, False), (1.0, False))
        values = [
            chsh(closed_form(matrix, gain, gain, collapse, classical))
            for collapse, classical in cases
        ]
        print(f"{squeezing:.0f}    " + "    ".join(f"{value:.9f}" for value in values))


if __name__ == "__main__":
    main()
