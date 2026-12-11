"""Check the acceptance bound and optionally reproduce the archived spin contrasts."""

import argparse
import hashlib
import math
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import linprog


ARCHIVE_SHA256 = "42dbb97afaf88bc374dd123345f0ddaf300f81252038df41556730002554f494"


def selection_upper(a, b, invalid, acceptance, witness_mass):
    selected_budget = (acceptance - witness_mass) / a
    return min(
        1 - witness_mass,
        invalid + selected_budget,
        1 - (witness_mass - (1 - b) * invalid) / b,
        b - witness_mass + (1 - b) * (invalid + selected_budget),
    )


def optimize_selection(a, b, invalid, acceptance, witness_mass):
    # Source masses first, then their accepted masses in the same order.
    # The order is valid selected, invalid selected, valid unselected,
    # invalid unselected.
    rows = []
    for index, (floor, ceiling) in enumerate(((a, b), (0, 1), (a, b), (0, 1))):
        lower = np.zeros(8)
        lower[index], lower[4 + index] = floor, -1
        upper = np.zeros(8)
        upper[index], upper[4 + index] = -ceiling, 1
        rows.extend((lower, upper))
    rows.extend((
        [0, 1, 0, 1, 0, 0, 0, 0],
        [0, 0, 0, 0, 0, 0, -1, -1],
    ))
    result = linprog(
        [-1, -1, 0, 0, 0, 0, 0, 0],
        A_ub=rows,
        b_ub=[0] * 8 + [invalid, -witness_mass],
        A_eq=[[1, 1, 1, 1, 0, 0, 0, 0], [0, 0, 0, 0, 1, 1, 1, 1]],
        b_eq=[1, acceptance],
        method="highs",
    )
    assert result.success, result.message
    return -result.fun


def check_bound():
    rng = np.random.default_rng(20261211)
    examples = [
        (0.15, 0.25, 0.10, 0.20, 0.11),
        (0.05, 0.05, 0, 0.05, 0.05 * 0.54),
        (0.40, 0.40, 0, 0.40, 0),
        (0.40, 0.40, 0, 0.40, 0.40),
    ]
    for _ in range(512):
        a, b = sorted(rng.uniform(0.005, 0.995, 2))
        invalid = rng.uniform(0, 1)
        acceptance = rng.uniform(a * (1 - invalid), b + (1 - b) * invalid)
        witness_mass = rng.uniform(0, acceptance)
        examples.append((a, b, invalid, acceptance, witness_mass))
    for example in examples:
        actual = selection_upper(*example)
        expected = optimize_selection(*example)
        assert math.isclose(actual, expected, abs_tol=1e-9), (example, actual, expected)
    assert math.isclose(selection_upper(*examples[0]), 0.665)
    assert math.isclose(selection_upper(*examples[1]), 0.46)
    print(f"Sharp bound agrees with {len(examples)} independent linear programs.")


def check_receiver():
    eta = 0.64
    plus = np.array([1, 1]) / math.sqrt(2)
    minus = np.array([1, -1]) / math.sqrt(2)
    single_port = (eta / 2) * np.outer(plus, plus)
    both_ports = single_port + (eta / 2) * np.outer(minus, minus)
    assert np.allclose(np.diag(single_port), [eta / 4, eta / 4])
    assert np.allclose(np.linalg.eigvalsh(single_port), [0, eta / 2])
    assert np.allclose(both_ports, (eta / 2) * np.eye(2))
    print("Matched time-bin counts permit zero acceptance for a coherent input.")


def read_setting(archive, setting):
    prefix = f"doi_data/{setting}/{setting}"
    with archive.open(f"{prefix}_Spin_RO_results.csv") as file:
        outcomes = np.loadtxt(file, delimiter=",", usecols=0)
    with archive.open(f"{prefix}_SSRO_fidelity.csv") as file:
        fidelity_zero, _, fidelity_one, _ = np.loadtxt(file, delimiter=",")
    assert np.all(np.isin(outcomes, (0, 1)))
    count_zero = np.count_nonzero(outcomes == 0)
    return count_zero, len(outcomes), fidelity_zero + fidelity_one - 1


def check_archive(path):
    with path.open("rb") as file:
        assert hashlib.file_digest(file, "sha256").hexdigest() == ARCHIVE_SHA256
    with ZipFile(path) as archive:
        for basis, expected in (
            ("X", (156, 233, 239, 562)),
            ("Y", (201, 548, 169, 252)),
        ):
            spin_zero, total, slope = read_setting(archive, basis * 2)
            flip_zero, flip_total, flip_slope = read_setting(archive, "min" + basis * 2)
            assert (spin_zero, total, flip_zero, flip_total) == expected
            assert slope == flip_slope and math.isclose(slope, 0.9352)
            raw = abs(spin_zero / total - flip_zero / flip_total)
            contrast = raw / slope
            error = math.sqrt(0.5 * math.log(40) * (1 / total + 1 / flip_total)) / slope
            upper = 1 - max(0, contrast - error)
            print(
                f"{basis}: {spin_zero}/{total} and {flip_zero}/{flip_total}, "
                f"raw={raw:.6f}, corrected={contrast:.6f}, "
                f"selected central <= {1 - contrast:.6f}, counting-only 95% <= {upper:.6f}"
            )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?")
    args = parser.parse_args()
    check_bound()
    check_receiver()
    if args.archive:
        check_archive(args.archive)
