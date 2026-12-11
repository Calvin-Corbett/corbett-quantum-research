"""Replay source-data tables from Liu et al., Nature 652, 51 (2026).

Download Fig_2b.xlsx, Fig_3a.xlsx, Fig_3d.xlsx, Fig_4b.xlsx and Fig_4c.xlsx from
https://doi.org/10.5281/zenodo.18218281. Pass the containing directory.
Python dependencies are NumPy and openpyxl.
"""

import argparse
from hashlib import md5
from math import sqrt
from pathlib import Path

import numpy as np
from openpyxl import load_workbook


CHECKSUMS = {
    "Fig_2b.xlsx": "43762a04375b9f706f4fcaf842a1acd3",
    "Fig_3a.xlsx": "53627eec6572f93b47fcb202c3f1ba42",
    "Fig_3d.xlsx": "e590e1d922c6c519ee243993f391459c",
    "Fig_4b.xlsx": "cc9678cf94193029b8783c142a0a9cba",
    "Fig_4c.xlsx": "ae11a3b6210a36023d068dbc7f9cf20e",
}
AXES = "XYZ"
PAULI = (np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))


def published_sheet(folder, name, sheet, prefix):
    path = folder / (prefix + name)
    if md5(path.read_bytes()).hexdigest() != CHECKSUMS[name]:
        raise ValueError(f"{name} does not match the public source-data file")
    book = load_workbook(path, read_only=True, data_only=True)
    try:
        return list(book[sheet].values)
    finally:
        book.close()


def bell_bounds(score):
    full = 2 * sqrt(2)
    general = (full - score) / (full - 2)
    fixed_qubit = 1 - sqrt(max(0, (score/2)**2 - 1))
    return general, fixed_qubit


def delay_controls(profile):
    times, counts = np.array(profile[1:], dtype=float).T
    bin_width = np.mean(np.diff(times))
    np.testing.assert_allclose(np.diff(times), bin_width, rtol=1e-8)
    distribution = counts / counts.sum()
    print(f"Published telecom profile: {counts.size} bins, {int(counts.sum()):,} counts, {bin_width:.6f} ns per bin")
    for shift in (0, 2, 5, 10, 15):
        first = np.pad(distribution, (0, shift))
        second = np.pad(distribution, (shift, 0))
        overlap = np.sqrt(first * second).sum()
        distance = np.abs(first - second).sum() / 2
        np.testing.assert_allclose([first.sum(), second.sum()], [1, 1], atol=1e-14)
        assert distance**2 + overlap**2 <= 1 + 1e-14
        print(f"Delay {shift*bin_width:6.3f} ns: timing overlap={overlap:.6f}, "
              f"timestamp-only equal-prior guess={(1+distance)/2:.6f}")


def covariance_checks():
    rng = np.random.default_rng(20261212)
    for _ in range(500):
        axis = rng.normal(size=(4, 3))
        axis /= np.linalg.norm(axis, axis=1, keepdims=True)
        a0, a1, b0, b1 = axis
        coefficient = np.outer(a0, b0 + b1) + np.outer(a1, b0 - b1)
        first, second, zero = np.linalg.svd(coefficient, compute_uv=False)
        np.testing.assert_allclose((first**2 + second**2, zero), (4, 0), atol=1e-14)
        operator = sum(coefficient[i, j] * np.kron(PAULI[i], PAULI[j]) for i in range(3) for j in range(3))
        np.testing.assert_allclose(np.linalg.eigvalsh(operator)[-1], first + second, atol=1e-14)

    # Bell pair plus the mixture of its two product branches attains the bound.
    for fraction in np.linspace(0, 1, 21):
        a0, a1 = PAULI[2], PAULI[0]
        angle = np.arctan(1 - fraction)
        b0 = np.cos(angle)*PAULI[2] + np.sin(angle)*PAULI[0]
        b1 = np.cos(angle)*PAULI[2] - np.sin(angle)*PAULI[0]
        bell = np.array([1, 0, 0, 1]) / sqrt(2)
        entangled = np.outer(bell, bell)
        state = (1-fraction)*entangled + fraction*np.diag(np.diag(entangled))
        result = np.trace(state @ (np.kron(a0, b0+b1) + np.kron(a1, b0-b1))).real
        np.testing.assert_allclose(result, 2*sqrt(1+(1-fraction)**2), atol=1e-14)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path)
    parser.add_argument("--prefix", default="")
    args = parser.parse_args()
    profile = published_sheet(args.directory, "Fig_2b.xlsx", "Fig_2b_1550nm_profile", args.prefix)
    delay_controls(profile)
    correlations = published_sheet(args.directory, "Fig_3a.xlsx", "Fig_3a_contrast_bar", args.prefix)[1:]
    for sign, col in ((1, 1), (-1, 3)):
        matrix = np.zeros((3, 3))
        errors = np.zeros((3, 3))
        for row in correlations:
            i, j = map(AXES.index, row[0])
            matrix[i, j], errors[i, j] = row[col:col+2]
        overlap = (1 + sign*(matrix[0, 0]+matrix[1, 1]) - matrix[2, 2]) / 4
        overlap_margin = np.trace(errors) / 4
        reconstructed = (np.eye(4) + sum(matrix[i, j] * np.kron(PAULI[i], PAULI[j])
                                         for i in range(3) for j in range(3))) / 4
        min_eigenvalue = np.linalg.eigvalsh(reconstructed)[0]
        print(f"Herald {sign:+}: fixed Bell overlap {overlap:.6f}; cut cap {2*(1-overlap):.6f}; "
              f"one-reported-deviation rectangle cap {2*(1-overlap+overlap_margin):.6f}; "
              f"linear inversion min eigenvalue {min_eigenvalue:.6f}")
    cumulative = published_sheet(args.directory, "Fig_4b.xlsx", "Fig_4b_accumulated_data", args.prefix)
    scores = published_sheet(args.directory, "Fig_4c.xlsx", "Fig_4c_CHSH_QBER", args.prefix)
    assert len(scores) == len(cumulative)
    _, accepted = cumulative[-1]
    hours, score, std, qber, _ = scores[-1]
    print(f"Published end point: {accepted:,} heralds over {hours:.3f} valid hours, S={score:.9f}, "
          f"reported sd={std:.9f}, QBER={qber:.7f}")
    for multiple in (0, 1, 2):
        general, fixed = bell_bounds(score-multiple*std)
        print(f"S minus {multiple} reported deviations: general cap {general:.6f}; common qubit measurements cap {fixed:.6f}")
    storage = published_sheet(args.directory, "Fig_3d.xlsx", "Fig_3d_alpha=17%", args.prefix)
    for time, fidelity, error in storage[1:]:
        print(f"Storage {int(time):3} ms: Bell overlap {fidelity:.6f}, reported sd {error:.6f}, point cap {2*(1-fidelity):.6f}")
    covariance_checks()
    print("500 measurement-axis checks and 21 tight mixture controls passed.")


if __name__ == "__main__":
    main()
