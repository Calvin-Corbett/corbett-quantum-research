"""Derive numerical event bounds from published resonant-exchange process fidelities."""

from math import sqrt

import numpy as np


D = 4
LOGICAL = (1, 2)


def exchange(transfer):
    u = np.eye(D, dtype=complex)
    u[1, 1] = u[2, 2] = sqrt(1 - transfer)
    u[1, 2] = u[2, 1] = -1j * sqrt(transfer)
    return u


def basis_vector(index):
    return np.eye(D, dtype=complex)[:, index]


def process_fidelity(operators, target, basis):
    return sum(abs(np.trace((target.conj().T @ k)[np.ix_(basis, basis)]))**2
               for k in operators) / len(basis)**2


def bounds(full_fidelity, target_transfer):
    logical_lower = max(0., 2 * sqrt(full_fidelity) - 1)**2
    event_upper = min(1., 2 * (1 - logical_lower))
    confined_upper = 1 - max(0., sqrt(1 + 8 * full_fidelity) - 2)**2
    transfer_lower = max(0., sqrt(target_transfer * logical_lower)
                         - sqrt((1 - target_transfer) * (1 - logical_lower)))**2
    return logical_lower, event_upper, confined_upper, transfer_lower


def verify_flagged_instruments():
    rng = np.random.default_rng(129022)
    checks = 0
    for target_transfer in (0, 0.2, 0.5, 0.8, 1):
        target = exchange(target_transfer)
        for _ in range(32):
            event_a, event_b = rng.uniform(size=2)
            event_rates = np.array([0, event_a, event_b, 0])
            survivor_unitary = exchange(rng.uniform())
            no_event = survivor_unitary @ np.diag(np.sqrt(1 - event_rates))
            events = []
            for axis in LOGICAL:
                response = rng.normal(size=D) + 1j * rng.normal(size=D)
                response /= np.linalg.norm(response)
                events.append(sqrt(event_rates[axis]) * np.outer(response, basis_vector(axis)))
            operators = [no_event, *events]
            assert np.allclose(sum(k.conj().T @ k for k in operators), np.eye(D))
            probability = (event_a + event_b) / 2
            logical_fidelity = process_fidelity(operators, target, LOGICAL)
            full_fidelity = process_fidelity(operators, target, tuple(range(D)))
            actual_transfer = sum(abs(k[1, 2])**2 + abs(k[2, 1])**2 for k in operators) / 2
            logical_floor, event_cap, narrower_cap, transfer_floor = bounds(
                full_fidelity, target_transfer)
            assert logical_floor <= logical_fidelity + 1e-13
            assert probability <= min(event_cap, narrower_cap) + 1e-13
            assert actual_transfer >= transfer_floor - 1e-13
            assert logical_fidelity <= 1 - probability/2 + 1e-13
            unflagged_swap = (abs(no_event[1, 2])**2 + abs(no_event[2, 1])**2) / 2
            overlap_bound = probability/2 + (sqrt(target_transfer * unflagged_swap)
                + sqrt((1 - target_transfer) * (1 - probability - unflagged_swap)))**2
            assert logical_fidelity <= overlap_bound + 1e-13
            if target_transfer == 0.5 and logical_fidelity >= 0.5:
                assert unflagged_swap + 1e-13 >= 0.5 - sqrt(
                    logical_fidelity * (1 - logical_fidelity))
            if target_transfer == 1:
                assert unflagged_swap + 1e-13 >= 2 * logical_fidelity - 1
            checks += 1
    print(f"{checks} arbitrary flagged-instrument controls passed")


def verify_sharp_bound_and_specific_exchange():
    checks = 0
    for r in (0, 0.01, 0.2, 0.25, 0.5, 0.85, 0.99, 1):
        u = exchange(r)
        for q in (0, 0.01, 0.2, 0.5, 0.9, 1):
            weights = (1, sqrt(1 - q), sqrt(1 - q), 1)
            survivor = u @ np.diag(weights)
            events = [sqrt(q) * np.outer(u[:, j], basis_vector(j)) for j in LOGICAL]
            f = process_fidelity([survivor, *events], u, tuple(range(D)))
            expected = (1 + sqrt(1 - q))**2 / 4 + q / 8
            assert np.isclose(f, expected, atol=1e-13)
            assert np.isclose(bounds(f, r)[2], q, atol=1e-13)
            checks += 1

        separate_numbers = [np.diag([1, sqrt(1 - r), sqrt(1 - r), 1])]
        separate_numbers += [-1j * sqrt(r) * np.outer(basis_vector(3 - j), basis_vector(j))
                             for j in LOGICAL]
        f = process_fidelity(separate_numbers, u, tuple(range(D)))
        assert np.isclose(f, 1 - r + 3*r*r/8, atol=1e-13)
        checks += 1
    print(f"{checks} tight-bound and exact exchange-instrument controls passed")


def published_points():
    studies = (("Salathe half exchange", 0.978, 0.5),
               ("Salathe full exchange", 0.953, 1.0),
               ("Dewes half exchange", 0.900, 0.5))
    for label, fidelity, transfer in studies:
        logical, event, narrowed, swapped = bounds(fidelity, transfer)
        still_coherent = (2 * logical - 1 if transfer == 1 else
                          0.5 - sqrt(logical * (1 - logical)))
        assert still_coherent > 0
        print(f"{label}: logical>={logical:.8f}, event<={event:.8f}, "
              f"confined-event<={narrowed:.8f}, swapped>={swapped:.8f}, "
              f"unflagged-swaps>={still_coherent:.8f}")


if __name__ == "__main__":
    verify_flagged_instruments()
    verify_sharp_bound_and_specific_exchange()
    published_points()
