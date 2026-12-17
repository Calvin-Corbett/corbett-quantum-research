"""Read Feng et al.'s Figure 2 counts and check the first-emission bounds."""

from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from math import cos, exp, sin, sqrt
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from numpy.polynomial.hermite import hermgauss
from numpy.testing import assert_allclose
from openpyxl import load_workbook
from scipy.stats import beta


SOURCE = (
    "https://static-content.springer.com/esm/art%3A10.1038%2Fs41467-023-44220-z/"
    "MediaObjects/41467_2023_44220_MOESM3_ESM.xlsx"
)
SOURCE_SHA256 = "ba0721afc3d2c6020d2e59e2366bf86b3b41fdfc8a5ff3c98f795d5afd3fe3eb"


def read_data(path):
    if path is None:
        with urlopen(SOURCE, timeout=20) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if sha256(data).hexdigest() != SOURCE_SHA256:
        raise ValueError("Workbook differs from the published source version used in this check.")
    print(f"publisher workbook SHA-256: {SOURCE_SHA256}")
    return load_workbook(BytesIO(data), read_only=True, data_only=True)["main text"]


def read_counts(rows, offset):
    counts = np.array([row[offset:offset + 4] for row in rows], dtype=int)
    totals = np.array([row[offset + 4] for row in rows], dtype=int)
    np.testing.assert_array_equal(counts.sum(axis=1), totals)
    return counts


def binomial_lower(successes, total, failure):
    return float(beta.ppf(failure, successes, total - successes + 1))


def compute_witnesses(sheet):
    rows = list(sheet.iter_rows(min_row=1, max_row=30, max_col=30, values_only=True))
    assert rows[0][0] == "Figure 2 a" and rows[4][0] == "Figure 2 b"
    assert rows[8][0] == "Figure 2 c"
    zz, xx = read_counts([rows[2], rows[6]], offset=2)
    scan_rows = rows[10:29]
    scan = read_counts(scan_rows, offset=2)
    phases = np.array([row[1] for row in scan_rows])
    assert len(set(phases)) == len(phases) == 19
    chosen = np.flatnonzero(np.isclose(phases, 0.2))
    assert len(chosen) == 1
    np.testing.assert_array_equal(scan[chosen[0]], xx)
    for label, counts, row in (("Z", zz, rows[2]), ("X", xx, rows[6])):
        conditional = (counts.reshape((2, 2))
                       / counts.reshape((2, 2)).sum(axis=1, keepdims=True))
        assert_allclose(conditional.ravel(), row[7:11], atol=1e-13)
        print(f"Fig. 2 {label} joint counts: {counts.tolist()} (total {counts.sum()})")
    print(f"Fig. 2 scan covers {len(phases)} phases and {scan.sum()} shots; 2b is the 0.2-rad row.")
    for label, row in (("4b", rows[18]), ("4c", rows[29])):
        classes, total = row[16:20], row[22]
        assert sum(classes) != total
        print(f"Fig. {label} listed totals differ: four classes={sum(classes)}, total cell={total}.")

    z_same = zz[0] + zz[3]
    x_same = xx[0] + xx[3]
    d = z_same / zz.sum()
    contrast = 2 * x_same / xx.sum() - 1
    fidelity = (d + contrast - 2 * sqrt(int(zz[1]) * int(zz[2])) / zz.sum()) / 2
    lower_z = binomial_lower(z_same, zz.sum(), 0.025)
    lower_x = binomial_lower(x_same, xx.sum(), 0.025 / len(phases))
    lower_fidelity = lower_z + lower_x - 1
    assert_allclose(fidelity, 0.8802976036323827, atol=1e-12)
    print(f"Fidelity lower estimate: {fidelity:.9f}")
    print(f"general separable ceiling (point): {2 * (1 - fidelity):.9f}")
    print(f"general separable ceiling (one-sided 95%): {2 * (1 - lower_fidelity):.9f}")

    # A pure Bell part plus a positive diagonal part fits the measured Z
    # probabilities and chosen X correlation exactly.
    coherent_diagonal = contrast * np.array([0.5, 0, 0, 0.5])
    other_diagonal = zz / zz.sum() - coherent_diagonal
    assert min(other_diagonal) >= 0
    assert_allclose(other_diagonal.sum(), 1 - contrast, atol=1e-13)

    upper_selection = 2 * (1 - binomial_lower(x_same, xx.sum(), 0.05 / len(phases)))
    print(f"H/V selection ceiling (point): {1 - contrast:.9f}")
    print(f"H/V selection ceiling (one-sided 95%): {upper_selection:.9f}")
    sample_leak = 2 * sqrt(0.01 * 0.99)
    print(f"H/V ceiling with 1% illustrative polarization leakage: "
          f"{upper_selection / (1 - sample_leak):.9f}")
    lower_port = min(
        binomial_lower(xx[0], xx[0] + xx[1], 0.05 / (2 * len(phases))),
        binomial_lower(xx[3], xx[2] + xx[3], 0.05 / (2 * len(phases))),
    )
    print(f"H/V ceiling allowing unknown relative port weights (95%): {2 * (1 - lower_port):.9f}")


def check_phase_control():
    x_ion = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    x_photon = np.array([[0, 1], [1, 0]])
    correlation = np.kron(x_ion, x_photon)
    projectors = [np.kron(np.eye(3), np.diag(outcome)) for outcome in ([1, 0], [0, 1])]
    nodes, weights = hermgauss(30)
    for variance, selected in ((0, 0), (0.08, 0.0), (0.32, 0.2), (0.5, 1.0)):
        ensemble = np.zeros((6, 6))
        for node, weight in zip(nodes, weights, strict=True):
            delta = sqrt(2 * variance) * node
            ket = np.array([1, 0, 0, cos(delta), 0, sin(delta)]) / sqrt(2)
            pure = np.outer(ket, ket)
            choice = sum(projector @ pure @ projector for projector in projectors)
            ensemble += weight / sqrt(np.pi) * ((1 - selected) * pure + selected * choice)
        population = 2 * ensemble[3, 3]
        coherence = np.trace(correlation @ ensemble)
        assert_allclose(population, (1 + exp(-2 * variance)) / 2, atol=1e-13)
        assert_allclose(coherence, (1 - selected) * exp(-variance / 2), atol=1e-13)
    print("Injected phase model matches explicit states with resolved ion leakage.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path, nargs="?", help="Use a saved copy of the source data.")
    arguments = parser.parse_args()
    compute_witnesses(read_data(arguments.workbook))
    check_phase_control()
    print("All Feng ion-photon emission checks passed.")
