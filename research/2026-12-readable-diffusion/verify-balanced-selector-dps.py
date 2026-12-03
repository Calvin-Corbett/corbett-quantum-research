"""Verify the balanced selector's separability bound with integer arithmetic."""

from collections import defaultdict
from fractions import Fraction
from itertools import product
import json
from pathlib import Path
import sys


def group_indices(rows, key):
    groups = defaultdict(list)
    for index, row in enumerate(rows):
        groups[key(row)].append(index)
    return [indices for _, indices in sorted(groups.items())]


def extension_charge(row, transpose_site=None):
    a, b, c = row
    sa = -1 if transpose_site == 0 else 1
    sb = -1 if transpose_site == 1 else 1
    return (
        sa * (a >> 2) + sb * (b >> 2) + (c >> 2),
        sa * ((a >> 1) & 1) - sb * ((b >> 1) & 1) - ((c >> 1) & 1),
        sa * (a & 1) + sb * (b & 1) + (c & 1),
    )


def split_input(a):
    return tuple((a >> bit) & 1 for bit in (3, 2, 1, 0))


def input_and_output(index):
    a, b = divmod(index, 8)
    inp = 8 * (a >> 2) + 4 * (b >> 2) + 2 * ((a >> 1) & 1) + ((b >> 1) & 1)
    out = 2 * (a & 1) + (b & 1)
    return inp, out


def transposed_indices(i, j, mask):
    changed = (i ^ j) & mask
    return i ^ changed, j ^ changed


def positive_definite(matrix):
    """Check positive leading principal minors by fraction-free elimination."""
    work = [row.copy() for row in matrix]
    previous = 1
    for k in range(len(work)):
        pivot = work[k][k]
        if pivot <= 0:
            return False
        for i in range(k + 1, len(work)):
            for j in range(i, len(work)):
                z = work[i][j] * pivot - work[i][k] * work[k][j]
                value, remainder = divmod(z, previous)
                if remainder:
                    raise ValueError("Fraction-free elimination lost exactness")
                work[i][j] = work[j][i] = value
        previous = pivot
    return True


def unpack(values, count):
    if len(values) != count * (count + 1) // 2:
        raise ValueError("Unexpected certificate block length")
    if any(type(value) is not int for value in values):
        raise ValueError("Expected integer certificate entries")
    matrix = [[0] * count for _ in range(count)]
    entries = iter(values)
    for i in range(count):
        for j in range(i, count):
            matrix[i][j] = matrix[j][i] = next(entries)
    if not positive_definite(matrix):
        raise ValueError("Dual block is not positive definite")
    return matrix


def score_coeff(i, j):
    """Return (a,b) for the coefficient (a+b sqrt(3))/16."""
    inp_i, out_i = input_and_output(i)
    inp_j, out_j = input_and_output(j)
    bath_i, res_i = divmod(inp_i, 4)
    bath_j, res_j = divmod(inp_j, 4)
    if res_i not in (0, 3) or res_j not in (0, 3):
        return 0, 0
    same = res_i == res_j
    a, b = (3 if res_i == 0 else 1, 0) if same else (0, 1)
    if bath_i in (1, 2) and bath_j in (1, 2) and out_i in (1, 2) and out_j in (1, 2):
        return a, b
    if bath_i == bath_j == 0 and out_i == out_j:
        return -4 * a, -4 * b
    return 0, 0


def extension_indices(row):
    a, b, c = row
    first = 64 * a + 8 * b + c
    if b == c:
        return (first,)
    return first, 64 * a + 8 * c + b


def verify(path):
    certificate = json.loads(path.read_text(encoding="utf-8"))
    scale = certificate["scale"]
    root_lo, root_hi = certificate["sqrt3_interval"]
    if type(scale) is not int or not 0 < root_lo < root_hi:
        raise ValueError("Invalid certificate scale")
    if not root_lo**2 < 3 * scale**2 < root_hi**2:
        raise ValueError("Invalid rational interval for sqrt(3)")
    data = iter(certificate["upper_triangles"])

    full = list(product(range(8), repeat=3))
    symmetric = [row for row in full if row[1] <= row[2]]
    extension = defaultdict(int)
    for site, mask in ((0, 448), (1, 56)):
        groups = group_indices(full, lambda row: extension_charge(row, site))
        for group in groups:
            matrix = unpack(next(data), len(group))
            for a, i in enumerate(group):
                for b, j in enumerate(group):
                    extension[transposed_indices(i, j, mask)] += matrix[a][b]

    inputs = [split_input(index) for index in range(16)]
    caps = defaultdict(int)
    cap_trace = 0
    for transposed in (False, True):
        sign = -1 if transposed else 1
        groups = group_indices(inputs, lambda t: (t[0] + sign*t[1], t[2] - sign*t[3]))
        for group in groups:
            matrix = unpack(next(data), len(group))
            cap_trace += sum(matrix[i][i] for i in range(len(group)))
            for a, i in enumerate(group):
                for b, j in enumerate(group):
                    mask = 5 if transposed else 0
                    caps[transposed_indices(i, j, mask)] += matrix[a][b]
    if next(data, None) is not None:
        raise ValueError("Unused certificate blocks")

    def choinumerator(i, j):
        value = 16 * extension.get((i, j), 0)
        if i % 8 != j % 8:
            return value, 0
        i, j = i // 8, j // 8
        inp_i, out_i = input_and_output(i)
        inp_j, out_j = input_and_output(j)
        if out_i == out_j:
            value -= 16 * caps.get((inp_i, inp_j), 0)
        a, b = score_coeff(i, j)
        return value + scale * a, b

    residual_bound = certificate["residual_bound"]
    for group in group_indices(symmetric, extension_charge):
        matrix = []
        root_error = 0
        for i in group:
            row = []
            error_sum = 0
            for j in group:
                a = b = 0
                for left in extension_indices(symmetric[i]):
                    for right in extension_indices(symmetric[j]):
                        aa, bb = choinumerator(left, right)
                        a += aa
                        b += bb
                row.append(-(a + b*root_lo))
                error_sum += abs(b) * (root_hi-root_lo)
            matrix.append(row)
            root_error = max(root_error, error_sum)
        for i, row in enumerate(matrix):
            row[i] += residual_bound - root_error
        if not positive_definite(matrix):
            raise ValueError("Residual matrix exceeds the certificate bound")

    # Residual eigenvalue <= residual_bound / (16*scale), and Tr(X) <= 16.
    upper = Fraction(scale + cap_trace + residual_bound, 2 * scale)
    if upper > Fraction(199973, 200000):
        raise ValueError(f"Upper bound {upper} = {float(upper)}")
    print("Positive-definite dual blocks verified")
    print("Cap trace:", Fraction(cap_trace, scale))
    print("Residual eigenvalue bound:", Fraction(residual_bound, 16 * scale))
    print(f"Score <= {upper} ({float(upper):.12f})")
    return upper


if __name__ == "__main__":
    certificate_path = (
        Path(sys.argv[1]) if len(sys.argv) > 1
        else Path(__file__).with_name("selector-balanced-dps-certificate.json")
    )
    verify(certificate_path)

