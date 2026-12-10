"""Audit Bell outcomes under setting-dependent local completion deadlines."""

import argparse
import hashlib
import io
import itertools
from pathlib import Path
import urllib.request
import zipfile

import numpy as np
from scipy.optimize import brentq, linprog
from scipy.sparse import coo_matrix
from scipy.special import rel_entr


URL = (
    "https://www.research-collection.ethz.ch/server/api/core/"
    "bitstreams/88466bab-6aba-46e8-bd18-9a62c2c45ea5/content"
)
SHA256 = "2d39d1b6898480d3de0134e2d55ac3faee87af32c8db5bc6fdf6fa6997296909"
EVENTS = "ETH_repo_upload/main_dataset_all_events.txt"
SIGNS = np.array([[1, -1], [1, 1]])
PAIRS = tuple(itertools.product(range(2), repeat=2))
OUTPUTS = tuple(itertools.product((1, -1), repeat=2))
TABLES = tuple(itertools.product((1, -1, 0), repeat=4))


def minimum_late_fraction(probabilities):
    """Choose local partial tables and setting-dependent completions."""
    row_indices, column_indices, coefficients = [], [], []
    objective = [
        np.mean([table[x] == 0 or table[2 + y] == 0 for x, y in PAIRS])
        for table in TABLES
    ]

    def add(row, column, value):
        row_indices.append(row)
        column_indices.append(column)
        coefficients.append(value)

    targets_start = 4 * len(TABLES)
    for index, table in enumerate(TABLES):
        for setting_index, (x, y) in enumerate(PAIRS):
            constraint = 4 * index + setting_index
            add(constraint, index, -1)
            for output_index, (a, b) in enumerate(OUTPUTS):
                if table[x] in (0, a) and table[2 + y] in (0, b):
                    column = len(objective)
                    objective.append(0)
                    add(constraint, column, 1)
                    add(targets_start + 4 * setting_index + output_index, column, 1)
    matrix = coo_matrix(
        (coefficients, (row_indices, column_indices)),
        shape=(targets_start + 16, len(objective)),
    ).tocsr()
    target = np.r_[np.zeros(targets_start), probabilities.ravel()]
    result = linprog(objective, A_eq=matrix, b_eq=target, method="highs")
    if not result.success:
        raise RuntimeError(result.message)
    np.testing.assert_allclose(matrix @ result.x, target, atol=2e-8)
    return result.fun


def score(probabilities):
    products = np.array([a * b for a, b in OUTPUTS]).reshape(2, 2)
    return np.sum(SIGNS * (probabilities * products).sum(axis=(2, 3)))


def read_archive(payload):
    if hashlib.sha256(payload).hexdigest() != SHA256:
        raise ValueError("Unexpected ETH archive checksum")
    with zipfile.ZipFile(io.BytesIO(payload)) as archive, archive.open(EVENTS) as events:
        table = np.loadtxt(events, dtype=np.int8, delimiter=",", skiprows=3)
    if table.shape != (2**20, 4):
        raise ValueError("Unexpected ETH archive shape")
    x, a, y, b = table.T
    if not (np.isin([x, y], [0, 1]).all() and np.isin([a, b], [-1, 1]).all()):
        raise ValueError("Invalid setting or outcome")
    counts = np.bincount(8*x + 4*y + 2*(a == -1) + (b == -1), minlength=16)
    return counts.reshape(2, 2, 2, 2), np.count_nonzero(a*b == SIGNS[x, y])


def binomial_kl(observed, null):
    return rel_entr(observed, null) + rel_entr(1 - observed, 1 - null)


def finite_run_threshold(trials, setting_floor, alpha):
    null = 1 - setting_floor
    return brentq(
        lambda observed: trials * binomial_kl(observed, null) - np.log(1 / alpha),
        null,
        1,
    )


def check_synthetic():
    products = np.array([a * b for a, b in OUTPUTS]).reshape(2, 2)
    for visibility in np.linspace(0, 1, 25):
        probabilities = (1 + visibility * SIGNS[:, :, None, None] * products) / 4
        expected = max(0, visibility - 0.5)
        np.testing.assert_allclose(minimum_late_fraction(probabilities), expected, atol=1e-9)

    rng = np.random.default_rng(559)
    for _ in range(64):
        # Deterministic local completions maximize the early-only mgf; when
        # any entry is blank, grant wins for all of its affected settings.
        probabilities = rng.dirichlet(np.ones(4))
        setting_floor = probabilities.min()
        multiplier = np.exp(rng.uniform(0, 3))
        upper = (1 - setting_floor) * multiplier + setting_floor
        for table in TABLES:
            late = np.array([table[x] == 0 or table[y+2] == 0 for x, y in PAIRS])
            win = np.array([table[x] * table[y+2] == SIGNS[x, y] for x, y in PAIRS])
            adjusted_win = np.where(late, 0.5, win)
            assert probabilities @ multiplier**adjusted_win <= upper + 4e-14
    print("89 synthetic checks passed (partial-table optimum and memory-safe bound).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path, help="Use a local copy of the public ETH ZIP.")
    args = parser.parse_args()
    check_synthetic()
    if args.archive is None:
        request = urllib.request.Request(URL, headers={"User-Agent": "Bell-record-check/1.0"})
        with urllib.request.urlopen(request, timeout=35) as download:
            payload = download.read()
    else:
        payload = args.archive.read_bytes()

    counts, wins = read_archive(payload)
    trials = counts.sum()
    probabilities = counts / counts.sum(axis=(2, 3), keepdims=True)
    s = score(probabilities)
    optimum = minimum_late_fraction(probabilities)
    print(f"{trials:,} trials, {wins:,} wins, S={s:.9f}, threshold-LP late fraction {optimum:.9f}")
    print(f"Uniform-settings analytic late fraction at point CHSH {(s - 2) / 4:.9f}")
    for m in (0.25, (0.5-0.001)**2, (0.5-0.005)**2, (0.5-0.01)**2):
        threshold = finite_run_threshold(trials, m, 0.01)
        late = max(0, 2 * (wins/trials - threshold))
        print(f"m={m:.6f}, one-sided 99% lower bound {late:.9f}")


if __name__ == "__main__":
    main()
