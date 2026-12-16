"""Check the hereditary flag overlap and the post-flag unitary envelope."""

from math import acos, cos, pi, sin, sqrt

import numpy as np
from scipy.linalg import expm


def envelope(initial, action):
    angle = acos(np.clip(initial, -1, 1))
    return cos(min(pi, angle + action)), cos(max(0, angle - action))


def hermitian(generator, width):
    values = generator.normal(size=(width, width)) + 1j * generator.normal(size=(width, width))
    return (values + values.conj().T) / 2


def normalized_states(generator, histories, width):
    values = generator.normal(size=(histories, width)) + 1j * generator.normal(size=(histories, width))
    return values / np.linalg.norm(values, axis=1)[:, None]


def check_programs():
    rng = np.random.default_rng(362)
    cases = 64
    for _ in range(cases):
        histories, width = 4, 3
        rates = rng.dirichlet(np.ones(histories + 1), size=2)[:, :-1]
        overlap_weights = np.sqrt(rates[0] * rates[1])
        flag_overlap = overlap_weights.sum()
        weights = overlap_weights / flag_overlap
        total_acceptance = rates.sum() / 2
        assert flag_overlap <= total_acceptance
        first = normalized_states(rng, histories, width)
        second = normalized_states(rng, histories, width)
        initial = np.dot(weights, np.sum(first.conj() * second, axis=1).real)

        action = 0.0
        scalar_angle = np.zeros(histories)
        for dt in rng.uniform(0.006, 0.15, size=5):
            speeds = np.zeros(histories)
            for h in range(histories):
                common = 4 * hermitian(rng, width)
                difference = hermitian(rng, width)
                eigenvalues = np.linalg.eigvalsh(difference)
                scalar = (eigenvalues[0] + eigenvalues[-1]) / 2
                speeds[h] = np.max(np.abs(eigenvalues - scalar))
                scalar_angle[h] += dt * scalar
                first[h] = expm(-1j * dt * common) @ first[h]
                second[h] = expm(-1j * dt * (common + difference)) @ second[h]
            action += dt * sqrt(weights @ speeds ** 2)
            final_overlaps = np.sum(first.conj() * second, axis=1) * np.exp(1j * scalar_angle)
            final_visibility = np.dot(overlap_weights, final_overlaps.real)
            lower, upper = envelope(initial, action)
            assert flag_overlap * lower - 1e-13 <= final_visibility <= flag_overlap * upper + 1e-13
    return cases


def check_saturation():
    sigma_y = np.array([[0, -1j], [1j, 0]])
    first = np.array([1, 0])
    for initial_angle in (0, 0.25, 0.6, 1.1):
        second = np.array([cos(initial_angle), sin(initial_angle)])
        for action in (0, 0.08, 0.45):
            lower, upper = envelope(cos(initial_angle), action)
            away = expm(-1j * action * sigma_y) @ second
            towards = expm(1j * min(action, initial_angle) * sigma_y) @ second
            np.testing.assert_allclose([np.vdot(first, away).real, np.vdot(first, towards).real], [lower, upper], atol=1e-13)


def check_benchmark():
    lower, upper = envelope(0.98, 0.10)
    np.testing.assert_allclose([(1 + lower) / 2, (1 + upper) / 2], [0.97761874144953, 0.99748534052294], atol=1e-13)
    measured = 2 * 0.9 - 1
    event_interval = (1 - measured / lower, 1 - measured / upper)
    np.testing.assert_allclose(event_interval, [0.16251192575476, 0.19595620731349], atol=1e-13)
    print(f'ordinary fidelity interval={(1 + lower) / 2:.8f}, {(1 + upper) / 2:.8f}; projected fraction={event_interval[0]:.8f}, {event_interval[1]:.8f}')


def check_gravity_range():
    gravity = 6.67430e-11
    hbar = 6.62607015e-34 / (2 * pi)
    mass = 1e-14
    a = b = 1e-6
    distance = 50e-6
    coordinates = np.linspace(distance - b, distance + b, 500)
    potential_difference = gravity * mass ** 2 * (1 / (coordinates - a) - 1 / (coordinates + a))
    residual = potential_difference - (potential_difference.max() + potential_difference.min()) / 2
    angular_range = np.max(np.abs(residual)) / hbar
    exact_range = gravity * mass ** 2 * a / hbar * (1 / ((distance - b) ** 2 - a ** 2) - 1 / ((distance + b) ** 2 - a ** 2))
    np.testing.assert_allclose(angular_range, exact_range, rtol=1e-12)
    loss = 2 * sin(angular_range * 0.01 / 2) ** 2
    np.testing.assert_allclose(loss, 2.057405713e-10, rtol=1e-9, atol=0)
    print(f'Newtonian relative generator={angular_range:.9g} rad/s; ordinary contrast loss ceiling={loss:.9g}')


if __name__ == '__main__':
    checked = check_programs()
    check_saturation()
    check_benchmark()
    check_gravity_range()
    print(f'Checked {checked} noncommuting flag histories, both saturating rotations and the two benchmarks.')
