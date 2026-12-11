"""Audit definite pre-setting records from the five published Bong et al. scores.

Usage: python local_record_fraction_check.py PATH_TO_SOURCE_WORKBOOK
The source workbook is Supplementary Data / Source Data on the Nature Physics page.
"""

import argparse
import hashlib
from fractions import Fraction
from itertools import product
from pathlib import Path

import numpy as np
import openpyxl
from scipy.optimize import linprog


SHAPE = (3, 3, 2, 2)
SIZE = np.prod(SHAPE)
SIGNS = np.array([+1, -1])
SOURCE_HASH = "750d90b87f83c6f3843020e7abce8237774475ec9a5113ab9e508ca0258b7b3b"


def build_scores():
    correlators = np.zeros((3, 3, *SHAPE))
    for x, y in product(range(3), repeat=2):
        correlators[x, y, x, y] = SIGNS[:, None] * SIGNS
    e11, e12, e13, e21, e22, e23, e31, e32, e33 = correlators.reshape(9, *SHAPE)
    alice = np.zeros((3, *SHAPE))
    bob = np.zeros((3, *SHAPE))
    for setting in range(3):
        alice[setting, setting, 0] = SIGNS[:, None]
        bob[setting, 0, setting] = SIGNS
    a1, a2, _ = alice
    b1, b2, _ = bob
    # Equations (22), (17), (18), (15) and (13) in arXiv:1907.05607.
    scores = np.array([
        e22 - e23 - e32 - e33,
        e11 - e13 - e21 - e23,
        -e12 + e13 - e32 - e33,
        -a1 + a2 + b1 - b2 + e11 - e12 - e13 - e21 + e22 - e23 - e31 - e32,
        -a1 - a2 - b1 - b2 - e11 - 2*e12 - 2*e21 + 2*e22 - e23 - e32 - e33,
    ]).reshape(5, SIZE)
    return scores, np.array([2, 2, 2, 4, 6])


def no_signalling_rows():
    conditions = []
    for own, alternative, outcome in product(range(3), (1, 2), range(2)):
        alice = np.zeros(SHAPE)
        alice[own, alternative, outcome] = 1
        alice[own, 0, outcome] = -1
        conditions.append(alice.ravel())
        bob = np.zeros(SHAPE)
        bob[alternative, own, :, outcome] = 1
        bob[0, own, :, outcome] = -1
        conditions.append(bob.ravel())
    norm = np.zeros(SHAPE)
    norm[0, 0] = 1
    return np.array(conditions), norm.ravel()


def record_mismatch_rows(tag):
    for side, record in enumerate(tag):
        if record is None:
            continue
        wrong = np.zeros(SHAPE)
        if side == 0:
            wrong[0, 0, 1 - record, :] = 1
        else:
            wrong[0, 0, :, 1 - record] = 1
        yield wrong.ravel()


def weight_bound(scores, intervals, record_tags, read_error, certificate=False):
    # A tag describes a definite outcome at an earlier stage. A None on one
    # side leaves that side unconstrained on the tagged runs.
    tags = [(None, None), *record_tags]
    ns, normalization = no_signalling_rows()
    variables = len(tags) * SIZE
    equalities = np.zeros((1 + len(tags) * len(ns), variables))
    equalities[0] = np.tile(normalization, len(tags))
    targets = np.zeros(len(equalities))
    targets[0] = 1
    objective = np.zeros(variables)
    inequalities = []
    limits = []
    for tag_idx, tag in enumerate(tags):
        section = slice(tag_idx * SIZE, (tag_idx + 1) * SIZE)
        start = 1 + tag_idx * len(ns)
        equalities[start:start + len(ns), section] = ns
        if tag_idx:
            objective[section] = -normalization
        for wrong in record_mismatch_rows(tag):
            mismatch = np.zeros(variables)
            mismatch[section] = wrong - read_error * normalization
            inequalities.append(mismatch)
            limits.append(0)
    for row, (lower, upper) in zip(scores, intervals):
        all_tags = np.tile(row, len(tags))
        inequalities.extend((all_tags, -all_tags))
        limits.extend((upper, -lower))
    result = linprog(objective, A_eq=equalities, b_eq=targets,
                     A_ub=inequalities, b_ub=limits, bounds=(0, None), method="highs")
    if not result.success:
        raise ValueError(result.message)
    assert np.max(abs(equalities @ result.x - targets)) < 1e-8
    assert np.max(np.array(inequalities) @ result.x - limits) < 1e-8
    if certificate:
        score_duals = result.ineqlin.marginals[-2 * len(scores):].reshape(-1, 2)
        weights = score_duals[:, 1] - score_duals[:, 0]
        constant = -result.eqlin.marginals[0]
        return -result.fun, constant, weights
    return -result.fun


