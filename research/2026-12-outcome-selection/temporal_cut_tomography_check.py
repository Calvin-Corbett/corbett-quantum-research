"""Test time-ordered record models against the archived Besse W-state matrices."""

import argparse
import hashlib
from io import BytesIO
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.optimize import minimize_scalar


ARCHIVE_SHA256 = "0ee9fa0e211d9ee09a8e8d14c8a7b682b629a331de93b6bd4116a500a3b205fc"


def exact_block_probabilities(coherence):
    padded = np.pad(coherence, 1)
    return np.triu(padded[1:-1, 1:-1] - padded[:-2, 1:-1] - padded[1:-1, 2:] + padded[:-2, 2:])


def partition_matrix(cuts):
    labels = np.cumsum((0, *cuts))
    return (labels[:, None] == labels[None, :]).astype(float)


def check_partition_flow():
    rng = np.random.default_rng(4183)
    n = 6
    cuts = list(product((0, 1), repeat=n - 1))
    partitions = np.stack([partition_matrix(schedule) for schedule in cuts])
    first_times = np.argmax(np.column_stack((cuts, np.ones(len(cuts), dtype=int))), axis=1)
    for weights in rng.dirichlet(np.ones(len(cuts)), size=100):
        coherence = np.einsum("a,aij->ij", weights, partitions)
        flow = exact_block_probabilities(coherence)
        assert np.min(flow) >= 0
        outgoing = flow.sum(axis=1)
        incoming = flow.sum(axis=0)
        np.testing.assert_allclose(incoming[:-1], outgoing[1:])
        np.testing.assert_allclose([outgoing[0], incoming[-1]], 1)
        # Follow the reconstructed edge flow and recover all pair coherences.
        probabilities = flow / outgoing[:, None]
        recomputed = np.zeros_like(weights)
        for index, schedule in enumerate(cuts):
            endpoints = [0, *(i + 1 for i, flag in enumerate(schedule) if flag), n]
            recomputed[index] = np.prod([probabilities[i, j - 1] for i, j in zip(endpoints, endpoints[1:])])
        np.testing.assert_allclose(np.einsum("a,aij->ij", recomputed, partitions), coherence)
        np.testing.assert_allclose(np.bincount(first_times, weights=weights), flow[0, :])
    np.testing.assert_array_equal(
        partition_matrix((0, 1, 0)) + partition_matrix((1, 1, 1)),
        partition_matrix((0, 1, 1)) + partition_matrix((1, 1, 0)),
    )


def cut_fraction_bound(state):
    # The positive part of this pencil gives an upper bound at every real multiplier.
    eigenvalues, basis = np.linalg.eigh(state)
    if eigenvalues[0] < -1e-10:
        raise ValueError("The normalized one-photon block must be positive")
    root = (basis * np.sqrt(np.maximum(eigenvalues, 0))) @ basis.T
    endpoints = np.outer(root[:, 0], root[:, -1])
    cut_constraint = (endpoints + endpoints.T) / 2

    def upper(multiplier):
        return np.maximum(np.linalg.eigvalsh(state - multiplier * cut_constraint), 0).sum()

    optimum = minimize_scalar(upper, bounds=(0, 30), method="bounded", options={"xatol": 1e-11})
    if not optimum.success:
        raise ArithmeticError(optimum.message)
    # Publish an upper certificate evaluated at a reproducible, rounded multiplier.
    multiplier = round(optimum.x, 2)
    return upper(multiplier), multiplier


def analyze(archive, modes):
    full = np.loadtxt(BytesIO(archive.read(f"data/Fig3-W{modes}.dat")))
    np.testing.assert_allclose(full, full.T, atol=1e-12)
    np.testing.assert_allclose(np.trace(full), 1)
    bit_indices = [1 << k for k in range(modes - 1, -1, -1)]
    block = full[np.ix_(bit_indices, bit_indices)]
    weight = np.trace(block)
    state = block / weight
    populations = np.diag(state)
    coherence = state / np.sqrt(np.outer(populations, populations))
    block_probabilities = exact_block_probabilities(coherence)
    end_to_end = 1 - coherence[0, -1]
    general_bound, multiplier = cut_fraction_bound(state)
    print(f"W{modes}: one-photon weight={weight:.8f}, ideal-state fidelity={np.sum(block) / modes:.8f}")
    print("  normalized real coherences:")
    print(np.array2string(coherence, precision=6, prefix="  "))
    print(f"  smallest exact-block weight={block_probabilities.min():.8f}")
    print(f"  independent clock: endpoint upper bound={end_to_end:.8f}")
    print(f"  general exact-record mixture bound={general_bound:.8f}, multiplier={multiplier:.2f}")
    return block_probabilities.min(), end_to_end, general_bound


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip", type=Path)
    source_zip = parser.parse_args().source_zip
    if hashlib.sha256(source_zip.read_bytes()).hexdigest() != ARCHIVE_SHA256:
        parser.error("source differs from the archived ETH dataset used in the analysis")
    check_partition_flow()
    print("Verified interval-flow reconstruction on 100 distributed schedules and a nonunique pair.")
    with ZipFile(source_zip) as archive:
        three = analyze(archive, 3)
        four = analyze(archive, 4)
    np.testing.assert_allclose(three, [-0.00889875, 0.01890608, 0.01852460], atol=5e-8)
    np.testing.assert_allclose(four, [-0.00189401, 0.00499981, 0.00766483], atol=5e-8)


if __name__ == "__main__":
    main()
