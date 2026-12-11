"""Check the positive photon click model with explicit qubit operators."""

import cmath
import math


IDENTITY = ((1, 0), (0, 1))


def spin_operator(angle):
    return ((0, cmath.exp(-1j * angle)), (cmath.exp(1j * angle), 0))


def linear_combination(left, right, right_scale, scale):
    return tuple(
        tuple(scale * (x + right_scale * y) for x, y in zip(left_row, right_row))
        for left_row, right_row in zip(left, right)
    )


def product(left, right):
    return tuple(
        tuple(sum(x * y for x, y in zip(row, column)) for column in zip(*right))
        for row in left
    )


def adjoint(matrix):
    return tuple(tuple(value.conjugate() for value in column) for column in zip(*matrix))


def trace(matrix):
    return matrix[0][0] + matrix[1][1]


def check(actual, expected, tolerance=2e-12):
    if abs(actual - expected) > tolerance:
        raise AssertionError(f"expected {expected}, got {actual}")


def check_matrix(actual, expected):
    for actual_row, expected_row in zip(actual, expected):
        for value, target in zip(actual_row, expected_row):
            check(value, target)


def readout(phi, angle, jitter, fraction):
    spin = spin_operator(angle)
    estimated_spin = spin_operator(angle + jitter)
    fidelity = 0
    port_effects = []
    for port in (-1, 1):
        operation = linear_combination(IDENTITY, spin, port * 1j * cmath.exp(-1j * phi), 0.5)
        actual_effect = product(adjoint(operation), operation)
        expected_effect = linear_combination(IDENTITY, spin, port * math.sin(phi), 0.5)
        check_matrix(actual_effect, expected_effect)
        check(trace(actual_effect) / 2, 0.5)
        port_effects.append(actual_effect)

        recovery = linear_combination(IDENTITY, estimated_spin, -port * 1j, 1 / math.sqrt(2))
        corrected = product(recovery, operation)
        early_projected_partner = product(corrected, spin)
        fidelity += ((1 - fraction / 2) * abs(trace(corrected)) ** 2
                     + fraction / 2 * abs(trace(early_projected_partner)) ** 2) / 4
        if jitter == 0:
            correction_phase = cmath.exp(1j * phi / 2)
            positive_root = linear_combination(
                IDENTITY, spin, port * math.tan(phi / 2), math.cos(phi / 2) / math.sqrt(2)
            )
            check_matrix(
                linear_combination(corrected, IDENTITY, 0, correction_phase),
                positive_root,
            )

    check_matrix(linear_combination(*port_effects, 1, 1), IDENTITY)
    return fidelity


def gaussian_moments(sigma):
    """Independently integrate the timing moments over +/- 8 standard deviations."""
    bins = 2400
    width = 16 / bins
    weights = [0.0, 0.0, 0.0]
    for index in range(bins):
        position = -8 + (index + 0.5) * width
        weight = width * math.exp(-position**2 / 2) / math.sqrt(2 * math.pi)
        cosine = math.cos(sigma * position)
        for power in range(3):
            weights[power] += weight * cosine**power
    check(weights[0], 1)
    return weights[1], weights[2]


def main():
    cases = 0
    for index in range(9):
        phi = index * math.pi / 16
        for angle in (-3, -0.4, 0, 0.29, 2.7):
            for jitter in (-math.pi, -1.7, -0.1, 0, 0.14, 1.2, math.pi / 2):
                c = math.cos(jitter)
                for fraction in (0, 0.16, 0.4, 1):
                    calculated = readout(phi, angle, jitter, fraction)
                    expected = (1 + c**2) / 4 + (1 - fraction) * math.cos(phi) * c / 2
                    check(calculated, expected)
                    if jitter == 0 and fraction == 0:
                        check(calculated, (1 + math.cos(phi)) / 2)
                    cases += 1

    illustration_sigma = 2 * math.pi * 3.5e6 * 10e-9
    for sigma in (0, 0.05, illustration_sigma, 0.9, 2.3):
        c1, c2 = gaussian_moments(sigma)
        check(c1, math.exp(-sigma**2 / 2))
        check(c2, (1 + math.exp(-2 * sigma**2)) / 2)
        for fraction in (0, 0.3, 0.6, 1):
            circular = (1 + c2) / 4
            linear = circular + (1 - fraction) * c1 / 2
            check(1 - 2 * (linear - circular) / c1, fraction)
            cases += 1

    for process_fidelity, expected_limit in ((0.83, 0.34), (0.85, 0.30)):
        check(2 * (1 - process_fidelity), expected_limit)
        check(readout(0, 0, 0, expected_limit), process_fidelity)
        cases += 1

    c1, c2 = gaussian_moments(illustration_sigma)
    circular = (1 + c2) / 4
    linear = circular + c1 / 2
    print(f"{cases} cases passed")
    print("Point-estimate upper bounds on early sharp selection: 34%, 30%")
    print(f"With 10 ns RMS jitter at 3.5 MHz: linear {linear:.4f}, circular {circular:.4f}")


if __name__ == "__main__":
    main()
