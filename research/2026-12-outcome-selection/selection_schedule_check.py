"""Verify correlated event schedules, clock removal and identical phase processes."""

from itertools import combinations, product

import numpy as np


def subset_indices(size):
    return [set(combo) for count in range(size + 1) for combo in combinations(range(size), count)]


def schedule_example(size):
    subsets = subset_indices(size)
    hits = np.array([[int(index in subset) for index in range(size)] for subset in subsets])
    no_hit_test = np.array([np.prod(1-hits[:, sorted(test)], axis=1) for test in subsets])
    even_schedule = 2**(1-size) * (hits.sum(axis=1) % 2 == 0)
    odd_schedule = 2**(1-size) * (hits.sum(axis=1) % 2 == 1)
    even_visibilities = no_hit_test @ even_schedule
    odd_visibilities = no_hit_test @ odd_schedule
    np.testing.assert_allclose(even_visibilities[:-1], odd_visibilities[:-1])
    assert np.isclose(even_visibilities[-1] - odd_visibilities[-1], 2**(1-size))
    assert np.linalg.matrix_rank(no_hit_test[:-1]) == 2**size - 1

    recovered = []
    for hit in subsets:
        unhit = set(range(size)) - hit
        probability = sum((-1)**len(extra) * even_visibilities[subsets.index(unhit | extra)]
                          for extra in subsets if extra <= hit)
        recovered.append(probability)
    np.testing.assert_allclose(recovered, even_schedule)
    if size == 3:
        third = (hits[:, 0] == 0) & (hits[:, 1] == 0) & (hits[:, 2] == 1)
        assert np.isclose(even_schedule[third].sum(), 0) and np.isclose(odd_schedule[third].sum(), 0.25)
        print("Three slots: equal proper-subset tests, but survival 1/4 versus 0 and third-slot first event 0 versus 1/4")
    return hits, even_schedule


def verify_clock_removal():
    x = np.array([[0, 1], [1, 0]])
    identity = np.eye(2)
    gains = (0.1, 0.1, 0.3)
    single_survival = 0.6
    joint_survival = gains[2] / (1 - (gains[0] + gains[1]) / single_survival)
    operators = [np.kron(x, identity), np.kron(identity, x), np.kron(x, x)]
    observed = (np.eye(4) + sum(gain * term for gain, term in zip(gains, operators, strict=True))) / 2
    assert np.linalg.eigvalsh(observed)[0] >= 0

    z = np.diag([1, -1])
    z_first, z_second = np.kron(z, identity), np.kron(identity, z)

    def pinch(matrix, phase):
        return (matrix + phase @ matrix @ phase) / 2

    for shared, should_pass in [(single_survival**2, False), (joint_survival, True), (0.5, True)]:
        survivors = [single_survival, single_survival, shared]
        recalibrated = sum((gain/factor) * term for gain, factor, term in zip(gains, survivors, operators, strict=True))
        underlying = (np.eye(4) + recalibrated) / 2
        outcomes = np.linalg.eigvalsh(underlying)
        positive_effect = outcomes[0] >= -1e-12 and outcomes[-1] <= 1 + 1e-12
        assert positive_effect == should_pass
        once = single_survival - shared
        both = 1 - 2 * single_survival + shared
        first, second = pinch(underlying, z_first), pinch(underlying, z_second)
        restored = shared * underlying + once * (first + second) + both * pinch(first, z_second)
        np.testing.assert_allclose(restored, observed, atol=1e-12)
    phase_pair = z_first @ z_second
    phase_response = [0.8 * operator + 0.2 * phase_pair @ operator @ phase_pair for operator in operators]
    response_gains = [np.trace(operator @ response).real / 4
                      for operator, response in zip(operators, phase_response, strict=True)]
    np.testing.assert_allclose(response_gains, [single_survival, single_survival, 1])
    print(f"Correlated clock example: joint survival must be at least {joint_survival:.2f}; independence gives {single_survival**2:.2f}")


def verify_interrupted_equivalence(hits, schedule):
    identity = np.eye(2)
    z = np.diag([1, -1])
    path_projections = [np.diag([1, 0]), np.diag([0, 1])]
    rng = np.random.default_rng(1126)
    # Two-qubit state and arbitrary rotations coupling the path to retained memory.
    vector = rng.normal(size=4) + 1j * rng.normal(size=4)
    vector /= np.linalg.norm(vector)
    initial = np.outer(vector, vector.conj())
    controls = [np.linalg.qr(rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)))[0] for _ in range(3)]
    # Insert a selected intermediate outcome, so the comparison includes a conditional test.
    controls[1] = np.diag([1, 0, 0, 0]) @ controls[1]
    controlled_maps = [[np.kron(operator, identity) for operator in operators]
                       for operators in (path_projections, [identity / np.sqrt(2), z / np.sqrt(2)])]
    results = []
    for clock_maps in controlled_maps:
        result = np.zeros((4, 4), dtype=complex)
        for flags, probability in zip(hits, schedule, strict=True):
            state = initial
            for flag, control in zip(flags, controls, strict=True):
                if flag:
                    state = sum(operator @ state @ operator.conj().T for operator in clock_maps)
                state = control @ state @ control.conj().T
            result += probability * state
        results.append(result)
    np.testing.assert_allclose(*results, atol=1e-12)
    assert 0 < results[0].trace().real < 1
    print("Projective hits and phase ticks agree under memory coupling and a selected intervention")


def verify_refinement_example():
    # Bernoulli occupation of fine bins from an ordinary finite-rate Poisson clock.
    rate = 1.7
    for bins in (2, 16, 1024):
        survival = np.exp(-rate / bins)
        assert np.isclose(survival**bins, np.exp(-rate))
        assert bins * (1 - survival) <= rate


def main():
    hits, schedule = schedule_example(3)
    for size in (4, 5):
        schedule_example(size)
    verify_clock_removal()
    verify_interrupted_equivalence(hits, schedule)
    verify_refinement_example()


if __name__ == '__main__':
    main()
