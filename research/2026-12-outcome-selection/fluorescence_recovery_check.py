"""Check recovery bounds for a partially captured spontaneous-emission mode."""

from math import exp, sqrt

import cvxpy as cp
import numpy as np


def recovery_bounds(survival, captured):
    atom_amplitude = sqrt(survival)
    accessible_amplitude = sqrt(survival + captured)
    coherent = (1 + accessible_amplitude) ** 2 / 4
    classical = (1 + atom_amplitude) * (1 + accessible_amplitude) / 4
    counting = ((1 + atom_amplitude) ** 2 + captured) / 4
    return coherent, classical, counting


def conditional_recovery(survival, captured, vacuum_weight, photon_weight):
    """Return optimal branch score before dividing by four, and a dual check."""
    loss = 1 - survival - captured
    u, v = sqrt(vacuum_weight), sqrt(photon_weight)
    surviving = np.array([[u, v * sqrt(captured)], [0, u * sqrt(survival)]])
    lost = np.array([[0, u * sqrt(loss)], [0, 0]])
    p, q = surviving.ravel(), lost.ravel()
    objective = np.outer(p, p) + np.outer(q, q)
    a_term = u * (1 + sqrt(survival))
    b_term = v * sqrt(captured)
    radiative_loss = u**2 * loss
    values, vectors = np.linalg.eigh(
        [[a_term**2, a_term * b_term], [a_term * b_term, b_term**2 + radiative_loss]]
    )
    a, b = vectors[:, -1]
    unitary = np.array([[a, -b], [b, a]])
    score = np.trace(unitary @ surviving) ** 2 + np.trace(unitary @ lost) ** 2
    certificate = unitary.T @ (
        np.trace(unitary @ surviving) * surviving.T + np.trace(unitary @ lost) * lost.T
    )
    np.testing.assert_allclose(certificate, certificate.T, atol=1e-10)
    np.testing.assert_allclose(np.trace(certificate), score, atol=1e-10)
    assert np.linalg.eigvalsh(np.kron(certificate, np.eye(2)) - objective).min() > -1e-10
    np.testing.assert_allclose(score, values[-1], atol=1e-10)
    return score, objective


def semidefinite_score(objective):
    """Independently optimize all trace-preserving qubit recovery channels."""
    choi = cp.Variable((4, 4), symmetric=True)
    trace_out = cp.bmat(
        [[cp.trace(choi[2 * i : 2 * i + 2, 2 * j : 2 * j + 2]) for j in range(2)] for i in range(2)]
    )
    problem = cp.Problem(cp.Maximize(cp.trace(objective @ choi)), [choi >> 0, trace_out == np.eye(2)])
    score = problem.solve(solver=cp.CLARABEL)
    if problem.status != cp.OPTIMAL:
        raise RuntimeError(f"Recovery SDP ended with {problem.status}")
    return score


def check():
    rng = np.random.default_rng(4183)
    cases = rng.dirichlet(np.ones(3), size=500)
    for index, (survival, captured, _) in enumerate(cases):
        coherent, classical, counting = recovery_bounds(survival, captured)
        equator, _ = conditional_recovery(survival, captured, 0.5, 0.5)
        np.testing.assert_allclose(classical, equator / 2, atol=1e-10)
        assert counting <= classical <= coherent

        # Random complete rank-one POVM on the two-dimensional field subspace.
        rows = rng.normal(size=(6, 2)) + 1j * rng.normal(size=(6, 2))
        isometry, _ = np.linalg.qr(rows)
        score = 0.0
        for u, v in isometry:
            branch_score, objective = conditional_recovery(survival, captured, abs(u) ** 2, abs(v) ** 2)
            if index < 4:
                np.testing.assert_allclose(branch_score, semidefinite_score(objective), atol=1e-7)
            score += branch_score
        assert score / 4 <= classical + 1e-10

    np.testing.assert_allclose(recovery_bounds(0, 1), (1, 0.5, 0.5))
    np.testing.assert_allclose(recovery_bounds(1, 0), (1, 1, 1))
    np.testing.assert_allclose(recovery_bounds(0, 0), (0.25, 0.25, 0.25))
    print("Checked 500 random field measurements, 24 recovery SDPs and three endpoints.")
    for efficiencies in (0.30, 1.00):
        survival = exp(-1)
        captured = efficiencies * (1 - survival)
        coherent, classical, counting = recovery_bounds(survival, captured)
        print(
            f"At one T1, capture={efficiencies:.2f}:"
            f" coherent={coherent:.6f}, classical={classical:.6f}, counting={counting:.6f}"
        )
    process_fidelity = 0.8002
    print(f"Remote-transfer complete early-record fraction <= {2 * (1 - process_fidelity):.4f}")


if __name__ == "__main__":
    check()
