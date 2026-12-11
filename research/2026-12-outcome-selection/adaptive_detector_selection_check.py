"""Test a causal path-declaration bound with adaptive detector memory."""

import argparse
import json
from pathlib import Path

import cvxpy as cp
import numpy as np

from selection_with_detector_memory_check import (
    FIRST_PORT,
    MIDDLE_PORT,
    PAULI,
    QUBIT_WIRES,
    binomial_bound,
    check_causal,
    ideal_process,
    memory_exchange,
)


def returned_tester(gate):
    initial = np.ones((2, 2)) / 2
    vector = gate.T.ravel()
    operator = np.outer(vector, vector.conj())
    tester = np.kron(np.kron(initial.T, operator.T), np.eye(2))
    return tester


def event_probability_limit(process, tester, port, enforce_deadline):
    """Find the largest path-sharp part with a flag available by the chosen port."""
    eigenvalues, vectors = np.linalg.eigh(process)
    active = eigenvalues > 1e-11
    support = vectors[:, active]
    path_index = np.indices(QUBIT_WIRES)[port].ravel()
    embeddings = []
    constraints = []
    for label in range(2):
        restricted = support.conj().T @ (support * (path_index == label)[:, None])
        overlap, basis = np.linalg.eigh(restricted)
        # A positive contribution must stay in both the process support and this path.
        common = basis[:, overlap > 1 - 1e-11]
        if common.shape[1] == 0:
            continue
        if common.shape[1] == 1:
            weight = cp.Variable(nonneg=True)
            embedded = weight * (common @ common.conj().T)
        else:
            supported = cp.Variable((common.shape[1], common.shape[1]), hermitian=True)
            constraints.append(supported >> 0)
            embedded = common @ supported @ common.conj().T
        embeddings.append(embedded)
        if port == FIRST_PORT and enforce_deadline:
            event = support @ embedded @ support.conj().T
            last = cp.partial_trace(event, QUBIT_WIRES, axis=3)
            prefix = cp.partial_trace(last, (2, 2, 2), axis=2) / 2
            constraints.append(last == cp.kron(prefix, np.eye(2)))

    if not embeddings:
        return 0.0
    chosen = sum(embeddings)
    constraints.append(np.diag(eigenvalues[active]) - chosen >> 0)
    reduced_tester = support.conj().T @ tester @ support
    outcome_weight = cp.trace(reduced_tester @ chosen)
    objective = cp.Maximize(outcome_weight if outcome_weight.is_real() else cp.real(outcome_weight))
    problem = cp.Problem(objective, constraints)
    optimum = problem.solve(solver=cp.CLARABEL)
    assert problem.status in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE)
    return optimum


def check_deadline_example():
    process = ideal_process(memory_exchange())
    check_causal(process)
    idle = returned_tester(np.eye(2))
    flip = returned_tester(PAULI["x"])
    np.testing.assert_allclose([np.trace(gate @ process) for gate in (idle, flip)], 1, atol=1e-14)

    ending_flag = event_probability_limit(process, idle, FIRST_PORT, enforce_deadline=False)
    early_flag = event_probability_limit(process, idle, FIRST_PORT, enforce_deadline=True)
    late_flag = event_probability_limit(process, idle, MIDDLE_PORT, enforce_deadline=True)
    late_flag_mixed = event_probability_limit(process, (idle + flip) / 2,
                                              MIDDLE_PORT, enforce_deadline=True)
    np.testing.assert_allclose([ending_flag, early_flag, late_flag, late_flag_mixed],
                               [1, 0, 1, 0.5], atol=3e-6, rtol=0)
    print(f"memory example: end flag on early wire {ending_flag:.6f}, causal early flag {early_flag:.6f}")
    print(f"causal middle flag, idle {late_flag:.6f}, equal idle/flip mix {late_flag_mixed:.6f}")


def complementary_counts(counts, port, axis):
    plus, minus = axis + "p", axis + "m"
    if port == FIRST_PORT:
        return counts[f"{plus},{axis},xp,x"], counts[f"{minus},{axis},xp,x"], 0
    return counts[f"xp,x,{plus},{axis}"], counts[f"xp,x,{minus},{axis}"], 1


def failure_record(counts, position, bit):
    return sum(value for outcome, value in counts.items() if outcome[position] == bit), sum(counts.values())


def archive_limits(cloud_name, laboratory_name, population_error):
    sources = [(name, json.loads(path.read_text(encoding="utf-8")))
               for name, path in (("IBM", cloud_name), ("UQ", laboratory_name))]
    count_runs = sum(len(runs) for _, runs in sources)
    tail = 0.05 / (count_runs * 2 * 2 * 2)
    best = {}
    print("run           earlier port: X, Y      middle port: X, Y")
    for device, runs in sources:
        for timing, counts in runs.items():
            estimates = []
            for port in (FIRST_PORT, MIDDLE_PORT):
                for axis in ("x", "y"):
                    plus, minus, position = complementary_counts(counts, port, axis)
                    upper = (binomial_bound(plus, position, tail, upper=True)
                             + binomial_bound(minus, position, tail, upper=True, failure_bit="0"))
                    ceiling = min(1, upper + population_error)
                    estimates.append(ceiling)
                    key = (device, port)
                    numbers = (failure_record(plus, position, "1"), failure_record(minus, position, "0"))
                    if key not in best or ceiling < best[key][0]:
                        best[key] = (ceiling, timing, axis, numbers)
            print(f"{device:3s} {timing:15s} " + "   ".join(f"{value:.7f}" for value in estimates))

    for (device, port), (ceiling, timing, axis, numbers) in best.items():
        label = "first" if port == FIRST_PORT else "middle"
        print(f"best {device} {label} ({timing} ns, {axis.upper()}): {ceiling:.9f} "
              f"from wrong-label counts {numbers}")
    if population_error == 0:
        np.testing.assert_allclose([best[("IBM", FIRST_PORT)][0], best[("IBM", MIDDLE_PORT)][0]],
                                   [0.0233934799, 0.0275836573], rtol=1e-7)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cloud_counts", type=Path)
    parser.add_argument("laboratory_counts", type=Path)
    parser.add_argument("--population-error", type=float, default=0,
                        help="Half trace-distance bound for the two dephased preparations")
    args = parser.parse_args()
    if not 0 <= args.population_error <= 1:
        parser.error("population-error must be between zero and one")
    check_deadline_example()
    archive_limits(args.cloud_counts, args.laboratory_counts, args.population_error)


if __name__ == "__main__":
    main()
