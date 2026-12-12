"""Recount published hardware shots and test for lasting Z records."""

import argparse
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile

import cvxpy as cp
import numpy as np


SOURCE_SHA256 = "a7b7ca5c80f84dfcdc3618ce0716cf7ce06b63afc718c8037f5be3279d7c882a"
AGENTS = ("Reflex Agent", "Guessing Agent", "Always 3/4 Agent", "Betting Agent")
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
BOB_OBSERVABLES = ((-Z - X) / np.sqrt(2), (Z - X) / np.sqrt(2))
BOB_EFFECTS = [[(np.eye(2) + (-1) ** b * observable) / 2 for b in range(2)] for observable in BOB_OBSERVABLES]


def assemble_counts(files):
    counts = {name: np.zeros((2, 2, 2, 2), dtype=int) for name in AGENTS}
    reflex_total = 0
    reflex_agreement = 0
    for payload in files:
        assert payload["backend"] == "ibm_marrakesh"
        assert set(payload["agents"]) == set(AGENTS)
        for name, data in payload["agents"].items():
            assert sum(data["counts"].values()) == payload["shots"]
            for key, number in data["counts"].items():
                bits = key.replace(" ", "")
                x, y = int(bits[-1]), int(bits[-2])
                alice = int(bits[-3 - x])
                bob = int(bits[-5])
                counts[name][x, y, alice, bob] += number
                if name == "Reflex Agent" and x == 0:
                    reflex_total += number
                    reflex_agreement += number * (bits[0] == bits[-3])
    return counts, reflex_agreement, reflex_total


def record_model(observed):
    # Each cell contains Bob's subnormalized state conditional on Alice's bit.
    unrestricted = [[cp.Variable((2, 2), symmetric=True) for _ in range(2)] for _ in range(2)]
    record_weights = [[cp.Variable(2, nonneg=True) for _ in range(2)] for _ in range(2)]
    total_record = cp.sum(record_weights[0][0] + record_weights[0][1])
    constraints = [
        unrestricted[0][0] + unrestricted[0][1] == unrestricted[1][0] + unrestricted[1][1],
        record_weights[0][0] + record_weights[0][1] == record_weights[1][0] + record_weights[1][1],
        cp.trace(unrestricted[0][0] + unrestricted[0][1]) + total_record == 1,
    ]
    distances = []
    for x in range(2):
        states = [unrestricted[x][a] + cp.diag(record_weights[x][a]) for a in range(2)]
        constraints += [block >> 0 for block in unrestricted[x]]
        for y in range(2):
            predictions = cp.hstack(
                [cp.trace(BOB_EFFECTS[y][b] @ states[a]) for a in range(2) for b in range(2)]
            )
            distances.append(cp.norm1(predictions - observed[x, y].ravel()) / 2)
    return total_record, constraints, distances


def solve(problem):
    result = problem.solve(solver=cp.CLARABEL)
    if problem.status != cp.OPTIMAL:
        raise RuntimeError(f"SDP ended with {problem.status}")
    return result


def evaluate(counts):
    observed = counts / counts.sum(axis=(2, 3), keepdims=True)
    correlator = np.sum(observed * np.array([[1, -1], [-1, 1]]), axis=(2, 3))
    transverse = -correlator[1].sum() / np.sqrt(2)
    score = np.sum(correlator * np.array([[-1, 1], [-1, -1]])) - 2
    weight, constraints, distances = record_model(observed)
    fit_limit = solve(cp.Problem(cp.Minimize(cp.max(cp.hstack(distances))), constraints))
    tolerance = cp.Parameter(nonneg=True)
    optimization = cp.Problem(cp.Maximize(weight), constraints + [d <= tolerance for d in distances])
    bounds = []
    for value in (0.01, 0.02):
        tolerance.value = value
        bounds.append(solve(optimization) if value > fit_limit + 1e-7 else float("nan"))
    outer_bound = 1 - transverse + 2 * np.sqrt(2) * 0.02
    assert bounds[-1] <= outer_bound + 1e-7
    return score, transverse, fit_limit, *bounds


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_zip", type=Path)
    source_archive = parser.parse_args().source_zip
    if hashlib.sha256(source_archive.read_bytes()).hexdigest() != SOURCE_SHA256:
        parser.error("source differs from the archived hardware data used in the analysis")
    with ZipFile(source_archive) as archive:
        hardware_files = [
            name for name in archive.namelist()
            if "/real_hardware/" in name and name.endswith("/real_hardware_run.json")
        ]
        assert len(hardware_files) == 10
        counts, agreement, read_shots = assemble_counts(json.loads(archive.read(path)) for path in hardware_files)
    assert sum(data.sum() for data in counts.values()) == 400_000
    print(f"Reflex action and memory agreement when read: {agreement}/{read_shots} = {agreement/read_shots:.6f}")
    print("Agent                 LF score     undo X   minimum TV   record @1%   record @2%")
    for name, data in counts.items():
        score, transverse, fit_limit, bound_1, bound_2 = evaluate(data)
        print(f"{name:20s}  {score:8.6f}  {transverse:8.6f}   {fit_limit:8.6f}     {bound_1:8.6f}     {bound_2:8.6f}")
    # For a dephased Bell pair with an ideal Z-read branch, this bound is attained.
    signs = np.array([[1, -1], [-1, 1]])
    for remaining_coherence in (1.0, 0.6, 0.0):
        correlators = np.array([[-1, 1], [-remaining_coherence, -remaining_coherence]]) / np.sqrt(2)
        model_probs = (1 + correlators.reshape(2, 2, 1, 1) * signs) / 4
        weight, constraints, distances = record_model(model_probs)
        optimum = solve(cp.Problem(cp.Maximize(weight), constraints + [d <= 0 for d in distances]))
        np.testing.assert_allclose(optimum, 1 - remaining_coherence, atol=1e-7)


if __name__ == "__main__":
    main()
