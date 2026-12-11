"""Check a loss-aware test of whether an earlier path record can be read."""

import argparse
import hashlib
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import linprog


ARCHIVE_SHA256 = "2d39d1b6898480d3de0134e2d55ac3faee87af32c8db5bc6fdf6fa6997296909"


def replay_bell_calibration(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest() == ARCHIVE_SHA256
    with ZipFile(path) as archive:
        with archive.open('ETH_repo_upload/main_dataset_all_events.txt') as run:
            data = np.loadtxt(run, dtype=np.int8, delimiter=',', skiprows=2)
    assert data.shape == (2**20, 4)
    alice, a, bob, b = data.T
    assert set(alice) == set(bob) == {0, 1}
    assert set(a) == set(b) == {-1, 1}
    correlations = np.zeros((2, 2))
    counts = np.zeros((2, 2), dtype=int)
    for x, y in product(range(2), repeat=2):
        mask = (alice == x) & (bob == y)
        counts[x, y] = mask.sum()
        correlations[x, y] = (a[mask] * b[mask]).mean()
    score = (correlations * [[1, -1], [1, 1]]).sum()
    standard_error = np.sqrt(np.sum((1 - correlations**2) / (counts - 1)))
    assert np.isclose(score, 2.0747244690753677)
    cutoff = 2 - score / 2
    print(f"ETH Bell calibration: {counts.sum():,} trials, S={score:.9f}, descriptive SE={standard_error:.9f}")
    print(f"Conditional error-free readout ceiling from that score: {cutoff:.6%}")
    return score


def minimum_public_difference(correct_rate, coverage, errors):
    signs = tuple(product((1, -1), repeat=2))
    slots = tuple(product(signs, signs, (0, 1, -1)))
    readouts = tuple(product((0, 1, -1), (1, -1)))
    # The route either omits the early label or outputs it unchanged or flipped.
    normalize = np.array([[float(prepared == row) for prepared, _, _ in slots] for row in signs])
    calibrate = np.array([[float(prepared == row and guess[bit] == row[bit])
                           for prepared, guess, _ in slots] for row in signs for bit in range(2)])
    acceptance = np.array([float(route != 0) / 4 for _, _, route in slots])
    error_rate = np.array([float(route == -1) / 4 for _, _, route in slots])
    mixture_difference = np.array([[(signs_in[0] * signs_in[1] / 2 if label == (a * route, b) else 0)
                                     for signs_in, (a, b), route in slots] for label in readouts])
    a_eq = np.column_stack((np.vstack((normalize, calibrate, acceptance)), np.zeros((13, 6))))
    a_ub = np.block([[mixture_difference, -np.eye(6)],
                     [-mixture_difference, -np.eye(6)],
                     [error_rate.reshape(1, -1), np.zeros((1, 6))]])
    result = linprog([0] * len(slots) + [0.5] * 6, A_eq=a_eq,
                     b_eq=[1] * 4 + [correct_rate] * 8 + [coverage], A_ub=a_ub,
                     b_ub=[0] * 12 + [errors], bounds=(0, None))
    assert result.success, result.message
    return result.fun


def verify_frontier(calibration):
    for score in (1.92, calibration, 2.56, 2 * np.sqrt(2)):
        correct_rate = 0.5 + score / 8
        for coverage, errors in product((0, 0.25, 0.59, 0.85, 0.97, 1), (0, 0.003, 0.04, 0.25)):
            expected = max(0, score / 2 - 2 + coverage - 2 * errors)
            result = minimum_public_difference(correct_rate, coverage, errors)
            assert np.isclose(expected, result, atol=1e-10)
    ideal = 0.5 + np.sqrt(2) / 4
    print(f"Ideal correlations, 80% recovery and 1% overall mislabel budget: "
          f"minimum visible setting distance={minimum_public_difference(ideal, 0.8, 0.01):.6f}")


def verify_ordinary_meter():
    z = np.diag([1, -1])
    x = np.array([[0, 1], [1, 0]])
    identity = np.eye(2)
    strength = 0.6
    visibility = np.sqrt(1 - strength**2)
    enable = 0.8
    kraus = [np.diag(np.sqrt(np.diag((identity + sign * strength * z) / 2))) for sign in (1, -1)]
    effects = [enable * k @ (identity + sign * x) @ k / 2
               for k, sign in product(kraus, (1, -1))]
    effects.extend((1 - enable) * (identity + sign * x) / 2 for sign in (1, -1))
    np.testing.assert_allclose(sum(effects), identity, atol=1e-12)
    np.testing.assert_allclose(effects[0] - effects[1] + effects[2] - effects[3], enable * visibility * x)
    for axis, parity in product((x, z), (1, -1)):
        selected = (identity + parity * axis) / 2
        opposite = identity - selected
        pooled = [(np.trace(effect @ selected) + np.trace(effect @ opposite)) / 2 for effect in effects]
        np.testing.assert_allclose(pooled, [np.trace(effect) / 2 for effect in effects], atol=1e-12)
    print(f"Ordinary meter: no setting signal, phase gain {1 - enable + enable * visibility:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('eth_archive', type=Path)
    score = replay_bell_calibration(parser.parse_args().eth_archive)
    verify_frontier(score)
    verify_ordinary_meter()


if __name__ == '__main__':
    main()
