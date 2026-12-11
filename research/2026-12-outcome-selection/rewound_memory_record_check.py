"""Replay hardware memory records and test a definite-record influence budget.

Usage: python rewound_memory_record_check.py PATH_TO_REPOSITORY_ZIP
Source commit: https://github.com/lauxj/agent-like-observers-ewfs/tree/0a88471958887f5400137844d223be08c030d495
"""

import argparse
import hashlib
import json
import math
import zipfile
from itertools import product
from pathlib import Path

import numpy as np
from scipy.optimize import linprog


AGENTS = ("Reflex Agent", "Guessing Agent", "Always 3/4 Agent", "Betting Agent")
SETTINGS = np.array([[-1, 1], [-1, -1]])
SIGNS = np.array([1, -1])
ARCHIVE_SHA256 = "a7b7ca5c80f84dfcdc3618ce0716cf7ce06b63afc718c8037f5be3279d7c882a"


def load_counts(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == ARCHIVE_SHA256
    runs = []
    with zipfile.ZipFile(path) as archive:
        files = sorted(name for name in archive.namelist()
                       if "/paperdata/real_hardware/" in name and name.endswith("/real_hardware_run.json"))
        for name in files:
            main = json.loads(archive.read(name))["agents"]
            parent = name.rsplit("/", 1)[0]
            calibration = json.loads(archive.read(parent + "/accuracy_test_real_hardware_run.json"))["agents"]
            published = json.loads(archive.read(parent + "/lf_violations/lf_violations.json"))["agents"]
            runs.append((main, calibration, published))
    assert len(runs) == 10
    return runs


def decode_counts(counts):
    table = np.zeros((2, 2, 2, 2), dtype=int)
    ancillas_zero = np.zeros_like(table)
    for bit_string, count in counts.items():
        x, y, read, reverse, bob = map(int, bit_string[-5:][::-1])
        alice = read if x == 0 else reverse
        table[x, y, alice, bob] += count
        # Alice's memory outcome is not part of A2. For a strict reset check,
        # include every measured memory/action/wallet bit, but neither setting,
        # Bob's outcome, nor Alice's system bit used for A2.
        if x == 1 and read == 0 and "1" not in bit_string[:-5]:
            ancillas_zero[x, y, alice, bob] += count
    return table, ancillas_zero


def setting_probabilities(table):
    return table / table.sum(axis=(2, 3), keepdims=True)


def correlators(probabilities):
    return np.einsum("xyab,a,b->xy", probabilities, SIGNS, SIGNS)


def remote_dependence(probabilities):
    alice_plus = probabilities[:, :, 0, :].sum(axis=2)
    bob_plus = probabilities[:, :, :, 0].sum(axis=2)
    return np.array([alice_plus[1, 0] - alice_plus[1, 1],
                     *(bob_plus[0] - bob_plus[1])])


def minimum_conditional_dependence(probabilities, tracking_errors):
    # 32 entries describe Q_c(a,b|x,y) for c=0,1. Six nonnegative
    # variables bound the conditional marginal changes at fixed c.
    num_probabilities = 32
    objective = np.r_[np.zeros(num_probabilities), np.ones(6)]
    shape = (2, 2, 2, 2, 2)
    equality = []
    targets = []
    for x, y, a, b in product(range(2), repeat=4):
        row = np.zeros(shape)
        row[:, x, y, a, b] = 1
        equality.append(np.r_[row.ravel(), np.zeros(6)])
        targets.append(probabilities[x, y, a, b])
    for c in range(2):
        for x, y in ((0, 1), (1, 0), (1, 1)):
            row = np.zeros(shape)
            row[c, x, y] = 1
            row[c, 0, 0] = -1
            equality.append(np.r_[row.ravel(), np.zeros(6)])
            targets.append(0)

    inequalities = []
    for c in range(2):
        for y in range(2):
            row = np.zeros(shape)
            row[c, 0, y, 1 - c] = 1
            row[c, 0, y] -= tracking_errors[c, y]
            inequalities.append(np.r_[row.ravel(), np.zeros(6)])

        marginals = np.zeros((3, *shape))
        marginals[0, c, 1, 0, 0, :] = 1
        marginals[0, c, 1, 1, 0, :] = -1
        for y in range(2):
            marginals[1 + y, c, 0, y, :, 0] = 1
            marginals[1 + y, c, 1, y, :, 0] = -1
        for index, sign in product(range(3), [1, -1]):
            slack = np.zeros(6)
            slack[c * 3 + index] = -1
            inequalities.append(np.r_[sign * marginals[index].ravel(), slack])

    optimization = linprog(objective, A_eq=equality, b_eq=targets, A_ub=inequalities,
                           b_ub=np.zeros(len(inequalities)), method="highs")
    if not optimization.success:
        raise ValueError(optimization.message)
    assert np.max(abs(np.array(equality) @ optimization.x - targets)) < 1e-8
    assert np.max(np.array(inequalities) @ optimization.x) < 1e-8
    return optimization.fun


def replay_agent(agent, runs):
    total = np.zeros((2, 2, 2, 2), dtype=int)
    clean = np.zeros_like(total)
    tracking = []
    scores = []
    for measurements, calibration, published in runs:
        table, ancillas_zero = decode_counts(measurements[agent]["counts"])
        assert table.sum() == 10_000
        total += table
        clean += ancillas_zero
        correlation = correlators(setting_probabilities(table))
        score = (SETTINGS * correlation).sum() - 2
        assert np.isclose(score, published[agent]["S"])
        scores.append(score)
        errors = []
        for c in range(2):
            calibration_counts = calibration[f"{agent}_accuracy_test_init{c}"]["counts"]
            test_table, _ = decode_counts(calibration_counts)
            assert test_table.sum() == 1_000
            errors.append(setting_probabilities(test_table)[0, :, 1 - c].sum(axis=1))
        tracking.append(errors)

    tracking = np.mean(tracking, axis=0)
    probabilities = setting_probabilities(total)
    score = (SETTINGS * correlators(probabilities)).sum() - 2
    tracking_budget = np.max(tracking.sum(axis=1))
    analytic_bound = score / 2 - tracking_budget
    optimum = minimum_conditional_dependence(probabilities, tracking)
    unconditional = abs(remote_dependence(probabilities)).sum()
    assert optimum >= max(unconditional, analytic_bound) - 1e-9
    reset = clean[1].sum(axis=(1, 2)) / total[1].sum(axis=(1, 2))
    clean_correlations = correlators(clean / total.sum(axis=(2, 3), keepdims=True))
    interference = -(clean_correlations[1, 0] + clean_correlations[1, 1]) / math.sqrt(2)
    print(f"{agent}: mean LF score={np.mean(scores):.6f}; pooled={score:.6f}")
    print(f"  prep-by-setting tracking errors={tracking.ravel()}; marginal influence={unconditional:.6f}")
    print(f"  minimum conditioned influence={optimum:.6f}; analytic bound={analytic_bound:.6f}")
    relaxed = minimum_conditional_dependence(probabilities, tracking + 0.01)
    assert relaxed <= optimum + 1e-9
    print(f"  minimum with 1 pp extra error allowed in each calibration cell={relaxed:.6f}")
    print(f"  P(reset|A2,y)={reset}; all-trial reset interference diagnostic={interference:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path)
    runs = load_counts(parser.parse_args().archive)
    for agent in AGENTS:
        replay_agent(agent, runs)
    print("Replayed 400,000 protocol shots and 80,000 tracking-calibration shots from 10 runs.")


if __name__ == "__main__":
    main()
