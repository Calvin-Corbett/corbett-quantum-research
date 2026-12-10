"""Recompute the detector-count witness from the Yale dual-rail archive."""
import argparse
import csv
import hashlib
import io
import math
from itertools import product
from pathlib import Path
from zipfile import ZipFile


ARCHIVE_SHA = "8db925e7b291280f5a3fe7b51c5da5d5ed6861583a3eba9c73438997a6dc9a0d"
PATH = "2q_gate_paper_data/qst/"
ANALYSIS_AXIS = {
    "I": ("Z", 1),
    "X": ("Z", -1),
    "x": ("Y", 1),
    "m": ("Y", -1),
    "y": ("X", -1),
    "n": ("X", 1),
}
OUTCOMES = tuple(map("".join, product("01*", repeat=2)))
STABILIZER_SIGN = {"XX": 1, "YZ": -1, "ZY": -1}


def records(archive, name):
    source = archive.read(PATH + name).decode("utf-8-sig")
    return list(csv.DictReader(io.StringIO(source)))


def measure(row):
    """Pool the four signed settings for each of the three stabilizers."""
    acceptance = []
    accumulator = {key: [0, 0, 0] for key in STABILIZER_SIGN}
    for first, second in product(ANALYSIS_AXIS, repeat=2):
        setting = first + second
        counts = {word: int(row[f"{setting}.{word}"]) for word in OUTCOMES}
        total = sum(counts.values())
        same = counts["00"] + counts["11"]
        different = counts["01"] + counts["10"]
        accepted = same + different
        assert total == 30_000 and 0 < accepted <= total
        acceptance.append(accepted / total)
        left, left_sign = ANALYSIS_AXIS[first]
        right, right_sign = ANALYSIS_AXIS[second]
        label = left + right
        if label in accumulator:
            entry = accumulator[label]
            sign = left_sign * right_sign * STABILIZER_SIGN[label]
            entry[0] += same if sign == 1 else different
            entry[1] += accepted
            entry[2] += total
    return accumulator, acceptance


def binary_divergence(observed, candidate):
    first = observed * math.log(observed / candidate) if observed else 0.0
    second = (
        (1.0 - observed) * math.log((1.0 - observed) / (1.0 - candidate))
        if observed < 1.0 else 0.0
    )
    return first + second


def lower_success_probability(successes, count, alpha):
    """One-sided Chernoff-KL bound, also valid for independent unequal means."""
    observed = successes / count
    if successes == 0:
        return 0.0
    left, right = 0.0, observed
    threshold = -math.log(alpha) / count
    for _ in range(75):
        candidate = (left + right) / 2.0
        if binary_divergence(observed, candidate) > threshold:
            left = candidate
        else:
            right = candidate
    return (left + right) / 2.0


def event_rate(fraction, repeats):
    """Invert a constant conditional hazard over a sequence of gate endpoints."""
    return -math.expm1(math.log1p(-fraction) / repeats)


def check_sharp_bounds():
    """Verify the signed-response table for explicit collapsed pure states."""
    pauli_x = ((0, 1), (1, 0))
    pauli_y = ((0, -1j), (1j, 0))
    pauli_z = ((1, 0), (0, -1))

    def expectation(vector, operator):
        return sum(
            vector[i].conjugate() * operator[i][j] * vector[j]
            for i, j in product(range(2), repeat=2)
        ).real

    for bit, phase in product(range(2), [0.0, 0.3, math.pi / 2, math.pi, 4.4]):
        fixed = (complex(1 - bit), complex(bit))
        free = (1 / math.sqrt(2), complex(math.cos(phase), math.sin(phase)) / math.sqrt(2))
        for first, second, killed in (
            (fixed, free, 1), (free, fixed, 2), (fixed, fixed, 3),
        ):
            c_xx = expectation(first, pauli_x) * expectation(second, pauli_x)
            c_yz = -expectation(first, pauli_y) * expectation(second, pauli_z)
            c_zy = -expectation(first, pauli_z) * expectation(second, pauli_y)
            assert abs(c_xx) < 1e-12
            assert abs((c_yz, c_zy, c_yz + c_zy)[killed - 1]) < 1e-12


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    args = parser.parse_args()
    assert hashlib.sha256(args.archive.read_bytes()).hexdigest() == ARCHIVE_SHA
    with ZipFile(args.archive) as archive:
        raw = records(archive, "QST_data.csv")
        summary = {int(row["N_repeats"]): row for row in records(archive, "fig2c_qst.csv")}
    assert len(raw) == len(summary) == 10
    print("N     pass-XX      XX      Bell F    either-hit   both-hit   p/gate    p/gate upper")
    min_rate = (1.0, 0)
    min_upper = (1.0, 0)
    max_fidelity_difference = 0.0
    for row in raw:
        repeats = int(row["num_repeats"])
        counts, acceptance = measure(row)
        mean_acceptance = sum(acceptance) / len(acceptance)
        reported = summary[repeats]
        assert abs(mean_acceptance - float(reported["total_yields"])) < 1e-12
        if repeats == 0:
            continue
        xx, yz, zy = (2 * good / kept - 1 for good, kept, _ in counts.values())
        weights = [
            (1 + s * yz + t * zy + s * t * xx) / 4
            for s, t in product((1, -1), repeat=2)
        ]
        assert min(weights) >= 0 and abs(sum(weights) - 1) < 1e-12
        fidelity = weights[0]
        difference = abs(fidelity - float(reported["fidelities"]))
        max_fidelity_difference = max(max_fidelity_difference, difference)
        either = 1 - abs(xx)
        both = 4 * min(weights)
        good, kept, all_shots = counts["XX"]
        pass_xx = kept / all_shots
        point_rate = event_rate(either, repeats)
        lower_xx = 2 * lower_success_probability(good, kept, 0.05 / 9) - 1
        rate_upper = event_rate(1 - lower_xx, repeats)
        min_rate = min(min_rate, (point_rate, repeats))
        min_upper = min(min_upper, (rate_upper, repeats))
        print(
            f"{repeats:3d}   {pass_xx:.6f}    {xx:.6f}   {fidelity:.6f}"
            f"    {either:.6f}     {both:.6f}   {point_rate:.6f}    {rate_upper:.6f}"
        )
    assert max_fidelity_difference < 6e-6
    print(f"Max difference from published Bell fidelity: {max_fidelity_difference:.8f}")
    print(f"Smallest accepted rate bound: {min_rate[0]:.8f} at N={min_rate[1]}")
    print(f"Smallest simultaneous 95% counting bound: {min_upper[0]:.8f} at N={min_upper[1]}")
    print("Verified the signed response table for explicit projected states.")
    check_sharp_bounds()
    for marker, fid, signed_zz in (("even", 0.938, 0.86), ("odd", 0.929, 0.89)):
        bound = 1 - (4 * fid - 1 - signed_zz) / 2
        print(f"Superconducting ancilla: {marker} conditional fine-collapse bound {bound:.5f}")


if __name__ == "__main__":
    main()
