"""Check phase readout by local mass flashes in a tunnelling detector."""

from itertools import product

import numpy as np
from scipy.integrate import quad


Z = np.diag([1, -1])
X = np.array([[0, 1], [1, 0]])
I = np.eye(2)
RNG = np.random.default_rng(127)


def tensor(operators):
    result = np.array([[1]])
    for operator in operators:
        result = np.kron(result, operator)
    return result


def record_effect(angle, sign):
    return (I + sign * (np.cos(angle) * Z - np.sin(angle) * X)) / 2


def density_difference(angles, signs):
    return np.prod(-signs * np.sin(angles) / 2)


def integrate_abs_sin(rate, frequency, deadline):
    half_period = np.pi / frequency
    breaks = np.arange(half_period, deadline, half_period)
    return quad(lambda t: rate * np.exp(-rate * t) * abs(np.sin(frequency * t)),
                0, deadline, points=breaks, limit=len(breaks) + 30)[0]


def report():
    checks = 0
    for size in range(2, 6):
        branches = np.zeros((2, 2**size))
        branches[:, 0] = 1 / np.sqrt(2)
        branches[:, -1] = np.array([1, -1]) / np.sqrt(2)

        for early_angle in (0.3, np.pi / 2):
            angles = [early_angle] + [np.pi / 2] * (size - 1)
            conclusive_mass = np.zeros(2)
            for signs in product((-1, 1), repeat=size):
                effect = tensor([record_effect(angle, sign)
                                 for angle, sign in zip(angles, signs)])
                p0, p1 = np.einsum("ij,jk,ik->i", branches, effect, branches)
                if p1 < 1e-13:
                    conclusive_mass[0] += p0
                if p0 < 1e-13:
                    conclusive_mass[1] += p1
            assert np.allclose(conclusive_mass, float(early_angle == np.pi / 2))
            checks += 1

        clocks = RNG.uniform(0.2, 2, size=size)
        gates = RNG.uniform(0.1, 1, size=size)
        for deadline in (np.min(gates) / 2, 1.01, 3):
            timing_probabilities = np.maximum(0, np.exp(-clocks * gates) - np.exp(-clocks * deadline))
            integral = np.prod([
                quad(lambda t: rate * np.exp(-rate * t), gate, deadline)[0]
                if gate < deadline else 0.0
                for rate, gate in zip(clocks, gates)
            ])
            assert np.isclose(integral, np.prod(timing_probabilities))
            checks += 1

        for _ in range(5):
            angles = RNG.uniform(0, 2 * np.pi, size=size)
            difference = 0.0
            for signs in product((-1, 1), repeat=size):
                signs = np.array(signs)
                effect = tensor([record_effect(angle, sign)
                                 for angle, sign in zip(angles, signs)])
                p0, p1 = np.einsum("ij,jk,ik->i", branches, effect, branches)
                baseline = (np.prod((1 + signs * np.cos(angles)) / 2)
                            + np.prod((1 - signs * np.cos(angles)) / 2)) / 2
                product_term = density_difference(angles, signs)
                assert np.allclose([p0, p1],
                                   [baseline + product_term, baseline - product_term])
                difference += abs(p0 - p1) / 2
                checks += 1
            assert np.isclose(difference, np.prod(np.abs(np.sin(angles))))
            checks += 1

        # This verifies the optimal unambiguous local filter for each
        # conditioned last cell against normalized input state vectors.
        for _ in range(10):
            angles = RNG.uniform(0.1, 2.9, size=size - 1)
            signs = RNG.choice((-1, 1), size=size - 1)
            a = np.prod((1 + signs * np.cos(angles)) / 2)
            b = np.prod((1 - signs * np.cos(angles)) / 2)
            states = np.array([[np.sqrt(a), np.sqrt(b)], [np.sqrt(a), -np.sqrt(b)]])
            states /= np.sqrt(a + b)
            recovery = np.diag(np.sqrt(min(a, b) / np.array([a, b])))
            success_vectors = (recovery @ states.T).T
            success = np.sum(success_vectors**2, axis=1)
            overlap = abs(np.dot(*states))
            assert np.allclose(success, 1 - overlap)
            assert abs(np.dot(*success_vectors)) < 1e-14
            checks += 1

    for ratio in (0.03, 0.1, 0.4, 1.0, 2.0, 10.0):
        rate, frequency = ratio, 1.0
        half_period, gate = np.pi, np.pi / 2
        period_mass = -np.expm1(-rate * half_period)
        actual = integrate_abs_sin(rate, frequency, half_period) / period_mass
        expected = rate / ((1 + rate**2) * np.tanh(np.pi * rate / 2))
        assert np.isclose(actual, expected, rtol=1e-11)
        cos_mass = quad(lambda t: rate * np.exp(-rate * t) * abs(np.cos(t)),
                        0, half_period, points=[gate])[0]
        cos_expected = (rate**2 + rate / np.sinh(np.pi * rate / 2)) / (1 + rate**2)
        assert np.isclose(cos_mass / period_mass, cos_expected, rtol=1e-11)
        checks += 2

        for deadline in (0.1, 0.7, 1.9, 4.0):
            end = min(deadline, gate)
            early = rate * (1 - np.exp(-rate * end) *
                            (rate * np.sin(end) + np.cos(end))) / (1 + rate**2)
            hold = max(np.exp(-rate * gate) - np.exp(-rate * deadline), 0)
            optimal = quad(lambda t: rate * np.exp(-rate * t) * np.sin(min(t, gate)),
                           0, deadline, points=[gate] if gate < deadline else [])[0]
            assert np.isclose(early + hold, optimal, atol=2e-14)
            assert optimal + 1e-13 >= integrate_abs_sin(rate, 1, deadline)
            checks += 2

    for _ in range(24):
        mat = RNG.normal(size=(2, 2)) + 1j * RNG.normal(size=(2, 2))
        rho = mat @ mat.conj().T
        rho /= np.trace(rho)
        rate = RNG.uniform(0.01, 3)
        projective = (np.sqrt(rate) * (I + Z) / 2, np.sqrt(rate) * (I - Z) / 2)
        unitary = (np.sqrt(rate / 2) * I, np.sqrt(rate / 2) * Z)
        channel = lambda ops: sum(op @ rho @ op.conj().T for op in ops)
        assert np.allclose(channel(projective), channel(unitary))
        assert np.allclose(channel(unitary) - rate * rho, rate / 2 * (Z @ rho @ Z - rho))
        checks += 1

    ratio = 10
    factor = ratio / ((1 + ratio**2) * np.tanh(np.pi * ratio / 2))
    print(f"Four continuously driven cells at Gamma/Omega = 10: TV = {factor**4:.8f}.")
    print(f"{checks} checks passed (joint probabilities, optimal recovery, "
          "timed conversion, and matched dephasing).")


if __name__ == "__main__":
    report()
