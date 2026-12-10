"""Verify exact witnesses for the parity detector's archived Fig. 3 matrices."""

import argparse
import csv
from fractions import Fraction
import hashlib
import io
import zipfile


ARCHIVE_SHA256 = "4fbbc5eded5680a7456d17064fad3ef0eacfd3cab92eb25cb70104b19d64dc78"
MARGINS = ("0.0005", "0.005", "0.010")
# Each integer factor represents a Gram row scaled by 10000.
GRAMS = {
    "Fig3a.dat": (
        (
            (7, 5, -7, -6, -7, -2),
            (964, 1555, -4411, -3416, 9878, -1434),
            (-9953, 9878, 11410, -21698, -1555, 9897),
        ),
        (
            (-330, -329, -2115, -1420, 8188, 5231),
            (-362, 436, -1215, 2158, 5301, -8198),
            (7538, 6109, -8528, -6597, -1762, -1621),
            (-6553, 7898, 6574, -8616, 1328, -1675),
        ),
        (
            (0, 0, 0, -1703, -262, 9851),
            (360, 15, 2490, 29, -9726, -253),
            (-2087, -9687, 2603, 9543, 560, 1664),
            (9773, -2481, -10149, 2455, -2243, 365),
        ),
    ),
    "Fig3b.dat": (
        (
            (3625, 410, 3397, -681, -9262, -3748),
            (-9280, -240, 9392, -2550, -3759, 9264),
            (-857, -9989, 5870, 24739, -290, -377),
        ),
        (
            (6547, -1, 4, 49, -7464, -1184),
            (-802, 836, 31, 408, 875, -9928),
            (-7514, -310, 10000, -6, -6591, 31),
            (-166, 9960, -15, -24249, -280, -169),
        ),
        (
            (-6175, 0, 0, 0, 7847, 543),
            (341, -815, -7, -436, -423, 9983),
            (-7858, -66, 10000, -46, -6185, 7),
            (-9, -9967, 20, 22979, -20, 189),
        ),
    ),
}
UPPER = {"Fig3a.dat": ("0.0332", "0.0757", "0.1033"),
         "Fig3b.dat": ("0.0165", "0.0835", "0.1457")}

# Small symmetric changes to the real tables and feasible diagonal components.
# Both are in millionths. The changes preserve trace and stay inside rounding.
FEASIBLE = {
    "Fig3a.dat": (
        (
            (-302, -480, -480, 480, 480, -480),
            (-480, -300, 480, -480, 189, 480),
            (-480, 480, 480, -480, -480, 480),
            (480, -480, -480, 480, -36, -480),
            (480, 189, -480, -36, -264, -480),
            (-480, 480, 480, -480, -480, -94),
        ),
        (21678, 10080, 0, 0, 437, 114),
    ),
    "Fig3b.dat": (
        (
            (-368, 480, -480, 167, 480, -480),
            (480, -380, -480, -480, -61, -240),
            (-480, -480, 480, 480, -480, 480),
            (167, -480, 480, 480, 480, -480),
            (480, -61, -480, 480, -368, -340),
            (-480, -240, 480, -480, -340, 156),
        ),
        (2824, 10461, 0, 0, 2595, 46),
    ),
}


def read_table(archive, name):
    lines = archive.read(f"SourceData/{name}").decode("utf-8-sig").splitlines()
    rows = csv.reader(line for line in lines if line and not line.startswith("#"))
    return [[Fraction(x) for x in row] for row in rows]


def certified_upper(table, factor, margin):
    size = len(table)
    gram = [
        [Fraction(sum(row[i] * row[j] for row in factor), 100_000_000)
         for j in range(size)]
        for i in range(size)
    ]
    for i in range(size):
        gram[i][i] = max(gram[i][i], 1)
    center = sum(gram[i][j] * table[i][j] for i in range(size) for j in range(size))
    uncertainty = sum(abs(gram[i][j] - (i == j)) for i in range(size) for j in range(size))
    return center + margin * uncertainty


def require_positive_definite(matrix):
    """Use exact Schur complements to certify all the pivots are positive."""
    for index, row in enumerate(matrix):
        pivot = row[index]
        if pivot <= 0:
            raise ArithmeticError(f"Nonpositive Schur pivot at {index}")
        for i in range(index + 1, len(matrix)):
            for j in range(index + 1, len(matrix)):
                matrix[i][j] -= matrix[i][index] * row[j] / pivot


def check_table(name, table):
    size = len(table)
    if size != 6 or any(len(row) != size for row in table):
        raise ValueError(f"Unexpected shape for {name}")
    if table != [list(row) for row in zip(*table)] or sum(table[i][i] for i in range(size)) != 1:
        raise ValueError(f"Invalid symmetry or trace for {name}")

    change, diagonal = FEASIBLE[name]
    if sum(change[i][i] for i in range(size)) != 0 or min(diagonal) < 0:
        raise ArithmeticError("Invalid trace correction or diagonal component")
    if max(abs(delta) for row in change for delta in row) > 500:
        raise ArithmeticError("Feasible matrix exceeds the rounding allowance")
    residual = [
        [table[i][j] + Fraction(change[i][j] - (diagonal[i] if i == j else 0), 1_000_000)
         for j in range(size)]
        for i in range(size)
    ]
    if residual != [list(row) for row in zip(*residual)]:
        raise ArithmeticError("Non-symmetric residual")
    require_positive_definite(residual)
    print(f"{name}: feasible diagonal fraction {sum(diagonal) / 1_000_000:.6f}")

    for margin, factor, ceiling in zip(MARGINS, GRAMS[name], UPPER[name], strict=True):
        bound = certified_upper(table, factor, Fraction(margin))
        if not Fraction(sum(diagonal), 1_000_000) <= bound <= Fraction(ceiling):
            raise ArithmeticError(f"Invalid bound {bound} at uncertainty {margin}")
        print(f"  entry uncertainty {margin}: certified upper {float(bound) * 100:.6f}%")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="ETH Zurich SourceData.zip")
    args = parser.parse_args()

    with open(args.archive, "rb") as source:
        archived_bytes = source.read()
    if hashlib.sha256(archived_bytes).hexdigest() != ARCHIVE_SHA256:
        raise ValueError("Unexpected SHA-256 for the ETH source archive")

    with zipfile.ZipFile(io.BytesIO(archived_bytes)) as archive:
        for name in GRAMS:
            check_table(name, read_table(archive, name))
    print("Verified six rational upper certificates and two feasible decompositions")


if __name__ == "__main__":
    main()
