"""Audit recorded antimony transitions and test the spin-rotation moment bound."""

import argparse
from hashlib import sha256
import json
from math import comb
from pathlib import Path
import re

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.optimize import brentq, minimize, minimize_scalar


NOTEBOOK_HASH = "29ca8245ebe27b6847d84b24ee956ff1eb43b22d9411eff361e9e01a1f85e017"
SAVED_MATRIX_HASH = "1afb3af281e13c477f1b8c33864e758367a4bb831eecb4671cf6cf721f3ae7b7"
COUNTS = np.array(
    [
        [59170, 36, 37, 0, 0, 1, 0, 0],
        [31, 66341, 44, 78, 1, 0, 0, 0],
        [40, 49, 64161, 47, 119, 0, 1, 0],
        [0, 75, 51, 58448, 62, 81, 1, 1],
        [2, 0, 124, 53, 70820, 55, 70, 1],
        [0, 1, 3, 85, 60, 58364, 56, 40],
        [1, 0, 0, 0, 76, 55, 56685, 43],
        [0, 0, 1, 1, 0, 40, 48, 59449],
    ]
)


def audit_archive(notebook, saved_matrix):
    if notebook:
        assert sha256(notebook.read_bytes()).hexdigest() == NOTEBOOK_HASH
        cells = json.loads(notebook.read_bytes())["cells"]
        source = "".join(cells[7]["outputs"][0]["text"])
        recorded = np.array([float(x) for x in re.findall(r"\d+\.\d+e[+\-]\d+", source)])
        assert_allclose(recorded.reshape(8, 8), COUNTS, atol=0, rtol=0)
    if saved_matrix:
        assert sha256(saved_matrix.read_bytes()).hexdigest() == SAVED_MATRIX_HASH
        # The archived display divides by the total of the final-label index.
        assert_allclose(np.load(saved_matrix), 100 * COUNTS / COUNTS.sum(axis=1), atol=1e-8)


def lower_three_step_probability(one, two):
    return (5 / 9) * two**2 / one


def print_extremal_witnesses():
    observed_rows = (COUNTS[0], COUNTS[-1, ::-1], COUNTS[0] + COUNTS[-1, ::-1])
    for counts in observed_rows:
        one, two, three = counts[1:4] / counts.sum()
        minimum_three = lower_three_step_probability(one, two)
        tolerance = brentq(
            lambda delta: lower_three_step_probability(one + delta, two - delta) - three - delta,
            0,
            two,
        )
        print(
            f"{counts.sum()} exterior transitions, counts 1/2/3={tuple(int(x) for x in counts[1:4])}, "
            f"rotation-implied three-step mean >= {counts.sum()*minimum_three:.5f}, "
            f"entry allowance to close gap={tolerance:.8f}"
        )


def verify_moment_bound():
    rng = np.random.default_rng(413)
    for _ in range(128):
        p = rng.uniform(0, 1, 10)
        w = rng.random(10)
        w /= w.sum()
        entries = [comb(7, k) * (w @ (p**k * (1-p)**(7-k))) for k in (1, 2, 3)]
        assert entries[2] >= lower_three_step_probability(*entries[:2]) - 1e-14
    p = 0.25
    point = [0.003 * comb(7, k) * p**k * (1 - p)**(7-k) for k in (1, 2, 3)]
    assert_allclose(point[2], lower_three_step_probability(*point[:2]), atol=1e-15)


def fit_local_jump_channels():
    n = 7
    dipole = np.zeros((8, 8))
    quadrupole = np.zeros((8, 8))
    for k in range(n):
        dipole[k, k+1] = dipole[k+1, k] = (n-k) * (k+1)
    for k in range(n-1):
        quadrupole[k, k+2] = quadrupole[k+2, k] = (n-k) * (n-k-1) * (k+1) * (k+2)
    for generator in (dipole, quadrupole):
        np.fill_diagonal(generator, -generator.sum(axis=1))

    def predicted(a, b):
        return expm(1e-5 * (a * dipole + b * quadrupole))

    def likelihood(a, b):
        return -np.sum(COUNTS * np.log(np.maximum(predicted(a, b), 1e-300)))

    mixed = minimize(
        lambda xy: likelihood(*xy), [5, 0.7], method="Nelder-Mead",
        options={"xatol": 1e-8, "fatol": 1e-7},
    )
    nearest_only = minimize_scalar(lambda x: likelihood(x, 0), bounds=(0.05, 200), method="bounded")
    assert mixed.success and nearest_only.success
    distance = np.abs(np.arange(8)[:, None] - np.arange(8))
    exposure = COUNTS.sum(axis=1)[:, None]
    expected = predicted(*mixed.x) * exposure
    nearest_expected = predicted(nearest_only.x, 0) * exposure
    print(f"effective dipole and quadrupole rates per interval: {mixed.x * 1e-5}")
    print("absolute step: observed, mixed model, nearest-only model")
    for k in range(1, 5):
        match = distance == k
        print(k, COUNTS[match].sum(), expected[match].sum(), nearest_expected[match].sum())


def check_dwell_model():
    rng = np.random.default_rng(807)
    for _ in range(30):
        detuning, coupling, rate = rng.uniform(0.4, 3, size=3)
        omega = np.hypot(detuning / 2, coupling)
        p_flip = lambda t: (coupling / omega)**2 * np.sin(omega * t)**2
        actual = quad(lambda t: rate * np.exp(-rate * t) * p_flip(t), 0, np.inf)[0]
        predicted = 2 * coupling**2 / (rate**2 + 4 * omega**2)
        assert_allclose(actual, predicted, atol=1e-9)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--notebook", type=Path, help="optional source fig2.ipynb")
    parser.add_argument("--saved-matrix", type=Path, help="optional transition_matrix_meas.npy")
    args = parser.parse_args()
    audit_archive(args.notebook, args.saved_matrix)
    print(f"archived ordered transitions: {COUNTS.sum()}")
    displayed_row_totals = np.sum(100 * COUNTS / COUNTS.sum(axis=1), axis=1)
    print(
        f"saved matrix row totals range: {displayed_row_totals.min():.8f}.."
        f"{displayed_row_totals.max():.8f}%"
    )
    print_extremal_witnesses()
    verify_moment_bound()
    fit_local_jump_channels()
    check_dwell_model()
    print("128 rotation mixtures and 30 random-dwell integrals checked")


if __name__ == "__main__":
    main()
