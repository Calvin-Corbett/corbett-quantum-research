"""Read Chou et al. source data and verify a direct two-phonon phase witness."""

import argparse
import hashlib
from math import factorial
from pathlib import Path

import numpy as np
import openpyxl


WORKBOOK_SHA256 = "94650c8debbed6e6522c0ffcb534b7462a42a2c28334ad23bc5f9d40381a0779"


def matrix_magnitudes(workbook, sheet):
    header, *data = list(workbook[sheet].values)
    labels = list(header[1:])
    assert [row[0] for row in data] == labels
    matrix = np.array([row[1:] for row in data], dtype=float)
    assert np.allclose(matrix, matrix.T) and np.min(matrix) >= 0
    assert abs(np.trace(matrix) - 1) < 1e-5
    return labels, matrix / np.trace(matrix)


def occupation_bounds(labels, matrix, occupations, corner):
    left, right = [labels.index(label) for label in occupations]
    a, b, coherence = matrix[left, left], matrix[right, right], matrix[left, right]
    balanced = coherence / np.sqrt(a * b)
    # Minimize the trace of a positive remainder with this coherence and the two diagonal caps.
    smaller = min(a, b)
    minimum_remainder = 2 * coherence if coherence <= smaller else smaller + coherence**2 / smaller
    sharp_cap = 1 - minimum_remainder / (a + b)
    vacuum, doubly_occupied = matrix[0, 0], matrix[labels.index(corner), labels.index(corner)]
    pt_block = np.array([[vacuum, coherence], [coherence, doubly_occupied]])
    threshold = np.sqrt(vacuum * doubly_occupied)
    assert coherence > threshold
    assert np.linalg.eigvalsh(pt_block)[0] < 0
    print(f"Occupations {occupations}, sector weight {a + b:.8f}, |coherence| {coherence:.8f}")
    print(f"  normalized coherence {balanced:.8f}, arbitrary sharp sector ceiling {sharp_cap:.8f}")
    print(f"  ideal same-survival common projection ceiling {1 - balanced:.8f}")
    print(f"  partial transpose separability ceiling for |coherence| {threshold:.8f}")
    print(f"  phase-aligned square-root fidelity {np.sqrt((a + b) / 2 + coherence):.8f}")
    return coherence


def joint_occupation_bound(labels, matrix):
    left = [labels.index(label) for label in ("10", "20")]
    right = [labels.index(label) for label in ("01", "02")]
    entries = matrix[np.ix_(left, right)]
    determinant_minimum = abs(entries[0, 0] * entries[1, 1] - entries[1, 0] * entries[0, 1])
    norm_bound = np.sqrt(np.sum(entries**2) + 2 * determinant_minimum)
    assert abs(np.linalg.svd(entries, compute_uv=False).sum() - norm_bound) < 1e-14
    # The positive block with least trace for this cross block has these two polar factors.
    u, singular_values, v_transpose = np.linalg.svd(entries)
    left_factor = u * np.sqrt(singular_values)
    right_factor = v_transpose.T * np.sqrt(singular_values)
    factor = np.vstack([left_factor, right_factor])
    remainder = factor @ factor.T
    assert abs(np.trace(remainder) - 2 * norm_bound) < 1e-14
    assert np.allclose(remainder[:2, 2:], entries)
    print(f"Normalized reconstruction sharp ceiling from the one-sided cross block: {1 - 2 * norm_bound:.8f}")


def phase_protocol():
    cutoff = 5
    occupations = [(a, b) for a in range(cutoff + 1) for b in range(cutoff + 1 - a)]
    amplitude = np.array([np.exp(-1) / np.sqrt(factorial(a) * factorial(b)) for a, b in occupations])
    first, second = np.array(occupations).T
    numbers = first + second
    rng = np.random.default_rng(62)
    random_state = rng.normal(size=(len(amplitude), 4)) + 1j * rng.normal(size=(len(amplitude), 4))
    rho = random_state @ random_state.conj().T
    rho /= np.trace(rho)
    phases = 2 * np.pi * np.arange(2 * cutoff + 3) / (2 * cutoff + 3)
    moment = 0j
    for global_phase in phases:
        for relative_phase in phases:
            coherent = amplitude * np.exp(1j * (numbers * global_phase + first * relative_phase))
            probability = np.vdot(coherent, rho @ coherent).real
            moment += probability * np.exp(-2j * relative_phase) / len(phases)**2
    keep = (numbers[:, None] == numbers[None, :]) & (first[None, :] - first[:, None] == 2)
    weights = np.outer(amplitude, amplitude) * keep
    assert abs(moment - np.sum(rho * weights)) < 1e-14
    lower_sector = numbers <= 2
    target = rho[occupations.index((0, 2)), occupations.index((2, 0))]
    isolated = np.sum((rho * weights)[np.ix_(lower_sector, lower_sector)])
    assert abs(isolated - np.exp(-2) * target / 2) < 1e-14
    tail = np.trace(rho[np.ix_(~lower_sector, ~lower_sector)]).real
    assert abs(moment - isolated) <= np.exp(-2) * tail / np.sqrt(12) + 1e-14
    print("Two-phase Fourier isolation and occupation-tail bound verified with complex coherences")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    args = parser.parse_args()
    digest = hashlib.sha256(args.workbook.read_bytes()).hexdigest()
    if digest != WORKBOOK_SHA256:
        parser.error(f"Expected publisher workbook {WORKBOOK_SHA256}, received {digest}.")
    with args.workbook.open("rb") as file:
        workbook = openpyxl.load_workbook(file, read_only=True, data_only=True)
        labels, matrix = matrix_magnitudes(workbook, "Fig.3e")
        occupation_bounds(labels, matrix, ("01", "10"), "11")
        labels, matrix = matrix_magnitudes(workbook, "Fig.4e")
        coherence = occupation_bounds(labels, matrix, ("02", "20"), "22")
        joint_occupation_bound(labels, matrix)
        tail = sum(value for label, value, _ in list(workbook["Fig.4d"].values)[1:]
                   if sum(int(digit) for digit in label) >= 3)
        workbook.close()
    phase_protocol()
    signal = np.exp(-2) * coherence / 2
    leakage = np.exp(-2) * tail / np.sqrt(12)
    print(f"Independent diagonal-fit high-number tail {tail:.8f}")
    print(f"Ideal Fourier coefficient {signal:.8f}, largest high-number leakage at that tail {leakage:.8f}")


if __name__ == "__main__":
    main()
