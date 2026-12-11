"""Evaluate fixed local detection deadlines in NIST's processed HDF5 Bell trials."""

import argparse
import hashlib
import itertools
import json
from pathlib import Path

import h5py
import numpy as np
from scipy.special import logsumexp


PULSES = tuple(range(3, 10))
MASK_SIZE = 1 << len(PULSES)
FIRST_BIT = PULSES[0] - 1  # Pulse one is bit zero.
CHUNK_SIZE = 1 << 20
PREDICTABILITY = 0.003
P0 = (1 + PREDICTABILITY) ** 2 / (
    (1 + PREDICTABILITY) ** 2 + (1 - PREDICTABILITY) ** 2
)
# Equal weights on a fixed geometric grid. No fit to these trials.
BET_RATES = P0 + 0.001 * 2 ** np.arange(8)


def read_trial_histogram(path):
    cube = np.zeros((4, MASK_SIZE, MASK_SIZE), dtype=np.int64)
    ambiguous = 0
    with h5py.File(path) as source:
        settings_a = source["alice/settings"]
        settings_b = source["bob/settings"]
        clicks_a = source["alice/clicks"]
        clicks_b = source["bob/clicks"]
        size = len(clicks_a)
        if len(clicks_b) != size or min(len(settings_a), len(settings_b)) < size:
            raise ValueError(f"{path}: missing data for the shared click-word span")
        for start in range(0, size, CHUNK_SIZE):
            rows = slice(start, start + CHUNK_SIZE)
            sa, sb = settings_a[rows][:size-start], settings_b[rows][:size-start]
            if not all(np.isin(s, (1, 2, 3)).all() for s in (sa, sb)):
                raise ValueError(f"{path}: unexpected setting code")
            ambiguous += int(np.count_nonzero((sa == 3) | (sb == 3)))
            settings = (2 * (sa == 2) + (sb == 2)).astype(np.int64)
            a = (clicks_a[rows] >> FIRST_BIT) & (MASK_SIZE - 1)
            b = (clicks_b[rows] >> FIRST_BIT) & (MASK_SIZE - 1)
            index = (settings * MASK_SIZE + a) * MASK_SIZE + b
            cube += np.bincount(index, minlength=cube.size).reshape(cube.shape)
        ignored_settings = [len(settings_a) - size, len(settings_b) - size]
    if cube.sum() != size:
        raise ValueError(f"{path}: incomplete trial count")
    metadata = {
        "path": str(path),
        "trials": size,
        "setting_counts_00_01_10_11": cube.sum(axis=(1, 2)).tolist(),
        "ambiguous_settings_mapped_to_zero": ambiguous,
        "trailing_unpaired_settings": ignored_settings,
    }
    with path.open("rb") as source:
        metadata["sha256"] = hashlib.file_digest(source, "sha256").hexdigest()
    return cube, metadata


def click_vector(pulses):
    mask = sum(1 << (pulse - PULSES[0]) for pulse in pulses)
    return ((np.arange(MASK_SIZE) & mask) != 0).astype(np.int64)


def bell_result(cube, pulses_a, pulses_b):
    a, b = click_vector(pulses_a), click_vector(pulses_b)
    cells = np.stack(
        [a @ cube @ b, a @ cube @ (1-b), (1-a) @ cube @ b, (1-a) @ cube @ (1-b)],
        axis=-1,
    )
    plus = int(cells[0, 0])
    minus = int(cells[1, 1] + cells[2, 2] + cells[3, 0])
    log_bets = plus * np.log(BET_RATES / P0) + minus * np.log((1-BET_RATES)/(1-P0))
    log_e = float(logsumexp(log_bets) - np.log(len(BET_RATES)))
    return {
        "pulses_a": list(pulses_a),
        "pulses_b": list(pulses_b),
        "plus": plus,
        "minus": minus,
        "cells_by_setting": cells.tolist(),
        "log_e": log_e,
        "p_bound": float(np.exp(min(0.0, -log_e))),
    }


def deadline_results(cube):
    prefixes = [PULSES[:length] for length in range(1, len(PULSES) + 1)]
    return [
        bell_result(cube, pulses_a, pulses_b)
        for pulses_a, pulses_b in itertools.product(prefixes, repeat=2)
    ]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trials", nargs="+", type=Path, help="NIST processed HDF5 files")
    options = parser.parse_args()
    runs = []
    pooled = np.zeros((4, MASK_SIZE, MASK_SIZE), dtype=np.int64)
    for path in options.trials:
        cube, metadata = read_trial_histogram(path)
        runs.append({**metadata, "deadlines": deadline_results(cube)})
        pooled += cube
    centered = [bell_result(pooled, tuple(range(6-radius, 7+radius)),
                            tuple(range(6-radius, 7+radius))) for radius in range(4)]
    print(json.dumps({
        "predictability": PREDICTABILITY,
        "p0": P0,
        "bet_rates": BET_RATES.tolist(),
        "runs": runs,
        "pooled_deadlines": deadline_results(pooled),
        "pooled_centered_controls": centered,
    }, indent=2))


if __name__ == "__main__":
    main()
