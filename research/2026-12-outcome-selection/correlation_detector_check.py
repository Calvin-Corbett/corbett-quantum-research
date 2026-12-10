"""Check a detector whose source label is carried by the parity of local readouts."""

from itertools import product

import numpy as np
from scipy.integrate import quad
from scipy.linalg import sqrtm
from scipy.special import roots_hermitenorm


X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
I = np.eye(2)
RNG = np.random.default_rng(17)


def tensor(operators):
    result = np.array([[1]])
    for operator in operators:
        result = np.kron(result, operator)
    return result


def cats(n):
    plus = np.zeros(2**n)
    plus[[0, -1]] = 1 / np.sqrt(2)
    return plus, tensor([I] * (n - 1) + [Z]) @ plus


def local_effect(axis, value, u=1.0):
    return (I + value * u * axis) / 2


def outcome_probability(state, effect):
    return np.vdot(state, effect @ state).real


def run():
    checks = 0
    for n in range(2, 6):
        plus, minus = cats(n)
        for values in product((-1, 1), repeat=n):
            axes = [X] * n
            effects = [local_effect(axis, value) for axis, value in zip(axes, values)]
            full = tensor(effects)
            parity = np.prod(values)
            for label, state in zip((1, -1), (plus, minus)):
                assert np.isclose(outcome_probability(state, full),
                                  (1 + label * parity) / 2**n)
                checks += 1

            for k in range(n):
                changed = effects.copy()
                changed[k] = local_effect(Z, values[k])
                effect = tensor(changed)
                state0, state1 = effect @ plus, effect @ minus
                assert np.isclose(np.linalg.norm(state0)**2, 2.0**(-n))
                assert np.allclose(state1, values[k] * state0)
                checks += 1

        for _ in range(8):
            subset = RNG.choice(n, size=n - 1, replace=False)
            k = next(i for i in range(n) if i not in subset)
            kept_sign = tensor([Z if i == k else I for i in range(n)])
            # Reorder the sites so an arbitrary recorded Kraus operator
            # can act jointly on all sites except the held site.
            perm = np.arange(2**n).reshape((2,) * n)
            perm = np.transpose(perm, (*subset, k)).ravel()
            shape = (2**(n - 1),) * 2
            kraus = RNG.normal(size=shape) + 1j * RNG.normal(size=shape)
            kraus /= np.linalg.norm(kraus, ord=2)
            on_subset = tensor([kraus, I])
            acted = np.empty_like(on_subset)
            acted[np.ix_(perm, perm)] = on_subset
            assert np.allclose(kept_sign @ acted @ minus, acted @ plus)
            checks += 1

            # The unread output may record the entire computational word.
            # Distinct diagonal Kraus matrices model one such hidden result.
            diag = np.diag(RNG.normal(size=2**n) + 1j * RNG.normal(size=2**n))
            diag /= np.linalg.norm(diag, ord=2)
            assert np.allclose(kept_sign @ diag @ minus, diag @ plus)
            checks += 1

            u = RNG.uniform(-0.99, 0.99, size=n)
            m = RNG.uniform(0.05, 0.5, size=n)
            weak = tensor([weight * (I + evidence * X)
                           for weight, evidence in zip(m, u)])
            for label, state in zip((1, -1), (plus, minus)):
                probability = np.prod(m) * (1 + label * np.prod(u))
                assert np.isclose(outcome_probability(state, weak), probability)
                assert np.isclose(np.linalg.norm(sqrtm(weak) @ state)**2, probability)
                checks += 1

        rates = RNG.uniform(0.25, 3, size=n)
        for deadline in (0.07, 0.4, 1.2, 4.0):
            cdf = np.prod(-np.expm1(-rates * deadline))

            def last_click_density(time):
                survival = np.exp(-rates * time)
                return sum(rate * survival[i] * np.prod(np.delete(1 - survival, i))
                           for i, rate in enumerate(rates))

            assert np.isclose(quad(last_click_density, 0, deadline)[0], cdf)
            checks += 1

    sign_words = np.array(list(product((-1, 1), repeat=4)))
    for strength in (0.001, 0.01, 0.1, 0.4, 0.8):
        # Independent binary-symmetric readers with a fixed soft strength.
        p0 = (1 + np.prod(sign_words * strength, axis=1)) / len(sign_words)
        p1 = (1 - np.prod(sign_words * strength, axis=1)) / len(sign_words)
        visibility = np.sum(np.sqrt(p0 * p1))
        assert np.isclose(visibility, np.sqrt(1 - strength**8))
        assert strength**8 / 2 - 1e-15 <= 1 - visibility <= strength**8 + 1e-15
        checks += 2

    # Gaussian strength is E[tanh(a + sqrt(a) Z)^2], with a = mu^2 T.
    nodes, weights = roots_hermitenorm(96)
    for a in (0.001, 0.01, 0.1, 0.5):
        eta = np.dot(weights, np.tanh(a + np.sqrt(a) * nodes)**2) / np.sqrt(2 * np.pi)
        integrand = lambda z: (
            np.tanh(a + np.sqrt(a) * z)**2 * np.exp(-z**2 / 2) / np.sqrt(2 * np.pi)
        )
        direct = quad(integrand, -12, 12)[0]
        assert np.isclose(eta, direct, rtol=1e-10)
        if a <= 0.01:
            assert abs(eta - a) < 1.1 * a**2
        checks += 1
        if a == 0.1:
            print(f"Four Gaussian readers at mu^2 T = 0.1: "
                  f"visibility loss in [{eta**4 / 2:.7g}, {eta**4:.7g}].")

    print(f"{checks} checks passed (parity, phase correction, local and "
          f"diagonal disturbances, timing, and weak readout).")


if __name__ == "__main__":
    run()
