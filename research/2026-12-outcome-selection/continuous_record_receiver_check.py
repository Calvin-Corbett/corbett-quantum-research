"""Check a continuous scattering receiver for specified irreversible records."""

from math import log, sqrt

import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh, null_space, solve_sylvester


def embed(field, vectors, rates):
    channels, branches = field.shape
    active = vectors.shape[0]
    memory = active + 1
    incoming_channels = channels + branches
    arrivals = np.zeros((incoming_channels * memory, branches), dtype=complex)
    marks = np.zeros_like(arrivals)
    for j in range(branches):
        arrivals[:, j] = np.kron(
            np.r_[field[:, j], np.zeros(branches)],
            np.r_[vectors[:, j], 0],
        )
        marks[(channels + j) * memory + active, j] = sqrt(rates[j])
    return arrivals, marks


def route_kernel(arrivals, marks, vectors):
    kernel = null_space(vectors)
    size = arrivals.shape[0]
    if not kernel.size:
        return np.eye(size)
    source = arrivals @ kernel
    target = marks @ kernel
    np.testing.assert_allclose(source.conj().T @ source, target.conj().T @ target, atol=8e-13)
    left, singular, right = np.linalg.svd(source, full_matrices=False)
    rank = np.count_nonzero(singular > 1e-10)
    if rank == 0:
        return np.eye(size)
    source_frame = left[:, :rank]
    target_frame = (target @ right.conj().T[:, :rank]) / singular[:rank]
    source_frame = np.column_stack((source_frame, null_space(source_frame.conj().T)))
    target_frame = np.column_stack((target_frame, null_space(target_frame.conj().T)))
    route = target_frame @ source_frame.conj().T
    np.testing.assert_allclose(route.conj().T @ route, np.eye(size), atol=8e-13)
    np.testing.assert_allclose(route @ source, target, atol=8e-13)
    return route


def receiver_controls(field, vectors, derivative, rates):
    arrivals, marks = embed(field, vectors, rates)
    scatter = route_kernel(arrivals, marks, vectors)
    inverse = np.linalg.pinv(vectors)
    coupling = (marks - scatter @ arrivals) @ inverse
    energy = np.sum(abs(field)**2, axis=0)
    remainder = (
        derivative + 0.5 * vectors * energy
        + 0.5 * coupling.conj().T @ coupling @ vectors
        + coupling.conj().T @ scatter @ arrivals
    )
    hamiltonian = 1j * remainder @ inverse
    np.testing.assert_allclose(hamiltonian, hamiltonian.conj().T, atol=9e-13)
    np.testing.assert_allclose(-1j * hamiltonian @ vectors, remainder, atol=9e-13)
    np.testing.assert_allclose(coupling @ vectors + scatter @ arrivals, marks, atol=9e-13)
    return scatter, coupling, hamiltonian


def regular_path(field, weights, strength, time):
    squared = np.sum(abs(field)**2, axis=0)
    exponent = field.conj().T @ field - 0.5 * (squared[:, None] + squared[None, :])
    gram = np.sqrt(weights[:, None] * weights[None, :]) * np.exp(time * exponent)
    declared = np.diag(weights * strength * (1 - np.exp(-time)))
    rate = weights * strength * np.exp(-time)
    slack = gram - declared
    derivative = exponent * gram - np.diag(rate)
    values, basis = eigh(slack)
    if min(values) <= 0:
        return None
    vectors = (basis * np.sqrt(values)) @ basis.conj().T
    return vectors, solve_sylvester(vectors, vectors, derivative), rate


def check_regular(rng):
    count = 0
    while count < 70:
        fields = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
        weights = rng.dirichlet(np.ones(3))
        strength = rng.uniform(0.005, 0.1, size=3)
        candidate = regular_path(fields, weights, strength, rng.uniform(0.1, 3))
        if candidate is None:
            continue
        receiver_controls(fields, *candidate)
        count += 1
    return count


def binary_optimum(time, amplitude):
    damping = 2 * amplitude**2
    vectors = np.array([[1.0, 1.0]]) * np.exp(-damping * time / 2) / sqrt(2)
    return vectors, -damping * vectors / 2, np.full(2, damping * abs(vectors[0, 0])**2)


def ternary_compromise(time):
    p, q = 25 / 43, 9 / 43
    fixed = 0.193181304032
    b, c = sqrt(p * q) * np.exp(-time), q * np.exp(-4 * time)
    same, opposite = sqrt((fixed + c) / 2), sqrt((fixed - c) / 2)
    center = b / same
    same_derivative, opposite_derivative = -c / same, c / opposite
    center_derivative = -center - center * same_derivative / same
    vectors = np.array([[center, same, same], [0, opposite, -opposite]])
    derivative = np.array([
        [center_derivative, same_derivative, same_derivative],
        [0, opposite_derivative, -opposite_derivative],
    ])
    rates = np.array([-2 * center * center_derivative, 0, 0])
    return vectors, derivative, rates


def check_rank_deficient(rng):
    for _ in range(50):
        amplitude = rng.uniform(0.25, 2)
        receiver_controls(np.array([[amplitude, -amplitude]]), *binary_optimum(0, amplitude))
    first, second = -log(33 / 40), -log(3 / 4)
    fields = np.array([[0, sqrt(2), -sqrt(2)]])
    for time in np.linspace(first, second, 61):
        receiver_controls(fields, *ternary_compromise(time))
    return 111


def check_trajectory():
    """Integrate the physical no-count generator for a rank-two schedule."""
    fields = np.array([[0, sqrt(2), -sqrt(2)]])
    start, end = -log(33 / 40), -log(3 / 4)
    predicted, _, _ = ternary_compromise(start)
    squared = (fields**2).sum(axis=0)

    def derivative(time, flattened):
        vectors = flattened.reshape(predicted.shape)
        known, target, rates = ternary_compromise(time)
        scatter, coupling, hamiltonian = receiver_controls(fields, known, target, rates)
        incident, _ = embed(fields, vectors, rates)
        generator = -1j * hamiltonian - coupling.conj().T @ coupling / 2
        drift = generator @ vectors - vectors * squared / 2
        drift -= coupling.conj().T @ scatter @ incident
        return drift.ravel()

    endpoints = np.linspace(start, end, 31)
    solution = solve_ivp(
        derivative, (start, end), predicted.astype(complex).ravel(),
        t_eval=endpoints, rtol=1e-10, atol=1e-12, max_step=(end - start) / 50,
    )
    assert solution.success
    for time, numeric in zip(endpoints, solution.y.T, strict=True):
        exact, _, _ = ternary_compromise(time)
        np.testing.assert_allclose(numeric.reshape(exact.shape), exact, atol=1e-11)
    return len(endpoints)


def main():
    rng = np.random.default_rng(783)
    count = check_regular(rng) + check_rank_deficient(rng) + check_trajectory()
    print(f"{count} checks passed (Gram controls, rank-deficient schedules, and continuous trajectory).")
    print("The exact rank-one binary receiver starts at time zero; rank-two compromise integrates continuously.")


if __name__ == "__main__":
    main()
