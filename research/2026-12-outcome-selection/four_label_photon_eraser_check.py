"""Check optimal classical-feedback erasure for a four-label single-photon record."""

from itertools import product

import numpy as np


DIMENSION = 4
DETERMINISTIC_LIMIT = (2 + np.sqrt(3)) / 4
HERALDED_LIMIT = 2 / 3


def tetrahedral_markers():
    sigma = np.array(
        [[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]],
        dtype=complex,
    )
    directions = np.array(
        [[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]],
        dtype=float,
    ) / np.sqrt(3)
    projectors = (np.eye(2) + np.einsum("nd,dij->nij", directions, sigma)) / 2
    _, eigenvectors = np.linalg.eigh(projectors)
    return eigenvectors[:, :, -1]


def source_diagonals(reports, markers):
    return reports.conj() @ markers.T


def evaluate_recovery(diagonals):
    magnitudes = abs(diagonals)
    fidelity = np.sum(magnitudes.sum(axis=1) ** 2) / DIMENSION**2
    exact_success = np.sum(magnitudes.min(axis=1) ** 2)
    return fidelity, exact_success


def random_frame(random, outcomes):
    vectors = random.normal(size=(outcomes, 2)) + 1j * random.normal(size=(outcomes, 2))
    values, basis = np.linalg.eigh(vectors.conj().T @ vectors)
    inverse = (basis / np.sqrt(values)) @ basis.conj().T
    return vectors @ inverse


def check_optimal_frame(markers, random):
    best = markers / np.sqrt(2)
    np.testing.assert_allclose(best.conj().T @ best, np.eye(2), atol=1e-13)
    np.testing.assert_allclose(
        evaluate_recovery(source_diagonals(best, markers)),
        (DETERMINISTIC_LIMIT, HERALDED_LIMIT),
        atol=1e-13,
    )
    cases = 1
    for size in (2, 3, 4, 8):
        for _ in range(80):
            frame = random_frame(random, size)
            np.testing.assert_allclose(frame.conj().T @ frame, np.eye(2), atol=1e-12)
            fidelity, exact_success = evaluate_recovery(source_diagonals(frame, markers))
            assert fidelity <= DETERMINISTIC_LIMIT + 1e-13
            assert exact_success <= HERALDED_LIMIT + 1e-13
            cases += 1
    return cases


def check_spherical_optimization(markers, random):
    rays = random.normal(size=(500, 2)) + 1j * random.normal(size=(500, 2))
    rays /= np.linalg.norm(rays, axis=1)[:, None]
    probabilities = abs(source_diagonals(rays, markers)) ** 2
    np.testing.assert_allclose(probabilities.sum(axis=1), 2, atol=1e-13)
    np.testing.assert_allclose((probabilities**2).sum(axis=1), 4 / 3, atol=1e-13)
    assert np.all(np.sqrt(probabilities).sum(axis=1) <= 1 + np.sqrt(3) + 1e-13)
    assert np.all(probabilities.min(axis=1) <= 1 / 3 + 1e-13)
    return len(rays)


def check_filters(markers, random):
    diagonals = source_diagonals(markers / np.sqrt(2), markers)
    filters = 1 / (np.sqrt(6) * diagonals)
    assert np.max(abs(filters)) <= 1 + 1e-13
    corrected = filters * diagonals
    np.testing.assert_allclose(corrected, np.ones((4, 4)) / np.sqrt(6), atol=1e-13)
    cases = 1
    for _ in range(21):
        incident = random.normal(size=4) + 1j * random.normal(size=4)
        incident /= np.linalg.norm(incident)
        np.testing.assert_allclose(
            np.sum(abs(corrected * incident) ** 2), HERALDED_LIMIT, atol=1e-13
        )
        cases += 1
    entangled = np.eye(4, dtype=complex).reshape(16) / 2
    density = np.outer(entangled, entangled.conj())
    for sharp, chosen_label in product(np.linspace(0, 1, 11), range(4)):
        selected = np.zeros((16, 16), dtype=complex)
        selected[5 * chosen_label, 5 * chosen_label] = 1
        mixed = (1 - sharp) * density + sharp * selected
        recovered = np.zeros((16, 16), dtype=complex)
        for outcome in range(4):
            op = np.kron(np.eye(4), np.diag(corrected[outcome]))
            recovered += op @ mixed @ op.conj().T
        np.testing.assert_allclose(np.trace(recovered), HERALDED_LIMIT, atol=1e-13)
        np.testing.assert_allclose(
            np.vdot(entangled, recovered @ entangled).real / np.trace(recovered),
            1 - sharp * 3 / 4,
            atol=1e-13,
        )
        cases += 1
    return cases


def main():
    random = np.random.default_rng(24318)
    markers = tetrahedral_markers()
    cases = (
        check_optimal_frame(markers, random)
        + check_spherical_optimization(markers, random)
        + check_filters(markers, random)
    )
    print(f"{cases} cases passed (photon POVMs, deterministic fidelity, and exact recovery).")
    print(f"Best deterministic fidelity {DETERMINISTIC_LIMIT:.8f}; exact recovery {HERALDED_LIMIT:.8f}.")


if __name__ == "__main__":
    main()
