"""Check phase memory and exact two-photon readout."""

from math import comb

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson


def state(n, p, phase):
    return np.array([np.sqrt(comb(n, k) * p**k * (1 - p)**(n - k)) * phase**k
                     for k in range(n + 1)])


def projector(vector):
    return np.outer(vector, vector.conjugate())


def reciprocal(vectors):
    _, _, right = np.linalg.svd(np.array(vectors).conjugate())
    return right[-1].conjugate()


def check_effects():
    rng = np.random.default_rng(20261215)
    for p, delta in rng.uniform([.05, .05], [.95, 1.52], size=(80, 2)):
        phases = [np.exp(1j * delta), np.exp(-1j * delta)]
        phases += [-z for z in phases]
        for n in (0, 1):
            vectors = [state(n, p, z) for z in phases[:2]]
            assert np.linalg.matrix_rank(vectors) == n + 1

        two = [state(2, p, z) for z in phases]
        reciprocal_two = [reciprocal(two[2:]), reciprocal(two[:2])]
        summed = sum(projector(vector) for vector in reciprocal_two)
        joint = [projector(vector) / np.linalg.eigvalsh(summed)[-1] for vector in reciprocal_two]
        probability = np.array([[np.vdot(vector, e @ vector).real for e in joint] for vector in two])
        numerator = 8 * (p * (1 - p) * np.cos(delta))**2
        joint_formula = numerator / (p**2 + (1 - p)**2)
        np.testing.assert_allclose(probability, [[joint_formula, 0]] * 2 + [[0, joint_formula]] * 2,
                                   atol=1e-13)

        one = [state(1, p, z) for z in phases]
        tests = [projector(reciprocal([vector])) for vector in one]
        first_weight = 1 / np.linalg.eigvalsh(sum(tests))[-1]
        one_photon_probs = np.array([[np.vdot(vector, effect @ vector).real for effect in tests]
                                     for vector in one])
        sequential = 2 * first_weight * np.concatenate(
            (np.prod(one_photon_probs[:2, 2:], axis=1), np.prod(one_photon_probs[2:, :2], axis=1)))
        np.testing.assert_allclose(sequential, numerator / max(p, 1 - p), atol=1e-13)
        assert sequential[0] <= joint_formula + 1e-14
        assert np.linalg.matrix_rank([np.kron(one[i], one[j])
                                      for i in (0, 1) for j in (0, 1)]) == 4
        assert np.linalg.matrix_rank([np.kron(one[i], one[i]) for i in (0, 1)]) == 2
    print("Checked joint and sequential effects, and persistent and refreshed supports, in 80 cases.")


def survival(mean, success):
    factor = np.sqrt(1 - success)
    return np.exp(-mean) * (np.cosh(mean * factor) + np.sinh(mean * factor) / factor)


def check_clocks():
    counts = np.arange(100)
    for mean in (.1, .5, 1, 4, 14):
        for success in (.16, .45, .75, .98):
            direct = poisson.pmf(counts, mean) @ (1 - success)**(counts // 2)
            np.testing.assert_allclose(direct, survival(mean, success), atol=1e-14)
    waiting_mean = quad(lambda t: survival(t, .75), 0, 100)[0]
    np.testing.assert_allclose(waiting_mean, 2 / .75, atol=1e-12)
    mean = 1
    for cells in (2, 8, 128, 1024):
        collision = -np.expm1(cells * (np.log1p(mean / cells) - mean / cells))
        assert collision <= mean**2 / (2 * cells)
    no_exact = survival(1, .75)
    print(f"One expected photon: exact yield {1-no_exact:.8f}, "
          f"first-photon echo {np.exp(-2):.8f}, exact-mark echo {no_exact**2:.8f}.")


if __name__ == "__main__":
    check_effects()
    check_clocks()
