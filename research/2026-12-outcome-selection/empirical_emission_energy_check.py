"""Reproduce early energy-selection bounds from Clementi et al.'s public archive."""

import argparse
import hashlib
from io import BytesIO
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from openpyxl import load_workbook


ARCHIVE_SHA256 = "b573bf2342b25c97f28c605b5a1a425d538b9cb3912bf711e145ec73b1c4b3dc"
CLEMENTI_ARCHIVE = "https://doi.org/10.5281/zenodo.7464081"
PAIRS = ((0, 3), (1, 2))
SIDE_LABELS = (np.array([0, 0, 1, 1]), np.array([0, 1, 0, 1]))


def coherence_witness(state):
    witness = np.zeros((4, 4), dtype=complex)
    for first, second in PAIRS:
        coherence = state[first, second]
        if abs(coherence) > 0:
            witness[first, second] = coherence / abs(coherence)
            witness[second, first] = witness[first, second].conjugate()
    return witness


def two_coherence_bound(state):
    return 1 - 2 * sum(abs(state[pair]) for pair in PAIRS)


def read_published_matrix(sheet):
    values = np.array(
        list(sheet.iter_rows(min_row=2, max_row=5, max_col=8, values_only=True)),
        dtype=float,
    )
    matrix = values[:, :4] + 1j * values[:, 4:]
    np.testing.assert_allclose(matrix, matrix.conj().T, atol=1e-12)
    # The source consists of rounded figure values, without a statistical error model.
    assert abs(np.trace(matrix) - 1) < 3e-5
    assert np.linalg.eigvalsh(matrix)[0] > -3e-5
    return matrix


def check_archive(path):
    content = path.read_bytes()
    if hashlib.sha256(content).hexdigest() != ARCHIVE_SHA256:
        raise ValueError(f"Archive checksum differs from the published dataset at {CLEMENTI_ARCHIVE}")
    checks = 0
    with ZipFile(BytesIO(content)) as archive:
        for book, sheets, target in (
            ("fig5.xlsx", ("phi+", "phi-"), PAIRS[0]),
            ("fig6.xlsx", ("psi+", "psi-"), PAIRS[1]),
        ):
            workbook = load_workbook(BytesIO(archive.read(book)), read_only=True, data_only=True)
            try:
                for sheet in sheets:
                    state = read_published_matrix(workbook[sheet])
                    coherence = state[target]
                    diagonal = np.real(state.diagonal())[list(target)]
                    sign = 1 if sheet.endswith("+") else -1
                    fidelity = float(sum(diagonal) / 2) + sign * coherence.real
                    first_bound = 1 - 2 * abs(coherence)
                    combined_bound = two_coherence_bound(state)
                    witness = coherence_witness(state)
                    np.testing.assert_allclose(
                        np.trace(witness @ state), 1 - combined_bound, atol=1e-12
                    )
                    print(
                        f"{sheet:4s} fidelity={fidelity:.6f} "
                        f"target bound={first_bound:.6f} both-coherence bound={combined_bound:.6f}"
                    )
                    if sheet == "phi-":
                        fixed_phase_bound = 1 + 2 * sum(state[pair].real for pair in PAIRS)
                        balanced_contrast = abs(coherence.real) / np.sqrt(np.prod(diagonal))
                        guess_bound = (1 + np.sqrt(1 - balanced_contrast**2)) / 2
                        np.testing.assert_allclose(fixed_phase_bound, 0.0308, atol=1e-12)
                        np.testing.assert_allclose(guess_bound, 0.618777520052, atol=1e-12)
                        print(
                            f"     fixed-phase bound={fixed_phase_bound:.6f} "
                            f"balanced guess bound={guess_bound:.6f}"
                        )
                    checks += 1
            finally:
                workbook.close()
    return checks


def density(random, size):
    basis = random.normal(size=(size, size)) + 1j * random.normal(size=(size, size))
    product_matrix = basis @ basis.conj().T
    return product_matrix / np.trace(product_matrix)


