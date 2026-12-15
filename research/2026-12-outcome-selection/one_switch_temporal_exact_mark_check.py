"""Verify the coherent two-photon mark under a hard one-switch constraint."""

from itertools import combinations_with_replacement, product

import numpy as np
from scipy.integrate import quad


PAIRS = tuple(combinations_with_replacement(range(4), 2))


def photon_component(amplitudes):
    return np.array([amplitudes[a] * amplitudes[b] / np.sqrt(2 if a == b else 1)
                     for a, b in PAIRS])


def weights(angle, energies, sign):
    reference, first, second, third = energies
    terms = {(0, 0): np.sqrt(2) / reference,
             (0, 2): sign * 2 * np.cos(angle) / np.sqrt(reference * second),
             (1, 2): 1 / np.sqrt(first * second),
             (2, 3): 1 / np.sqrt(second * third),
             (1, 3): -1 / np.sqrt(first * third)}
    return np.array([terms.get(pair, 0.) for pair in PAIRS])


def fractions(switch_time):
    return np.clip(3 * switch_time - np.arange(3), 0, 1)


def check_support():
    rng = np.random.default_rng(20261215)
    for _ in range(72):
        angle = rng.uniform(.15, 1.35)
        energies = rng.uniform(.05, 1.5, size=4)
        marks = [weights(angle, energies, path) for path in (1, -1)]
        scale = np.linalg.eigvalsh(sum(np.outer(mark, mark) for mark in marks))[-1]
        click_matrix = np.vstack(marks) / np.sqrt(scale)
        assert np.linalg.eigvalsh(np.eye(10) - click_matrix.T @ click_matrix)[0] > -1e-13
        for branch in (1, -1):
            vectors = []
            once = lambda positive: branch * (np.cos(angle) + 1j * np.sin(angle)
                                              * (2 * positive - 1))
            for switch_time, initial in product(np.linspace(0, 1, 13), (-1, 1)):
                positive = fractions(switch_time)
                if initial < 0:
                    positive = 1 - positive
                phases = once(positive)
                amplitude = np.sqrt(energies) * np.concatenate(([1], phases))
                vector = photon_component(amplitude)
                vectors.append(vector)
                odds = np.abs(click_matrix @ vector)**2
                proper = 0 if branch == 1 else 1
                np.testing.assert_allclose(odds[1-proper], 0, atol=1e-26)
                np.testing.assert_allclose(odds[proper],
                                           16 * np.cos(angle)**2 * abs(phases[1])**2 / scale,
                                           atol=1e-13)
            assert np.linalg.matrix_rank(vectors) == 9
            photon_states = np.array([[1, z] for z in once(np.array([0, 1]))])
            assert np.linalg.matrix_rank([np.kron(a, b) for a, b in product(photon_states,
                                                                           repeat=2)]) == 4
    print("Checked the rank-nine temporal support and exclusive effects in 72 configurations.")


def check_repeated_switches():
    rng = np.random.default_rng(20261216)
    angle = np.pi / 4
    c, s = np.cos(angle), np.sin(angle)
    mark = weights(angle, np.ones(4), 1)
    for _ in range(64):
        # Initial positive, two switch times, then return to positive.
        begin, end = np.sort(rng.random(2))
        positive = 1 - (fractions(end) - fractions(begin))
        wrong_phases = -(c + 1j * s * (2 * positive - 1))
        amplitude = np.concatenate(([1], wrong_phases))
        p, q, r = positive
        alternating = p * (1 - q) * r + (1 - p) * q * (1 - r)
        np.testing.assert_allclose(mark @ photon_component(amplitude), 4 * s**2 * alternating,
                                   atol=1e-13)

    def gate(switch_time):
        phases = c + 1j * s * (2 * fractions(switch_time) - 1)
        collected_mean = (1 + np.sum(np.abs(phases)**2)) / 4
        return np.exp(-collected_mean) * c**2 * abs(phases[1])**2 / 10

    success, _ = quad(gate, 0, 1, points=[1/3, 2/3])
    np.testing.assert_allclose(success, .01774674137149208, atol=1e-13)
    print(f"Mean conclusive yield {success:.8f}; objective direct echo {(1-success)**2:.8f}.")


if __name__ == "__main__":
    check_support()
    check_repeated_switches()
