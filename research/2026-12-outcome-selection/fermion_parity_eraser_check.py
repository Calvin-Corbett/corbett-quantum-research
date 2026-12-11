"""Check a matter parity eraser and audit archived parity transition matrices."""

import argparse
import hashlib
import io
import itertools
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.linalg import expm


ARCHIVE_SHA256 = "232b4b9ad25d07e03e78c6657771c350dc553f7c495df93512c3d02b9589221d"


def parity_measurement(phase, coherence):
    tag = np.array([[0.5, coherence / 2], [coherence.conjugate() / 2, 0.5]])
    rotation = np.diag([1, np.exp(-1j * phase)])
    bright = np.array([1, 1]) / np.sqrt(2)
    return (bright @ rotation @ tag @ rotation.conj().T @ bright).real


def check_eraser():
    coherence = 0.31 + 0.42j
    for phase in (0, np.pi / 2, np.pi / 3):
        measured = parity_measurement(phase, coherence)
        flipped = parity_measurement(phase + np.pi, coherence)
        assert np.isclose(measured - flipped, (np.exp(1j * phase) * coherence).real)
        assert np.isclose(parity_measurement(phase, 0j), 0.5)
    print("The phase intervention detects coherent matter tags and cancels for diagonal tags.")


def check_hidden_clock():
    rate = 1.25
    clock = rate * (np.roll(np.eye(4), 1, axis=0) - np.eye(4))
    labels = np.array([1, 1, -1, -1])
    for time in (0, 1, np.pi / rate, 4):
        difference = labels @ expm(time * clock) @ labels / 4
        assert np.isclose(difference, np.exp(-rate * time) * np.cos(rate * time))
    print("A classical four-state hidden cycle reproduces an alternating visible contrast.")


def sign_change_radius(matrix):
    # On the zero-sum subspace, the unit l1 ball is the convex hull of
    # (e_i - e_j)/2. A perturbed stochastic matrix must cross a singular one.
    inverse = np.linalg.inv(matrix)
    max_difference = max(
        np.linalg.norm(inverse[:, left] - inverse[:, right], ord=1)
        for left, right in itertools.combinations(range(matrix.shape[1]), 2)
    )
    return 1 / max_difference


def read_archive(path):
    import h5py

    with path.open("rb") as stream:
        assert hashlib.file_digest(stream, "sha256").hexdigest() == ARCHIVE_SHA256
    with ZipFile(path) as archive:
        for label, tag in (("even", ""), ("odd", "_odd")):
            name = f"datasets_figures/oscillations_qdc_main{tag}.nc"
            with h5py.File(io.BytesIO(archive.read(name)), "r") as data:
                summarize_cut(data, label, tag)


def summarize_cut(data, label, tag):
    voltage = data["pulse_amplitude_presto_vP4"][()]
    time = data["pulse_duration_all"][()] * 1e9
    matches = np.flatnonzero(np.isclose(voltage, 9.8e-3, rtol=0, atol=1e-10))
    assert matches.size == 1
    row = matches.item()
    labels = ("0", "1", "leakage")
    matrices = np.array([
        [data[f"p_{result}_cond_{initial}{tag}"][row] for initial in labels]
        for result in labels
    ]).transpose(2, 0, 1)
    assert np.allclose(matrices.sum(axis=1), 1)
    determinants = np.linalg.det(matrices)
    selected = [np.argmin(determinants), np.argmax(determinants)]
    expected_indices = [2, 13] if label == "even" else [5, 15]
    assert selected == expected_indices
    for point in selected:
        matrix = matrices[point]
        # The initial frequencies and transition probabilities reconstruct
        # integer counts over 1,999 adjacent pairs of readouts.
        initial = np.array([data[f"p_initial_{item}{tag}"][row, point] for item in labels])
        counts = np.rint(1999 * initial * matrix).astype(int)
        assert counts.sum() == 1999
        assert np.allclose(counts / counts.sum(axis=0), matrix)
        assert np.allclose(counts.sum(axis=0) / 1999, initial)
        radius = sign_change_radius(matrix)
        print(
            f"{label} {time[point]:.4f} ns: det={determinants[point]:+.6f}, "
            f"per-column TV necessary for zero determinant >= {radius:.6f}"
        )
        print(f"  counts (final rows, initial columns): {counts.tolist()}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    args = parser.parse_args()
    check_eraser()
    check_hidden_clock()
    if args.archive:
        read_archive(args.archive)
