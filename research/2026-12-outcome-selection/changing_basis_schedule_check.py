"""Verify exact heralded basis programming with changing spin axes."""
import math
from itertools import product

import cvxpy as cp
import numpy as np


def program(overlap):
    return np.array([[1.0, overlap], [0.0, math.sqrt(max(0.0, 1 - overlap**2))]])


def rotation(half_angle):
    return np.array([
        [math.cos(half_angle), -math.sin(half_angle)],
        [math.sin(half_angle), math.cos(half_angle)],
    ])


def optimum(overlap, total_half_angle):
    """Return the completion probability and unnormalized final overlap."""
    if total_half_angle == 0 or overlap == 0:
        return 1.0, overlap
    if total_half_angle >= math.pi / 2:
        return 1.0 - overlap, 0.0
    cosine = math.cos(total_half_angle)
    sine = math.sin(total_half_angle)
    if overlap * (cosine + sine) <= 1:
        return 1.0 - overlap * sine, overlap * cosine
    probability = (1.0 - overlap**2) / (2.0 * (1.0 - overlap * cosine))
    return probability, probability


def path_point(overlap, probability, endpoint, budget, used):
    """Intersect the straight optimal chord with the current radial angle."""
    fraction = overlap * math.sin(used) / (
        overlap * math.sin(used) + endpoint * math.sin(budget - used)
    )
    success_weight = 1.0 - fraction * (1.0 - probability)
    overlap_weight = (
        (1.0 - fraction) * overlap * math.cos(used)
        + fraction * endpoint * math.cos(budget - used)
    )
    return success_weight, overlap_weight / success_weight


def collective_sdp(overlap, angles):
    """Optimize a complex success Gram without the symmetry reduction."""
    change = np.array([[1.0]])
    for angle in angles:
        change = np.kron(change, rotation(angle))
    success = cp.Variable()
    retained = cp.Variable(len(change), complex=True)
    problem = cp.Problem(cp.Maximize(success), [
        cp.abs(retained) <= success,
        cp.norm(overlap * change - cp.diag(retained), 2) <= 1 - success,
    ])
    problem.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_feas=1e-9)
    assert problem.status in ("optimal", "optimal_inaccurate")
    return problem.value


def direct_povm(overlap, angle):
    """Optimize all three effects on the four-dimensional input."""
    settings = program(overlap)
    effects = [cp.Variable((4, 4), hermitian=True) for _ in range(2)]
    success = cp.Variable()
    constraints = [effect >> 0 for effect in effects]
    constraints.append(np.eye(4) - sum(effects) >> 0)
    for branch, basis in enumerate((np.eye(2), rotation(angle))):
        embedding = np.kron(settings[:, branch, None], np.eye(2))
        for outcome, effect in enumerate(effects):
            projector = np.outer(basis[:, outcome], basis[:, outcome])
            constraints.append(embedding.T @ effect @ embedding == success * projector)
            constraints.append(effect @ (embedding @ basis[:, 1 - outcome]) == 0)
    problem = cp.Problem(cp.Maximize(success), constraints)
    problem.solve(solver=cp.CLARABEL, tol_gap_abs=1e-9, tol_feas=1e-9)
    assert problem.status in ("optimal", "optimal_inaccurate")
    return problem.value


def construct_stage(overlap, next_overlap, probability, angle):
    """Build an isometry that leaves each recorded label in a public register."""
    old, new = program(overlap), program(next_overlap)
    prepared, marked = [], []
    for branch, basis in enumerate((np.eye(2), rotation(angle))):
        for label in range(2):
            prepared.append(np.kron(old[:, branch], basis[:, label]))
            marked.append(
                math.sqrt(probability) * np.kron(np.eye(2)[:, label], new[:, branch])
            )
    prepared, marked = np.column_stack(prepared), np.column_stack(marked)
    rejected_gram = prepared.T @ prepared - marked.T @ marked
    eigenvalues, eigenvectors = np.linalg.eigh(rejected_gram)
    assert min(eigenvalues) > -3e-12
    rejected = np.sqrt(np.maximum(eigenvalues, 0))[:, None] * eigenvectors.T
    isometry = np.vstack([marked, rejected]) @ np.linalg.inv(prepared)
    assert np.max(np.abs(isometry.T @ isometry - np.eye(4))) < 5e-9
    return isometry[:4].reshape(2, 2, 2, 2), isometry[4:].reshape(2, 2, 2, 2)


