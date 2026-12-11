"""Verify the phase-scan bound on early records of photon direction."""

import argparse
import csv
from hashlib import sha256
from math import pi, sqrt
from pathlib import Path
from statistics import mean
from zipfile import ZipFile

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2


ARCHIVE_HASH = "be63d56aade63e3e990f6348e7c118fe5022d3775b87044829bb47dbbfd6344d"
ROOT = "CPA_data_and_codes"
CHANNELS = (2, 3, 4)


def check_counts(archive):
    for configuration, calibration, expected_low, expected_total in (
        (1, "pi_phase_shift_bs", (248, 111, 323), (67818, 80428, 149545)),
        (2, "equal_magnitude_bs", (247, 162, 323), (71256, 83151, 156699)),
    ):
        folder = f"{ROOT}/normalization/Single_photon_state_experiment_normalization files/{calibration}"
        relative_efficiency = []
        for channel in CHANNELS:
            path = f"{folder}/detector_ch{channel}_norm.txt"
            rows = csv.DictReader(archive.read(path).decode().splitlines(), delimiter="	")
            relative_efficiency.append(mean(float(row[f"Ch{channel}&Ch7"]) for row in rows))
        scale = max(relative_efficiency) / np.array(relative_efficiency)

        path = f"{ROOT}/data/single_photon/dataset_single_photon_type{configuration}.csv"
        lines = archive.read(path).decode().splitlines()
        rows = csv.DictReader(line for line in lines if line and not line.startswith("#"))
        half_absorption = [row for row in rows if abs(float(row["|A|²"]) - 0.5) < 1e-8]
        phases = np.array([pi * float(row["input_state_phase"]) for row in half_absorption])
        counts = np.array([
            [int(row[f"Ch{channel}&Ch7"]) for channel in CHANNELS]
            for row in half_absorption
        ])

        dark_third = abs(np.angle(np.exp(1j * phases))) < pi / 12
        dark_signal = abs(np.angle(np.exp(1j * (phases - pi)))) < pi / 12
        assert len(phases) == 62 and dark_third.sum() == dark_signal.sum() == 6
        low = np.array([*counts[dark_signal, :2].sum(axis=0), counts[dark_third, 2].sum()])
        total = counts.sum(axis=0)
        assert tuple(low) == expected_low and tuple(total) == expected_total

        bound = (low @ scale / 6) / (total @ scale / 62)
        tail = 0.05 / 6
        low_upper = chi2.ppf(1 - tail, 2 * (low + 1)) / 2
        total_lower = chi2.ppf(tail, 2 * total) / 2
        confidence_bound = (low_upper @ scale / 6) / (total_lower @ scale / 62)
        assert (0.024 < bound < 0.025) and (0.028 < confidence_bound < 0.030)

        corrected = counts * scale
        corrected = corrected / corrected.sum(axis=1, keepdims=True)
        output_normalized = corrected[dark_signal, :2].sum(axis=1).mean()
        output_normalized += corrected[dark_third, 2].mean()
        print(
            f"Type {configuration}: dark counts {tuple(int(value) for value in low)}, "
            f"total {total.sum():,}, bound {bound:.3%}, count-only upper {confidence_bound:.3%}, "
            f"normalized-output comparison {output_normalized:.3%}"
        )


def check_effects():
    rng = np.random.default_rng(20261211)
    for _ in range(100):
        a, b = rng.uniform(0.01, 0.5, 2)
        cross = rng.uniform(0.01, 1) * sqrt(a * b)
        smaller = min(a, b, cross)
        remaining = smaller + cross**2 / smaller
        max_directional = (a + b - remaining) / 2

        fitted = minimize_scalar(
            lambda first_diagonal: first_diagonal + cross**2 / first_diagonal,
            bounds=(cross**2 / b, a),
            method="bounded",
            options={"xatol": 1e-14},
        )
        np.testing.assert_allclose(max_directional, (a + b - fitted.fun) / 2, atol=1e-8)

    # Ideal direction record cannot contribute to any of the three output effects.
    bright = np.array([1, 1]) / sqrt(2)
    dark = np.array([1, -1]) / sqrt(2)
    ancilla = np.outer(bright, bright)
    signal = np.outer(dark, dark) / 2
    np.testing.assert_allclose(ancilla + 2 * signal, np.eye(2), atol=1e-14)
    np.testing.assert_allclose([dark @ ancilla @ dark, bright @ signal @ bright], 0, atol=1e-14)
    print("Checked 100 diagonal-effect bounds and the ideal dark ports")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zenodo_zip", type=Path)
    args = parser.parse_args()
    assert sha256(args.zenodo_zip.read_bytes()).hexdigest() == ARCHIVE_HASH
    with ZipFile(args.zenodo_zip) as dataset:
        check_counts(dataset)
    check_effects()