def source_measurements(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == SOURCE_HASH
    with open(path, "rb") as stream:
        workbook = openpyxl.load_workbook(stream, read_only=True, data_only=True)
        rows = list(workbook["Expt"].values)
        theory = list(workbook["Theory"].values)
        workbook.close()
    sections = ["Bell non LF", "Brukner", "Semi-Brukner", "I3322", "LF"]
    batches = []
    for label in sections:
        start = next(i for i, row in enumerate(rows) if row[0] == label)
        data = np.array(rows[start + 2:start + 8], dtype=float)
        assert data.shape == (6, 4)
        batches.append(data[np.argsort(data[:, 0])])
    batches = np.array(batches)
    assert np.allclose(batches[:, :, 0], batches[0, :, 0])
    return batches[0, :, 0], batches[:, :, 1].T, batches[:, :, 2].T, theory


def check_ideal_score_signs(rows, scores, offsets):
    phases = np.deg2rad([168, 0, 118])
    fringe = -np.cos(phases[:, None] + phases - np.deg2rad(175))
    for row in rows[2:]:
        if row[0] is None:
            continue
        mixture = float(row[0])
        correlations = mixture * fringe
        probabilities = (1 + correlations[:, :, None, None] * SIGNS[:, None] * SIGNS) / 4
        theory_scores = scores @ probabilities.ravel() - offsets
        deposited = np.array([float(str(row[index]).rstrip("\\")) for index in (1, 5, 9, 13, 17)])
        assert np.allclose(theory_scores, deposited, atol=7e-5)


def show_certificate(measurements, scores, offsets, record_tags, label):
    target = measurements + offsets
    bounds = np.column_stack((target, target))
    value, raw_constant, weights = weight_bound(scores, bounds, record_tags, 0, certificate=True)
    constant = raw_constant + weights @ offsets
    assert np.isclose(value, constant + weights @ measurements)
    rational = [str(Fraction(float(n)).limit_denominator(1000)) for n in [constant, *weights]]
    print(f"{label} certificate [constant, five score weights]: {', '.join(rational)}")


def check_witness_caps(scores, offsets, both, either):
    ns, norm = no_signalling_rows()
    equalities = np.vstack((norm, ns))
    eq_targets = np.zeros(len(equalities))
    eq_targets[0] = 1
    for weights, tags, loose_cap, error_factor in [
        (np.array([0, 1, 1, 0, 1]), both, 4, 8),
        (np.array([-1, 1, 1, 0, 1]), either, 2, 4),
    ]:
        functional = weights @ scores
        offset = weights @ offsets
        unrestricted = linprog(-functional, A_eq=equalities, b_eq=eq_targets, method="highs")
        assert unrestricted.success and np.isclose(-unrestricted.fun - offset, loose_cap)
        for error, tag in product((0, 0.01, 0.05, 0.25), tags):
            inequalities = np.array([row - error * norm for row in record_mismatch_rows(tag)])
            constrained = linprog(-functional, A_eq=equalities, b_eq=eq_targets,
                                  A_ub=inequalities, b_ub=np.zeros(len(inequalities)), method="highs")
            assert constrained.success
            assert -constrained.fun - offset <= error_factor * error + 1e-9


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workbook", type=Path)
    mixtures, measurements, errors, theory = source_measurements(parser.parse_args().workbook)
    scores, offsets = build_scores()
    check_ideal_score_signs(theory, scores, offsets)
    both = list(product(range(2), repeat=2))
    either = [(0, None), (1, None), (None, 0), (None, 1)]
    check_witness_caps(scores, offsets, both, either)
    for mixture, measured, error in zip(mixtures, measurements, errors):
        target = measured + offsets
        bounds = np.column_stack((target, target))
        both_bound = weight_bound(scores, bounds, both, 0)
        either_bound = weight_bound(scores, bounds, either, 0)
        print(f"mu={mixture:.6f}: both-records <= {both_bound:.6f}, either-record <= {either_bound:.6f}")
        assert both_bound <= either_bound + 1e-9
    show_certificate(measurements[-1], scores, offsets, both, "Both records")
    show_certificate(measurements[-1], scores, offsets, either, "Either record")
    target = measurements[-1] + offsets
    two_record_witness = measurements[-1, [1, 2, 4]].sum()
    one_record_witness = two_record_witness - measurements[-1, 0]
    exact_scores = np.column_stack((target, target))
    for read_error in (0, 0.01, 0.03, 0.05):
        assert np.isclose(weight_bound(scores, exact_scores, both, read_error),
                          (4 - two_record_witness) / (4 - 8 * read_error))
        assert np.isclose(weight_bound(scores, exact_scores, either, read_error),
                          (2 - one_record_witness) / (2 - 4 * read_error))
    for multiples in (0, 1, 2):
        bounds = np.column_stack((target - multiples * errors[-1], target + multiples * errors[-1]))
        for read_error in (0, 0.01, 0.03, 0.05):
            print(f"High mu, score box {multiples} errors, record read error {read_error:.2f}: "
                  f"both <= {weight_bound(scores, bounds, both, read_error):.6f}; "
                  f"either <= {weight_bound(scores, bounds, either, read_error):.6f}")


if __name__ == "__main__":
    main()
