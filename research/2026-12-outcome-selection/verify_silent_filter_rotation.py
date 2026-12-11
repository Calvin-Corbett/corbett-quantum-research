"""Check matched-acceptance rotations from forward and reversed null filters."""

import itertools
import math

import numpy as np


IDENTITY = np.eye(2)
X = np.array([[0.0, 1.0], [1.0, 0.0]])
Z = np.diag([1.0, -1.0])


def determinant_one_boost(length, angle):
    direction = math.sin(angle) * X + math.cos(angle) * Z
    return math.cosh(length / 2) * IDENTITY + math.sinh(length / 2) * direction


def positive_root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    return (vectors * np.sqrt(values)) @ vectors.T


def regular_perimeter(area, sides):
    ratio = math.cos(math.pi / sides) / math.cos((math.pi + area / 2) / sides)
    return 2 * sides * math.acosh(ratio)


def polygon_filters(area, sides):
    length = regular_perimeter(area, sides) / sides
    radius = math.asinh(math.sinh(length / 2) / math.sin(math.pi / sides))
    center_shift = determinant_one_boost(-radius, 0)
    product = IDENTITY.copy()
    filters = []
    for i in range(1, sides + 1):
        angle = 2 * math.pi * i / sides
        vertex = center_shift @ determinant_one_boost(2 * radius, angle) @ center_shift
        inverse = np.linalg.inv(product)
        boost = positive_root(inverse @ vertex @ inverse.T)
        eigenvalues = np.linalg.eigvalsh(boost)
        np.testing.assert_allclose(2 * math.log(eigenvalues[-1]), length, atol=2e-10)
        filters.append(boost / eigenvalues[-1])
        product = product @ boost
        np.testing.assert_allclose(product @ product.T, vertex, atol=2e-10)
    return filters


def multiply(filters):
    product = IDENTITY.copy()
    for operation in filters:
        product = product @ operation
    return product


def triangle_area(corners):
    def distance(a, b):
        return math.acosh(np.trace(np.linalg.solve(a, b)) / 2)

    lengths = [distance(corners[i - 1], corners[i - 2]) for i in range(3)]
    angles = []
    for i in range(3):
        a, b, c = lengths[i], lengths[i - 1], lengths[i - 2]
        cos_angle = ((math.cosh(b) * math.cosh(c) - math.cosh(a))
                     / (math.sinh(b) * math.sinh(c)))
        angles.append(math.acos(np.clip(cos_angle, -1, 1)))
    return math.pi - sum(angles)


def check_nonsymmetric_triangles():
    cases = 0
    for a, b, angle in itertools.product(
        (0.15, 0.5, 1.2, 1.8), (0.26, 0.85, 1.5), (0.3, 0.7, 1.3, 2.7)
    ):
        first = determinant_one_boost(a, 0)
        second = determinant_one_boost(b, angle)
        partial = first @ second
        # The closing boost is fixed by demanding that the end vertex is the identity.
        inverse = np.linalg.inv(partial)
        closing = positive_root(inverse @ inverse.T)
        rotation = partial @ closing
        expected_area = triangle_area([IDENTITY, first @ first.T, partial @ partial.T])
        bloch_angle = 2 * abs(math.atan2(rotation[1, 0], rotation[0, 0]))
        np.testing.assert_allclose(bloch_angle, expected_area, atol=3e-11)
        length = a + b + 2 * math.log(np.linalg.eigvalsh(closing)[-1])
        if length < regular_perimeter(expected_area, 3) - 1e-10:
            raise AssertionError("Irregular triangle undershot the optimum")
        cases += 1
    return cases


def check_preserved_entanglement(filters, corrected_unitary):
    gate = multiply(filters)
    operators = [corrected_unitary.T @ gate]
    coherent_success = sum(np.trace(k.T @ k) for k in operators) / 2
    overlap = sum(abs(np.trace(k))**2 for k in operators) / (4 * coherent_success)
    np.testing.assert_allclose(overlap, 1.0, atol=1e-10)

    # Insert an unrecorded sharp projection between two null filters.
    for angle in (0, 0.7, 1.6):
        axis = math.sin(angle) * X + math.cos(angle) * Z
        for point in range(1, len(filters)):
            earlier = multiply(filters[point:])
            later = corrected_unitary.T @ multiply(filters[:point])
            operators = [later @ ((IDENTITY + sign * axis) / 2) @ earlier for sign in (-1, 1)]
            accepted = sum(np.trace(k.T @ k) for k in operators) / 2
            overlap = sum(abs(np.trace(k))**2 for k in operators) / (4 * accepted)
            if overlap > 0.5 + 1e-10:
                raise AssertionError("Recovered Bell overlap exceeded a sharp projection ceiling")


def main():
    cases = check_nonsymmetric_triangles()
    for area in (0.02, 0.12, math.pi / 6, 0.9, 1.5, 2.4):
        previous = math.inf
        circular_perimeter = math.sqrt(area * (4 * math.pi + area))
        for sides in (3, 4, 5, 8, 16, 32, 64, 128, 256):
            filters = polygon_filters(area, sides)
            forward = multiply(filters)
            reverse = multiply(reversed(filters))
            length = regular_perimeter(area, sides)
            success = math.exp(-length)
            np.testing.assert_allclose(reverse, forward.T, atol=2e-10)
            np.testing.assert_allclose(forward.T @ forward, success * IDENTITY, atol=2e-10)
            np.testing.assert_allclose(reverse.T @ reverse, success * IDENTITY, atol=2e-10)
            proper_rotation = forward / math.sqrt(success)
            angle = math.atan2(proper_rotation[1, 0], proper_rotation[0, 0])
            np.testing.assert_allclose(2 * abs(angle), area, atol=2e-10)
            # On a Z-up input, the X expectation switches sign upon reversing order.
            p_x = float((forward[:, 0].sum() ** 2) / (2 * success))
            p_reverse = float((reverse[:, 0].sum() ** 2) / (2 * success))
            np.testing.assert_allclose(p_x + p_reverse, 1.0, atol=2e-10)
            np.testing.assert_allclose(abs(p_x - p_reverse), abs(math.sin(area)), atol=2e-10)
            if not circular_perimeter <= length < previous:
                raise AssertionError("Perimeters failed to decrease to the circle bound")
            previous = length
            if sides == 3:
                check_preserved_entanglement(filters, proper_rotation)
            cases += 1
        if not previous - circular_perimeter < 0.002:
            raise AssertionError("Planar continuum limit failed")

    print(f"{cases} independently constructed filter sequences passed")
    area = math.pi / 6
    for sides in (3, 8):
        print(f"30-degree rotation with {sides} filters: {math.exp(-regular_perimeter(area, sides)):.8f}")
    print(f"30-degree planar continuum: {math.exp(-math.sqrt(area * (4 * math.pi + area))):.8f}")
    print("Accepted probabilities for opposite final X results: 75% and 25%")


if __name__ == "__main__":
    main()
