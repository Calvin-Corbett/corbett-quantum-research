"""Check nested finite restrictions and the control cost at a rank increase."""

import numpy as np
from scipy.linalg import eigh


def root(matrix):
    values, vectors = eigh(matrix)
    assert min(values) > -5e-10
    values = np.where(values > 1e-12, values, 0)
    return (vectors * np.sqrt(values)) @ vectors.conj().T


def overlap(field, duration):
    norm = np.sum(abs(field)**2, axis=0)
    return np.exp(duration * (field.conj().T @ field - (norm[:, None] + norm[None, :]) / 2))


def prefix_step(vectors, cumulative, target, previous):
    n = len(target)
    dimension = vectors.shape[0]
    identity = np.eye(dimension)
    residual = root(identity - np.sum(cumulative, axis=0))
    active = residual @ vectors
    inverse = np.linalg.pinv(active, rcond=1e-10)
    increments = target - previous
    active_effects = [
        increments[i] * np.outer(inverse[i].conj(), inverse[i]) for i in range(n)
    ]
    # Nonzero increments can be declared only if the specified Gram slack is positive.
    assert np.linalg.eigvalsh(identity - np.sum(active_effects, axis=0)).min() > -2e-9
    new_effects = [
        old + residual @ effect @ residual for old, effect in zip(cumulative, active_effects)
    ]
    new_residual = root(identity - np.sum(new_effects, axis=0))
    inverse_residual = np.linalg.pinv(residual, rcond=1e-10)
    projector = inverse_residual @ residual
    kraus = [
        root(new - old) @ inverse_residual for new, old in zip(new_effects, cumulative)
    ]
    no_mark = new_residual @ inverse_residual
    total = no_mark.conj().T @ no_mark + sum(k.conj().T @ k for k in kraus)
    np.testing.assert_allclose(total, projector, atol=3e-8)
    for label, effect in enumerate(new_effects):
        wanted = np.zeros((n, n))
        wanted[label, label] = target[label]
        np.testing.assert_allclose(vectors.conj().T @ effect @ vectors, wanted, atol=3e-9)
    return new_effects


def check_nested_grids(rng):
    checked = 0
    for _ in range(24):
        branches = 3
        weights = rng.dirichlet(np.ones(branches) * 3)
        vectors = np.sqrt(weights)[None, :]
        cumulative = [np.zeros((1, 1)) for _ in weights]
        previous = np.zeros_like(weights)
        for cell in range(3):
            field = rng.normal(size=(2, branches)) + 1j * rng.normal(size=(2, branches))
            segment = root(overlap(field, rng.uniform(0.1, 0.5)))
            vectors = np.column_stack([
                np.kron(vectors[:, j], segment[:, j]) for j in range(branches)
            ])
            cumulative = [np.kron(effect, np.eye(branches)) for effect in cumulative]
            gram = vectors.conj().T @ vectors
            if cell == 1:
                target = previous  # A flat interval in the cumulative schedule.
            else:
                target = np.linalg.eigvalsh(gram).min() * np.array([0.3, 0.5, 0.6])
            np.testing.assert_array_less(-1e-12, target - previous)
            cumulative = prefix_step(vectors, cumulative, target, previous)
            previous = target
            checked += 1

    for damping in rng.uniform(0.4, 2, size=16):
        # A boundary schedule is still reachable on a finite grid.
        vectors = np.array([[1, 1]]) / np.sqrt(2)
        cumulative = [np.zeros((1, 1)) for _ in range(2)]
        previous = np.zeros(2)
        field = np.array([[1, -1]]) * np.sqrt(damping / 2)
        for cell in range(2):
            segment = root(overlap(field, 0.2))
            vectors = np.column_stack([np.kron(vectors[:, j], segment[:, j]) for j in range(2)])
            cumulative = [np.kron(effect, np.eye(2)) for effect in cumulative]
            target = np.ones(2) * (1 - np.exp(-damping * (cell + 1) * 0.2)) / 2
            cumulative = prefix_step(vectors, cumulative, target, previous)
            previous = target
            checked += 1
    return checked


def check_growth_and_split(rng):
    count = 72
    for _ in range(count):
        damping = rng.uniform(0.2, 3)
        split = rng.uniform(0.05, 0.95)
        time = rng.uniform(0.02, 3)
        survival = np.exp(-split * damping * time)
        leftover_overlap = np.exp(-(1 - split) * damping * time)
        unresolved = survival * np.array([[1, leftover_overlap], [leftover_overlap, 1]]) / 2
        np.testing.assert_allclose(unresolved[0, 1], np.exp(-damping * time) / 2)
        np.testing.assert_allclose(1 - unresolved.trace(), 1 - survival)

        difference = np.array([1, -1]) / np.sqrt(2)
        leftover_amplitude = difference * np.sqrt((1 - split) * damping / 2)
        growth_rate = ((1 - split) * damping) / 2
        np.testing.assert_allclose(abs(leftover_amplitude @ difference)**2, growth_rate)
        startup = 1e-8
        new_eigenvalue = (
            -np.exp(-split * damping * startup)
            * np.expm1(-(1 - split) * damping * startup) / 2
        )
        np.testing.assert_allclose(new_eigenvalue / startup, growth_rate, rtol=4e-8)

        # If every unresolved vector has bounded derivative B, the new eigenvalue
        # of its Gram matrix cannot grow faster than B^2 times elapsed time squared.
        required = np.sqrt(new_eigenvalue) / startup
        conservative_bound = np.sqrt(growth_rate / startup) * (1 - 4e-8)
        assert required >= conservative_bound
    return count


def main():
    rng = np.random.default_rng(190)
    count = check_nested_grids(rng) + check_growth_and_split(rng)
    print(f"{count} checks passed (nested instruments, rank growth, and direct optical splitting).")
    print("A 50% split at Gamma=1 gives unresolved rank-growth slope 0.25.")


if __name__ == "__main__":
    main()
