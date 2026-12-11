"""Check the record capacity of an absorber with a thermal memory."""
import itertools
import math

import numpy as np
from scipy.stats import binom


def rank_and_slots(final_size, label_count, transfer):
    rank = math.ceil(transfer)
    slots = min(
        label_count * rank,
        label_count * (final_size - rank) // (label_count - 1),
    )
    return rank, slots


def eigenvalues_for_transfer(transfer):
    integer = math.floor(transfer)
    return [1.0] * integer + ([transfer - integer] if transfer > integer else [])


def thermal_record_capacity(cells, labels, beta_energy):
    excited = 1.0 / (1.0 + math.exp(beta_energy))
    sectors = np.arange(cells)
    probabilities = binom.pmf(sectors, cells, excited)
    capacities = [
        min(1.0, (math.comb(cells, k + 1) // labels) / math.comb(cells, k))
        for k in range(cells)
    ]
    return float(probabilities @ capacities)


def exact_optimum(gibbs_size, final_size, label_count, transfer):
    eigenvalues = eigenvalues_for_transfer(transfer)
    _, slots = rank_and_slots(final_size, label_count, transfer)
    private, remainder = divmod(slots, label_count)
    top = sum(eigenvalues[:private])
    increment = eigenvalues[private] if private < len(eigenvalues) else 0.0
    return (top + remainder * increment / label_count) / gibbs_size


def check_allocations(rng):
    for _ in range(100):
        gibbs_size, final_size = rng.integers(1, 8, size=2)
        label_count = rng.integers(2, 5)
        transfer = rng.integers(0, 7 * min(gibbs_size, final_size) + 1) / 7.0
        eigenvalues = eigenvalues_for_transfer(transfer)
        rank = len(eigenvalues)
        feasible = (
            counts for counts in itertools.product(range(rank + 1), repeat=label_count)
            if sum(counts) + rank - min(counts) <= final_size
        )
        brute = max(
            sum(sum(eigenvalues[:number]) for number in counts) / label_count / gibbs_size
            for counts in feasible
        )
        assert abs(brute - exact_optimum(gibbs_size, final_size, label_count, transfer)) < 1e-12


def check_energy_blocks(rng):
    for _ in range(80):
        n, m = rng.integers(1, 10, size=2)
        labels = rng.integers(2, 6)
        transfer = rng.integers(1, 7 * min(n, m) + 1) / 7.0
        eigenvalues = eigenvalues_for_transfer(transfer)
        rank, slots = rank_and_slots(m, labels, transfer)
        private, remainder = divmod(slots, labels)
        prefix = 0
        states = []
        private_rows = []
        for label in range(labels):
            count = private + (label < remainder)
            unique = list(range(prefix, prefix + count))
            shared = list(range(slots, slots + rank - count))
            prefix += count
            rows = unique + shared
            transfer_block = np.zeros((m, n))
            transfer_block[rows, np.arange(rank)] = np.sqrt(eigenvalues)
            states.append(transfer_block)
            private_rows.append(unique)

            contraction = np.diag(transfer_block.T @ transfer_block)
            excited = np.diag(np.sqrt(1.0 - contraction))
            absorbed = np.diag(np.sqrt(1.0 - np.diag(transfer_block @ transfer_block.T)))
            full = np.block([[excited, -transfer_block.T], [transfer_block, absorbed]])
            assert np.allclose(full @ full.T, np.eye(n + m))
            assert np.isclose(np.trace(excited @ excited.T) / n, 1 - transfer / n)

            rest = [row for row in range(m) if row not in rows]
            eraser = np.eye(m)[rows + rest]
            target = np.zeros((m, n))
            target[np.arange(rank), np.arange(rank)] = np.sqrt(eigenvalues)
            assert np.array_equal(eraser @ transfer_block, target)
        correct_probability = 0.0
        for label, unique in enumerate(private_rows):
            correct_probability += np.linalg.norm(states[label][unique, :])**2 / n / labels
            for other in range(labels):
                if other != label:
                    assert np.count_nonzero(states[other][unique, :]) == 0
        assert abs(correct_probability - exact_optimum(n, m, labels, transfer)) < 1e-12


def main():
    rng = np.random.default_rng(20261210)
    check_allocations(rng)
    check_energy_blocks(rng)
    print("Verified 100 integer allocations and 80 energy-preserving absorbers.")
    for beta_energy in (0.0, 0.25, math.log(2), math.log(2) + 0.6):
        ceiling = min(1.0, math.exp(beta_energy) / 2.0)
        rates = [thermal_record_capacity(n, 2, beta_energy) for n in (4, 12, 100, 400, 1600)]
        assert max(rates) <= ceiling + 1e-12
        print(f"βε={beta_energy:.6f}: " + ", ".join(f"{rate:.7f}" for rate in rates))
    n = 1600
    threshold = thermal_record_capacity(n, 2, math.log(2))
    leading_deficit = 3.0 / math.sqrt(4.0 * math.pi * n)
    assert abs(1.0 - threshold - leading_deficit) < 1e-4
    print("Verified the threshold scaling on the finite bath example.")


if __name__ == "__main__":
    main()