def check_causal_path(overlap, angles, budget, rng):
    probability, endpoint = optimum(overlap, budget)
    used, total, memory = 0.0, 1.0, overlap
    stages = []
    for angle in angles:
        used += angle
        weight, new_memory = path_point(overlap, probability, endpoint, budget, used)
        branch_probability = weight / total
        if memory < 1.0 - 1e-10:
            stage, _ = construct_stage(memory, new_memory, branch_probability, angle)
            for branch, basis in enumerate((np.eye(2), rotation(angle))):
                for label in range(2):
                    compressed = np.einsum(
                        "ijk,j->ik", stage[label], program(memory)[:, branch]
                    )
                    desired = math.sqrt(branch_probability) * np.outer(
                        program(new_memory)[:, branch], basis[:, label]
                    )
                    assert np.max(np.abs(compressed - desired)) < 5e-9
        stages.append(branch_probability)
        total, memory = weight, new_memory
    assert total >= probability - 1e-12
    assert abs(math.prod(stages) - total) < 2e-12

    # End early if the command schedule used less than the planned budget.
    final_keep = probability / total
    vector = rng.normal(size=2**len(angles)) + 1j * rng.normal(size=2**len(angles))
    vector /= np.linalg.norm(vector)
    for branch in range(2):
        word_probability_sum = 0.0
        for word in product(range(2), repeat=len(angles)):
            eigenvector = np.array([1.0])
            for angle, label in zip(angles, word):
                eigenvector = np.kron(eigenvector, rotation(branch * angle)[:, label])
            word_probability_sum += abs(np.vdot(eigenvector, vector))**2 * total * final_keep
        assert abs(word_probability_sum - probability) < 5e-12


def check_decline_disturbance(rng):
    for _ in range(24):
        overlap = rng.uniform(0.15, 0.95)
        angle = rng.uniform(0.05, 1.4)
        success, endpoint = optimum(overlap, angle)
        _, rejected = construct_stage(overlap, endpoint / success, success, angle)
        recovery, _ = np.linalg.qr(rng.normal(size=(4, 4)))
        recovered = (recovery @ rejected.reshape(4, 4)).reshape(2, 2, 2, 2)
        deviations = []
        for branch in range(2):
            kraus = np.einsum("abjk,j->abk", recovered, program(overlap)[:, branch])
            traces = np.einsum("aba->b", kraus) / math.sqrt(1.0 - success)
            entanglement_fidelity = np.linalg.norm(traces)**2 / 4.0
            deviations.append(math.sqrt(2.0 * (1.0 - math.sqrt(entanglement_fidelity))))
        required = math.sin(angle) * max(0.0, overlap / (1.0 - success) - 1.0)
        assert sum(deviations) >= required - 1e-12


def main():
    rng = np.random.default_rng(20261210)
    worst_discrepancy = 0.0
    for _ in range(25):
        angles = rng.uniform(0.01, 1.45, size=rng.integers(1, 4))
        overlap = rng.uniform(0.02, 0.98)
        predicted, _ = optimum(overlap, sum(angles))
        numerical = collective_sdp(overlap, angles)
        worst_discrepancy = max(worst_discrepancy, abs(predicted - numerical))
    for overlap, angle in ((0.2, 0.21), (0.8, 0.17), (0.97, 0.42), (0.7, 1.56)):
        predicted, _ = optimum(overlap, angle)
        actual = direct_povm(overlap, angle)
        worst_discrepancy = max(worst_discrepancy, abs(predicted - actual))
    assert worst_discrepancy < 2e-7

    for index in range(72):
        overlap = rng.uniform(0.1, 0.94)
        budget = rng.uniform(0.08, 1.5)
        used = budget if index % 2 else budget * rng.uniform(0.2, 0.96)
        angles = rng.dirichlet(np.full(rng.integers(2, 6), 3.0)) * used
        check_causal_path(overlap, angles, budget, rng)
    print(f"29 unrestricted numerical optimizations, max error {worst_discrepancy:.2g}.")
    print("72 complete or early-stop causal isometry chains checked.")
    check_decline_disturbance(rng)
    rate, _ = optimum(0.8, math.radians(10))
    required = math.sin(math.radians(10)) * (0.8 / (1.0 - rate) - 1.0)
    print(f"24 decline-channel checks. Near-axis example fidelity cap: {(1 - required**2 / 8)**2:.8f}.")
    for count in (1, 3, 6, 9):
        rate, overlap_weight = optimum(0.8, count * math.radians(10))
        print(f"{count} spins: success {rate:.8f}, remaining overlap {overlap_weight / rate:.8f}")


if __name__ == "__main__":
    main()
