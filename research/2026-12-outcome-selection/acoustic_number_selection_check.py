"""Recover Figure 4(b) and check covariance bounds on acoustic count selection."""

import argparse
import hashlib
from itertools import product
from pathlib import Path

import cvxpy as cp
import fitz
import numpy as np
from matplotlib import colormaps

PDF_SHA256 = "4d3fa1a3525872f17b44cad56cbf4bb2fc44714646344884fef8481cb7724da6"


def symplectic_form(modes):
    return np.kron(np.eye(modes), [[0, 1], [-1, 0]])


def selection_limit(covariance):
    form = symplectic_form(len(covariance) // 2)
    vacuum = np.eye(len(covariance)) + 1j * form
    uncertainty = covariance + 1j * form
    if np.linalg.eigvalsh(uncertainty)[0] < -1e-10:
        raise ValueError("Input covariance violates the uncertainty relation")
    low, high = 0.0, 1.0
    for _ in range(48):
        candidate = (low + high) / 2
        if np.linalg.eigvalsh(uncertainty - candidate * vacuum)[0] >= 0:
            low = candidate
        else:
            high = candidate
    return low


def figure_covariance(pdf_path):
    if hashlib.sha256(pdf_path.read_bytes()).hexdigest() != PDF_SHA256:
        raise ValueError("Use the arXiv PDF revision dated February 15, 2022")
    with fitz.open(pdf_path) as pdf:
        drawings = pdf[4].get_drawings()
    # Coordinates in PDF points. Use the top, measured matrix in Fig. 4(b).
    shapes = [
        shape
        for shape in drawings
        if shape["fill"] is not None
        and 349 < shape["rect"].x0 < 505
        and 155 < shape["rect"].y0 < 279
        and 22 < shape["rect"].width < 23
        and 17 < shape["rect"].height < 18
    ]
    cells = sorted(
        (shape["rect"].y0, shape["rect"].x0, shape["fill"]) for shape in shapes
    )
    if len(cells) != 64:
        raise ValueError("Did not recover all 64 matrix cells")
    rgb = np.array([cell[2] for cell in cells]).reshape(8, 8, 3)
    palette = colormaps["RdBu_r"](np.arange(256))[:, :3]
    color_distances = np.linalg.norm(rgb[:, :, None] - palette, axis=-1)
    assert color_distances.min(axis=-1).max() < 7.1e-5
    index = color_distances.argmin(axis=-1)

    ticks = sorted(
        shape["rect"].y0
        for shape in drawings
        if abs(shape["rect"].x0 - 544.6777) < 0.02
        and 160 < shape["rect"].y0 < 290
        and 2.2 < shape["rect"].width < 2.4
    )
    assert len(ticks) == 9
    slope, center = np.polyfit(np.arange(2, -2.01, -0.5), ticks, deg=1)
    np.testing.assert_allclose(center, 224.9888, atol=1e-3)
    half_range = (max(shape["rect"].y1 for shape in shapes) - center) / abs(slope)
    matrix = half_range * ((index + 0.5) / 128 - 1)
    np.testing.assert_allclose(matrix, matrix.T, atol=1e-12)
    return matrix, half_range / 256


def simultaneous_bound_from_box(matrix, tolerance):
    size = len(matrix)
    form = symplectic_form(size // 2)
    vacuum = np.eye(size) + 1j * form
    measured = cp.Variable((size, size), symmetric=True)
    selected = cp.Variable(nonneg=True)
    # Real block form is equivalent to Hermitian positive semidefiniteness.
    real = measured - selected * np.eye(size)
    imag = (1 - selected) * form
    cone = cp.bmat([[real, -imag], [imag, real]]) >> 0
    problem = cp.Problem(
        cp.Maximize(selected),
        [cp.abs(measured - matrix) <= tolerance, selected <= 1, cone],
    )
    problem.solve(solver="CLARABEL")
    if problem.status not in ("optimal", "optimal_inaccurate"):
        raise ValueError(f"Covariance box optimization failed: {problem.status}")

    # Recover a dual witness, remove numerical negative eigenvalues, and
    # evaluate its bound directly against the entire entrywise box.
    dual = cone.dual_value
    witness = dual[:size, :size] + dual[size:, size:] + 1j * (
        dual[size:, :size] - dual[:size, size:]
    )
    eigenvalues, eigenvectors = np.linalg.eigh(witness)
    witness = (eigenvectors * eigenvalues.clip(min=0)) @ eigenvectors.conj().T
    normalizer = np.trace(witness @ vacuum).real
    if normalizer < 1e-10:
        return 1.0
    upper = (
        np.trace(witness @ (matrix + 1j * form)).real
        + tolerance * np.abs(witness.real).sum()
    ) / normalizer
    return min(1, upper)


def one_mode_per_run_example(matrix):
    size = len(matrix)
    modes = size // 2
    form = symplectic_form(modes)
    pieces = [cp.Variable((size, size), symmetric=True) for _ in range(modes)]
    weights = cp.Variable(modes, nonneg=True)
    error = cp.Variable(nonneg=True)
    conditions = [
        cp.sum(weights) == 1,
        weights >= 0.001,
        cp.abs(sum(pieces) - matrix) <= error,
    ]
    for mode, part in enumerate(pieces):
        first = 2 * mode
        pair = slice(first, first + 2)
        outside = [index for index in range(size) if index not in (first, first + 1)]
        conditions += [
            part + 1j * weights[mode] * form >> 0,
            part[pair, outside] == 0,
            part[first, first] == part[first + 1, first + 1],
            part[first, first + 1] == 0,
        ]
    problem = cp.Problem(cp.Minimize(error), conditions)
    problem.solve(solver="CLARABEL")
    if problem.status not in ("optimal", "optimal_inaccurate"):
        raise ValueError(f"Single-mode construction failed: {problem.status}")

    # Make the construction exactly block diagonal on the selected modes
    # and inflate only enough to meet uncertainty despite solver roundoff.
    total = np.zeros_like(matrix)
    for mode, part in enumerate(pieces):
        first = 2 * mode
        pair = slice(first, first + 2)
        block = part.value.copy()
        selected_variance = np.trace(block[pair, pair]) / 2
        block[pair, :] = 0
        block[:, pair] = 0
        block[pair, pair] = selected_variance * np.eye(2)
        slack = np.linalg.eigvalsh(block + 1j * weights.value[mode] * form)[0]
        block += np.eye(size) * (max(0.0, -slack) + 1e-9)
        assert np.linalg.eigvalsh(block + 1j * weights.value[mode] * form)[0] > 0
        total += block
    np.testing.assert_allclose(weights.value.sum(), 1.0, atol=1e-9)
    return np.abs(total - matrix).max(), weights.value


def check_two_mode_formula():
    rng = np.random.default_rng(841)
    signs = np.diag([1, -1])
    for _ in range(32):
        r = rng.uniform(0.15, 1.2)
        weight = rng.uniform(0.05, 0.9)
        n = weight * np.sinh(r)**2
        m = weight * np.sinh(r) * np.cosh(r)
        block = np.eye(2) * (2*n + 1)
        coupling = 2*m*signs
        matrix = np.block([[block, coupling], [coupling, block]])
        np.testing.assert_allclose(selection_limit(matrix), 1 + n - m*m/n, atol=1e-10)
        np.testing.assert_allclose(selection_limit(matrix), 1 - weight, atol=1e-10)
    print("32 two-mode squeezed-vacuum and vacuum mixtures verified.")


def check_four_mode_measurement():
    rng = np.random.default_rng(145)
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    bit_strings = np.array(list(product(range(2), repeat=4)))
    readouts = []
    for settings in bit_strings:
        observable = np.ones((1, 1))
        for use_y in settings:
            observable = np.kron(observable, y if use_y else x)
        readouts.append((1j**settings.sum()) * observable / 16)

    for _ in range(32):
        state = rng.normal(size=16) + 1j * rng.normal(size=16)
        state /= np.linalg.norm(state)
        rho = np.outer(state, state.conj())
        measured = sum(np.trace(rho @ term) for term in readouts)
        np.testing.assert_allclose(measured, rho[-1, 0], atol=1e-14)
        for mode in range(4):
            numbers = bit_strings[:, mode]
            selected = rho * (numbers[:, None] == numbers[None, :])
            np.testing.assert_allclose(sum(np.trace(selected @ term) for term in readouts), 0)
    print("32 phase readouts verified before and after each of four local projections.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("andersson_pdf", type=Path, help="arXiv PDF for 2007.05826")
    args = parser.parse_args()
    check_two_mode_formula()
    check_four_mode_measurement()
    matrix, half_bin = figure_covariance(args.andersson_pdf)
    print(np.array2string(matrix, precision=4))
    print(f"Palette half-bin width: {half_bin:.6f} vacuum units")
    minimum = np.linalg.eigvalsh(matrix + 1j * symplectic_form(4))[0]
    print(f"Uncertainty minimum at palette centers: {minimum:.6f}")
    assert -0.02 < minimum < 0
    for tolerance in (0.01, 0.02, 0.04, 0.08):
        upper = simultaneous_bound_from_box(matrix, tolerance)
        print(f"Element tolerance {tolerance:.2f}: simultaneous-selection upper bound {upper:.6f}")
    error, weights = one_mode_per_run_example(matrix)
    assert error < 0.02
    print(f"One selected mode per run can match within {error:.6f} per entry")
    print(f"Example weights: {np.round(weights, 6)}")


if __name__ == "__main__":
    main()
