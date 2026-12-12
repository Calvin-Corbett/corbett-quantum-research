"""Check finite ready-memory costs and a matched detector record control."""

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import rel_entr, xlogy


def binary_relative_entropy(p, q):
    return rel_entr(p, q) + rel_entr(1 - p, 1 - q)


def ready_cost(dimension, labels, target):
    best = np.inf
    for private in range(1, dimension // labels + 1):
        rank = dimension - (labels - 1) * private
        baseline = private / rank
        cost = np.log(dimension / rank) + binary_relative_entropy(max(target, baseline), baseline)
        best = min(best, cost)
    return best


def cost_by_rank(dimension, labels, target):
    # Make an independent rank sweep, and choose the probability assigned to the
    # private slots numerically instead of assuming the optimum group weight.
    best = np.inf
    for rank in range(1, dimension):
        slots = min(rank, (dimension - rank) // (labels - 1))
        if slots == 0:
            continue
        if slots == rank:
            best = min(best, np.log(dimension / rank))
            continue

        def divergence(mass):
            return xlogy(mass, dimension * mass / slots) + xlogy(1 - mass, dimension * (1 - mass) / (rank - slots))

        if target < 1:
            solution = minimize_scalar(divergence, bounds=(target, 1), method="bounded",
                                       options={"xatol": 1e-13})
            best = min(best, solution.fun)
        best = min(best, divergence(target), divergence(1))
    return best


def check_frontier():
    rng = np.random.default_rng(12)
    for dimension, labels in ((2, 2), (4, 2), (5, 2), (5, 3), (13, 3), (11, 5), (18, 3)):
        for target in (.0001, .12, .35, .51, .73, .95, 1.):
            predicted = ready_cost(dimension, labels, target)
            assert predicted >= target * np.log(labels) - 2e-14
            np.testing.assert_allclose(predicted, cost_by_rank(dimension, labels, target), atol=2e-12)

        for _ in range(24):
            rank = rng.integers(1, dimension)
            spectrum = np.sort(rng.dirichlet(np.ones(rank)))[::-1]
            slots = min(rank, (dimension - rank) // (labels - 1))
            if slots > 0:
                achievable = min(spectrum[:slots].sum(), 1.)
                cost = np.sum(xlogy(spectrum, dimension * spectrum))
                assert cost >= ready_cost(dimension, labels, achievable) - 2e-14

    print("Checked the exact finite-dimensional preparation frontier by a rank sweep and varied spectra.")
    print(f"Binary four-state memory: onset cost {ready_cost(4, 2, .0001):.7f},"
          f" half-yield cost {ready_cost(4, 2, .5):.7f}, full-yield cost {ready_cost(4, 2, 1.):.7f} in kT units.")


def check_matched_memory(labels, slots, common):
    dimension = labels * slots + common
    ready_fraction = labels * slots / dimension
    operators = []
    flags = []
    for label in range(labels):
        permutation = np.r_[((np.arange(labels * slots) + label * slots) % (labels * slots)),
                            np.arange(labels * slots, dimension)]
        operators.append(np.eye(dimension)[:, permutation])
        diagonal = np.zeros(dimension)
        diagonal[label * slots:(label + 1) * slots] = 1.
        flags.append(np.diag(diagonal))
    flags.append(np.eye(dimension) - sum(flags))

    for error in (0., .02, .23, (labels - 1) / labels):
        private = np.full(labels * slots, labels * error / ((labels - 1) * dimension))
        private[:slots] = labels * (1 - error) / dimension
        population = np.r_[private, np.full(common, 1 / dimension)]
        ready = np.diag(population)
        outcomes = [unitary @ ready @ unitary.T for unitary in operators]
        np.testing.assert_allclose(sum(outcomes) / labels, np.eye(dimension) / dimension)

        flags_given_branch = np.array([[np.trace(flag @ outcome) for flag in flags] for outcome in outcomes])
        for label, probabilities in enumerate(flags_given_branch):
            assert probabilities[label] > 0
            np.testing.assert_allclose(probabilities[label], ready_fraction * (1 - error))
            np.testing.assert_allclose(probabilities[-1], 1 - ready_fraction)

        # Coherence and conditioned coherence for silence are identical for every error setting.
        for j in range(labels):
            for k in range(j):
                meter = operators[j] @ ready @ operators[k].T
                np.testing.assert_allclose(np.trace(meter), 1 - ready_fraction, atol=1e-14)
                np.testing.assert_allclose(np.trace(flags[-1] @ meter), 1 - ready_fraction, atol=1e-14)
                recovered = operators[j].T @ meter @ operators[k]
                np.testing.assert_allclose(recovered, ready, atol=1e-14)
                # A branch projection in any private sector kills its contribution.
                threshold_echo = operators[j].T @ flags[-1] @ meter @ flags[-1] @ operators[k]
                np.testing.assert_allclose(np.trace(threshold_echo), 1 - ready_fraction, atol=1e-14)

        prep = np.sum(xlogy(population, dimension * population))
        binary_entropy = -xlogy(error, error) - xlogy(1 - error, 1 - error)
        expected = ready_fraction * (np.log(labels) - binary_entropy - error * np.log(labels - 1))
        np.testing.assert_allclose(prep, expected, atol=2e-15)

    print(f"{labels} labels: matched count probability and decoherence {ready_fraction:.6f};"
          " ideal reversal restores all branch coherence.")
    admixture = .2
    predicted_exactness_rule = 1.
    affine_prediction = (1 - admixture) * (1 - ready_fraction) + admixture
    np.testing.assert_allclose(predicted_exactness_rule - affine_prediction,
                               (1 - admixture) * ready_fraction)


if __name__ == "__main__":
    check_frontier()
    for architecture in ((2, 1, 2), (3, 3, 2), (4, 2, 0)):
        check_matched_memory(*architecture)
