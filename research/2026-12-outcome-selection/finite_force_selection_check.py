"""Verify the finite-force channel, sharp-event bounds, and local simulation."""
import itertools
import math

import numpy as np


PARTIAL_TRANSPOSE = (0, 3, 2, 1)
MASK_A = np.equal.outer([0, 0, 1, 1], [0, 0, 1, 1])
Z_A = np.array([1, 1, -1, -1])
Z_B = np.array([1, -1, 1, -1])
U = np.diag(np.exp(-0.25j * math.pi * Z_A * Z_B))


def partial_transpose(matrix):
    return matrix.reshape(2, 2, 2, 2).transpose(
        PARTIAL_TRANSPOSE
    ).reshape(4, 4)


def minimum_eigenvalue(matrix):
    return np.linalg.eigvalsh(matrix)[0]


def check_positive_and_ppt(matrix):
    assert minimum_eigenvalue(matrix) >= -2e-12
    assert minimum_eigenvalue(partial_transpose(matrix)) >= -2e-12


def covariance_checks(rng):
    for _ in range(320):
        a, b, g, time = rng.uniform(0.02, 2.0, size=4)
        d = rng.uniform(-0.95, 0.95) * math.sqrt(a * b)
        da = np.subtract.outer(Z_A, Z_A)
        db = np.subtract.outer(Z_B, Z_B)
        energy_difference = np.subtract.outer(Z_A * Z_B, Z_A * Z_B)
        gram = np.exp(
            -0.5 * time * (a * da**2 + 2.0 * d * da * db + b * db**2)
            -1j * g * time * energy_difference
        )
        criterion = (
            math.sinh(2.0 * a * time) * math.sinh(2.0 * b * time)
            - math.sinh(2.0 * d * time)**2
            - math.sin(2.0 * g * time)**2
        )
        assert minimum_eigenvalue(gram) >= -2e-12
        observed = minimum_eigenvalue(partial_transpose(gram))
        assert (observed >= 0.0) == (criterion >= 0.0)


def clifford_gram(u, v):
    # The configuration order is 00, 01, 10, 11.
    classical_phase_noise = np.kron(
        np.array([[1.0, u], [u, 1.0]]),
        np.array([[1.0, v], [v, 1.0]]),
    )
    return U @ classical_phase_noise @ U.conj().T


def event_checks(rng):
    for _ in range(192):
        u = rng.uniform(0.01, 0.95)
        v = rng.uniform(0.001, (1.0 - u) / (1.0 + u))
        gram = clifford_gram(u, v)

        choice_limit = 1.0 - u * (1.0 + v)
        best_hit = clifford_gram(0.0, v / choice_limit)
        check_positive_and_ppt(gram - choice_limit * best_hit)
        excessive = choice_limit + min(1e-5, (1.0 - choice_limit) / 2)
        best_excess_hit = clifford_gram(0.0, v / excessive)
        assert minimum_eigenvalue(
            partial_transpose(gram - excessive * best_excess_hit)
        ) < 0.0

        calibrated_limit = 1.0 - u * (1.0 + v) / (1.0 - v)
        fixed_hit = gram * MASK_A
        check_positive_and_ppt(gram - calibrated_limit * fixed_hit)
        excessive = calibrated_limit + min(1e-5, (1.0 - calibrated_limit) / 2)
        assert minimum_eigenvalue(
            partial_transpose(gram - excessive * fixed_hit)
        ) < 0.0

        joint_limit = 1.0 - u - v - u * v
        check_positive_and_ppt(gram - joint_limit * np.eye(4))
        assert minimum_eigenvalue(
            partial_transpose(gram - (joint_limit + 1e-5) * np.eye(4))
        ) < 0.0


def teleportation_checks(rng):
    u = v = 0.4
    gram = clifford_gram(u, v)
    q = 1.0 - u * (1.0 + v)
    residual = (gram - q * clifford_gram(0.0, v / q)) / (1.0 - q)
    cases = (gram, residual, clifford_gram(0.0, v / q))
    paulis = (
        np.eye(2),
        np.array([[0, 1], [1, 0]]),
        np.array([[0, -1j], [1j, 0]]),
        np.diag([1, -1]),
    )
    for schur in cases:
        check_positive_and_ppt(schur)
        resource = np.zeros((16, 16), dtype=complex)
        encoded = 5 * np.arange(4)
        resource[np.ix_(encoded, encoded)] = schur / 4.0
        for _ in range(12):
            vector = rng.normal(size=4) + 1j * rng.normal(size=4)
            vector /= np.linalg.norm(vector)
            rho = np.outer(vector, vector.conj())
            desired = schur * rho
            for pauli_a, pauli_b in itertools.product(paulis, repeat=2):
                pauli = np.kron(pauli_a, pauli_b)
                bra = pauli.conj().T / 2.0
                pre_correction = np.einsum(
                    "im,jn,ij,monp->op",
                    bra, bra.conj(), rho, resource.reshape(4, 4, 4, 4),
                )
                correction = U @ pauli @ U.conj().T
                operator_schmidt = correction.reshape(2, 2, 2, 2).transpose(
                    0, 2, 1, 3
                ).reshape(4, 4)
                assert np.linalg.svd(operator_schmidt, compute_uv=False)[1] < 2e-12
                recovered = correction @ pre_correction @ correction.conj().T
                assert np.max(np.abs(16.0 * recovered - desired)) < 2e-12


def main():
    rng = np.random.default_rng(20261210)
    covariance_checks(rng)
    event_checks(rng)
    teleportation_checks(rng)
    print("Verified 320 covariance maps and 192 sharp-event bounds.")
    print("Verified all 576 local Bell-measurement correction cases.")
    u = v = 0.4
    print(f"Maximum sharp source fraction: {1.0 - u * (1.0 + v):.6f}")
    print(f"Sharp source fraction with calibrated probe: "
          f"{1.0 - u * (1.0 + v) / (1.0 - v):.6f}")
    print(f"Maximum simultaneous sharp fraction: {1.0 - u - v - u * v:.6f}")


if __name__ == "__main__":
    main()
