"""Reanalyze archived Sagnac port clicks and check the switched Pauli model."""

import argparse
import hashlib
import io
import itertools
import math
from pathlib import Path
import tarfile

import h5py
import numpy as np


ARCHIVE_SHA256 = "caf46e50e017396210db7ebfc9dd9375f58364bb620da3263bf65be44a4599b5"
FILES = {
    "datastore_H.h5": "e9e3bb88452105ad550ac3cfe021451149ec607d12969e27fe06e1a9ff22ad80",
    "datastore_P.h5": "fc51b6ed03eaec6b62f9ce3fb8da8ae0521cbdf18c8e44c1c955737dae226f38",
}
DIRECTIONS = (
    (0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0),
    (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
)


def promised_pair(i, j):
    if i == 0 or j == 0 or i == j:
        return 1
    dot = sum(x * y for x, y in zip(DIRECTIONS[i], DIRECTIONS[j]))
    return -1 if dot == 0 else 0


def read_counts(archive, name):
    entry = archive.extractfile(name)
    if entry is None:
        raise ValueError(f"Missing numeric table {name}")
    data = entry.read()
    if hashlib.sha256(data).hexdigest() != FILES[name]:
        raise ValueError(f"Unexpected digest for {name}")

    with h5py.File(io.BytesIO(data), "r") as source:
        columns = {}
        group = source["df"]
        for block in (0, 1):
            labels = group[f"block{block}_items"][:]
            values = group[f"block{block}_values"][:].T
            for label, column in zip(labels, values, strict=True):
                columns[label.decode("ascii")] = column
    return columns


def analyze_counts(path):
    data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Unexpected digest for the Zenodo source archive")

    expected_pairs = {
        (i, j) for i in range(10) for j in range(10) if promised_pair(i, j)
    }
    totals = []
    odds = []
    wins_by_run = []
    negative_after_subtraction = 0
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for name in FILES:
            rows = read_counts(archive, name)
            plus = rows["cc_h_com"] + rows["cc_v_com"]
            minus = rows["cc_h_acom"] + rows["cc_v_acom"]
            plus_dark = rows["cc_h_com_dark"] + rows["cc_v_com_dark"]
            minus_dark = rows["cc_h_acom_dark"] + rows["cc_v_acom_dark"]
            negative_after_subtraction += int(np.sum(plus < plus_dark) + np.sum(minus < minus_dark))
            np.testing.assert_array_equal(rows["triggers_com"], rows["triggers_acom"])

            for run in sorted(set(rows["run"])):
                mask = rows["run"] == run
                actual_pairs = list(zip(rows["i"][mask], rows["j"][mask], strict=True))
                if len(actual_pairs) != 52 or set(actual_pairs) != expected_pairs:
                    raise ValueError(f"Unexpected pair keys in {name} run {run}")

                commuting = np.array([promised_pair(i, j) == 1 for i, j in actual_pairs])
                if commuting.sum() != 28:
                    raise ValueError("Expected 28 commuting and 24 anticommuting settings")
                r_plus = plus[mask] / rows["triggers_com"][mask]
                r_minus = minus[mask] / rows["triggers_acom"][mask]
                ratio = -np.polyfit(r_plus, r_minus, 1)[0]
                corrected_minus = r_minus / ratio
                win = np.where(commuting, r_plus, corrected_minus) / (r_plus + corrected_minus)
                totals.extend(win)
                wins_by_run.append(float(np.mean(win)))

                minus_over_plus_anti = np.mean(r_minus[~commuting]) / np.mean(r_plus[~commuting])
                minus_over_plus_comm = np.mean(r_minus[commuting]) / np.mean(r_plus[commuting])
                cross_odds = minus_over_plus_anti / minus_over_plus_comm
                odds.append(cross_odds)
                print(f"{name} run {run}: win {np.mean(win):.8f}, "
                      f"relative efficiency {ratio:.5f}, odds {cross_odds:.2f}")

    observed = float(np.mean(totals))
    np.testing.assert_equal(len(totals), 312)
    np.testing.assert_allclose(observed, 0.9963907411422329, rtol=0, atol=1e-12)
    np.testing.assert_allclose(min(totals), 0.9894508909272798, rtol=0, atol=1e-12)
    bounds = sorted(2 * (1 - win) for win in wins_by_run)
    avg_bound = 2 * (1 - observed)
    exposure = -math.log(2 * observed - 1)
    common = sorted(2 / (1 + math.sqrt(item)) for item in odds)
    variable_efficiency = 2 / (1 + math.sqrt(min(odds) / 2))

    print(f"Overall mean and minimum: {observed:.8f}, {min(totals):.8f}")
    print(f"Mean prior-order bound: {avg_bound * 100:.6f}%")
    print(f"Per-run point-estimate bound range: {bounds[0] * 100:.6f}% to {bounds[-1] * 100:.6f}%")
    print(f"Common fraction bound range from odds: {common[0] * 100:.6f}% to {common[-1] * 100:.6f}%")
    print(f"Worst odds bound with a factor-two efficiency change: {variable_efficiency * 100:.6f}%")
    print(f"Integrated order-selection hazard bound: {exposure:.8f}")
    print(f"Negative coincidence entries if dark columns are subtracted: {negative_after_subtraction}")


def check_pauli_model():
    identity = np.eye(2, dtype=complex)
    x = np.array([[0, 1], [1, 0]], dtype=complex)
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1]).astype(complex)
    for overlap in (0, 0.17, 0.50, 0.79, 0.979, 1):
        probability = 0.0
        fidelity_mass = 0.0
        for a, b in itertools.product((identity, x), (identity, z)):
            forward, reverse = a @ b, b @ a
            # The factor 1/4 includes the prepared control and the Pauli pair weight.
            ops = ((forward - overlap * reverse) / 4,
                   -math.sqrt(1 - overlap**2) * reverse / 4)
            probability += sum(np.trace(k.conj().T @ k).real / 2 for k in ops)
            fidelity_mass += sum(abs(np.trace(y @ k))**2 / 4 for k in ops)

        np.testing.assert_allclose(probability, (2 - overlap) / 4, atol=1e-12)
        np.testing.assert_allclose(fidelity_mass / probability,
                                   (1 + overlap) / (4 - 2 * overlap), atol=1e-12)
        average_fidelity = (1 + 2 * fidelity_mass / probability) / 3
        np.testing.assert_allclose(average_fidelity, 1 / (2 - overlap), atol=1e-12)

    print(f"Published visibility 0.979 gives model mean gate fidelity {1 / (2 - 0.979):.6f}")
    print(f"Reconstructed coherent information 0.812 gives separable bound {1 - 0.812:.3f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, help="archived Archiv.tar.gz from Zenodo record 8171117")
    args = parser.parse_args()
    analyze_counts(args.archive)
    check_pauli_model()


if __name__ == "__main__":
    main()
