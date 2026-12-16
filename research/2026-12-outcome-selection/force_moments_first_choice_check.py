"""Check force moment extrema and two matched first-outcome instruments."""

from itertools import product
from math import asin, pi, sin, sqrt

import numpy as np
from scipy.optimize import linprog


def force_value(y, angle):
    return asin(sin(angle) * sqrt(y)) / angle if angle else sqrt(y)


def coherence(y, angle):
    return sqrt(max(0, 1 - force_value(y, angle) ** 2))


def moment_solutions(mean, second):
    smaller = (mean - second) / (1 - mean)
    larger = second / mean
    endpoint_weight = (second - mean ** 2) / (1 - 2 * mean + second)
    upper_node_weight = mean ** 2 / second
    return (smaller, endpoint_weight), (larger, upper_node_weight)


def check_moment_extrema():
    rng = np.random.default_rng(493)
    cases = 32
    for _ in range(cases):
        mean = rng.uniform(0.04, 0.96)
        mix = rng.uniform(0.02, 0.98)
        second = (1 - mix) * mean ** 2 + mix * mean
        (smaller, endpoint), (larger, nonzero) = moment_solutions(mean, second)
        grid = np.sort(np.r_[np.linspace(0, 1, 121), smaller, larger])
        moments = np.stack([np.ones_like(grid), grid, grid ** 2])
        targets = [1, mean, second]
        maximum_exact = linprog(-(grid == 1).astype(float), A_eq=moments, b_eq=targets)
        minimum_exact = linprog((grid == 1).astype(float), A_eq=moments, b_eq=targets)
        assert maximum_exact.success and minimum_exact.success
        np.testing.assert_allclose(-maximum_exact.fun, endpoint, atol=1e-8)
        np.testing.assert_allclose(minimum_exact.fun, 0, atol=1e-8)
        for angle in (0.0, pi / 8, pi / 3, pi / 2):
            values = np.array([coherence(point, angle) for point in grid])
            minimum = linprog(values, A_eq=moments, b_eq=targets)
            maximum = linprog(-values, A_eq=moments, b_eq=targets)
            assert minimum.success and maximum.success
            np.testing.assert_allclose(minimum.fun, (1 - endpoint) * coherence(smaller, angle), atol=1e-8)
            np.testing.assert_allclose(-maximum.fun, 1 - nonzero + nonzero * coherence(larger, angle), atol=1e-8)
    return cases


def signed_record(nodes, masses, angle):
    labels = []
    for value, mass in zip(nodes, masses):
        force = force_value(value, angle)
        if force == 0:
            labels.append((0, mass))
        else:
            labels.extend(((force, mass / 2), (-force, mass / 2)))
    return labels


def response_moment(force, angle, copies):
    result = 0.0
    for signs in product((-1, 1), repeat=copies):
        probability = np.prod([(1 + sign * sin(angle * force)) / 2 for sign in signs])
        result += np.prod(signs) * probability
    return result / sin(angle) ** copies


def preparation_inverse(target):
    origin = np.eye(len(target))[0]
    difference = origin - target
    return np.eye(len(target)) - 2 * np.outer(difference, difference) / (difference @ difference)


def check_instrument(labels, angle, mean, second, expected_event):
    forces, probabilities = np.asarray(labels).T
    operations = np.sqrt(probabilities[:, None] * (1 + forces[:, None] * np.array([1, -1])))
    np.testing.assert_allclose(np.sum(operations ** 2, axis=0), np.ones(2))
    for prior in (0.12, 0.5, 0.78):
        path_weights = operations ** 2 * np.array([prior, 1 - prior])
        sharp = np.sum(path_weights[np.abs(forces) == 1], axis=0)
        np.testing.assert_allclose(sharp, expected_event * np.array([prior, 1 - prior]), atol=1e-12)
        for pulses in (2, 7):
            no_event = np.sum(operations[np.abs(forces) < 1] ** 2, axis=0)
            survival = np.dot([prior, 1 - prior], no_event ** pulses)
            np.testing.assert_allclose(survival, (1 - expected_event) ** pulses)
    for copies, expected in ((2, mean), (4, second)):
        moment = sum(probability * response_moment(force, angle, copies) for force, probability in labels)
        np.testing.assert_allclose(moment, expected, atol=1e-12)

    # The logical source-reference cross block after an unread classical write.
    pinched_cross = np.diag(operations[:, 0] * operations[:, 1])
    record_contrast = np.linalg.norm(pinched_cross, ord='nuc')
    inverses = np.array([preparation_inverse(branch) for branch in operations.T])
    returned = np.einsum('bij,bj->bi', inverses, operations.T)
    np.testing.assert_allclose(returned, np.tile(np.eye(len(forces))[0], (2, 1)), atol=1e-12)
    np.testing.assert_allclose(returned[0] @ returned[1], 1, atol=1e-12)
    return record_contrast


if __name__ == '__main__':
    checked = check_moment_extrema()
    mean, second, angle = 0.36, 0.20, pi / 3
    (smaller, endpoint), (larger, nonzero) = moment_solutions(mean, second)
    sharp = signed_record((smaller, 1), (1 - endpoint, endpoint), angle)
    gradual = signed_record((0, larger), (1 - nonzero, nonzero), angle)
    sharp_contrast = check_instrument(sharp, angle, mean, second, endpoint)
    gradual_contrast = check_instrument(gradual, angle, mean, second, 0)
    np.testing.assert_allclose(sharp_contrast, (1 - endpoint) * coherence(smaller, angle))
    np.testing.assert_allclose(gradual_contrast, 1 - nonzero + nonzero * coherence(larger, angle))
    print(f'exact event ceiling={endpoint:.9f}; example classical contrasts={sharp_contrast:.9f}, {gradual_contrast:.9f}')
    print(f'Checked {checked} moment pairs at four force calibrations and two matched causal instruments.')