def check_selection_witness(random):
    checks = 0
    for fraction, left_share in product(np.linspace(0, 1, 9), np.linspace(0, 1, 7)):
        selected = np.zeros((4, 4), dtype=complex)
        for share, labels in zip((left_share, 1 - left_share), SIDE_LABELS):
            selected += share * np.where(labels[:, None] == labels, density(random, 4), 0)
        remaining = density(random, 4)
        state = fraction * selected + (1 - fraction) * remaining
        witness = coherence_witness(state)
        assert np.linalg.norm(witness, 2) <= 1 + 1e-12
        np.testing.assert_allclose(np.trace(witness @ selected), 0, atol=1e-12)
        assert fraction <= two_coherence_bound(state) + 1e-12
        checks += 1

        even_weight = random.uniform()
        unselected = np.zeros((4, 4))
        for weight, (first, second) in zip((even_weight, 1 - even_weight), PAIRS):
            unselected[np.ix_((first, second), (first, second))] = weight / 2
        sharp_model = fraction * selected + (1 - fraction) * unselected
        np.testing.assert_allclose(two_coherence_bound(sharp_model), fraction, atol=1e-12)
        checks += 1
    return checks


def check_imperfect_records(random):
    checks = 0
    for _ in range(32):
        first = random.dirichlet(np.ones(5))
        second = random.dirichlet(np.ones(5))
        variation = np.abs(first - second).sum() / 2
        overlap = np.sqrt(first * second).sum()
        assert variation**2 + overlap**2 <= 1 + 1e-12
        checks += 1
    for success in np.linspace(0.5, 1, 21):
        first = np.array([success, 1 - success])
        second = first[::-1]
        variation = np.abs(first - second).sum() / 2
        overlap = np.sqrt(first * second).sum()
        np.testing.assert_allclose(variation**2 + overlap**2, 1, atol=1e-12)
        checks += 1
    return checks


def check_ion_herald(random):
    singlet = np.array([0, 1, -1, 0]) / np.sqrt(2)
    optical_tag = np.diag(np.full(4, 1 / 2))
    pure = np.outer(optical_tag.ravel(), optical_tag.ravel())
    checks = 0
    for probability in np.linspace(0, 1, 21):
        state = pure.copy()
        for labels in SIDE_LABELS:
            atomic_labels = np.repeat(labels, 4)
            projected = np.where(atomic_labels[:, None] == atomic_labels, state, 0)
            state = (1 - probability) * state + probability * projected
        optical_before = np.trace(pure.reshape(4, 4, 4, 4), axis1=0, axis2=2)
        optical_after = np.trace(state.reshape(4, 4, 4, 4), axis1=0, axis2=2)
        np.testing.assert_allclose(optical_after, optical_before, atol=1e-12)
        effect = density(random, 4)
        np.testing.assert_allclose(
            np.trace(effect @ optical_after), np.trace(effect @ optical_before), atol=1e-12
        )
        memory = np.einsum("a,iajb,b->ij", singlet, state.reshape(4, 4, 4, 4), singlet)
        np.testing.assert_allclose(np.trace(memory), 1 / 4, atol=1e-12)
        conditional_memory = memory / np.trace(memory)
        # For this model the spin state is supported only in the odd sector.
        np.testing.assert_allclose(
            2 * abs(conditional_memory[1, 2]), (1 - probability) ** 2, atol=1e-12
        )
        checks += 1
    return checks


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help=f"open_data.zip from {CLEMENTI_ARCHIVE}")
    args = parser.parse_args()
    random = np.random.default_rng(7464081)
    cases = (
        check_archive(args.archive)
        + check_selection_witness(random)
        + check_imperfect_records(random)
        + check_ion_herald(random)
    )
    print("Maunz et al. reported C=0.77, giving 23.0% among heralds and")
    print(f"{1 - np.sqrt(0.77):.3%} per emission in the independent branch-blind model.")
    print(f"{cases} empirical and model cases passed.")


if __name__ == "__main__":
    main()
