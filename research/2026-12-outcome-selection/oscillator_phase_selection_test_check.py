"""Check phase-dependent click records and the oscillator leakage example."""

from math import cos, exp, pi, sin, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss


def propagated_packet(positions, angle, center):
    """Mehler integral for a translated oscillator-unit cosine packet."""
    nodes, weights = leggauss(260)
    initial = center + 0.5 * nodes
    packet = sqrt(2) * np.cos(pi * (initial - center))
    final = positions[:, None]
    phase = ((final**2 + initial**2) * cos(angle) - 2 * final * initial) / (2 * sin(angle))
    return (np.exp(1j * phase) @ (0.5 * weights * packet)) / np.sqrt(2j * pi * sin(angle))


def check_marks():
    nodes, weights = leggauss(120)
    left_center, right_center = -0.8, 0.8
    mark_half_width = 0.2
    assert right_center - left_center > 1 + 2 * mark_half_width

    for mark in np.linspace(-2, 2, 17):
        samples = mark + mark_half_width * nodes
        response = np.cos(pi * (samples - mark) / (2 * mark_half_width)) ** 2
        left = np.abs(propagated_packet(samples, pi / 2, left_center)) ** 2
        right = np.abs(propagated_packet(samples, pi / 2, right_center)) ** 2
        np.testing.assert_allclose(np.dot(weights * response, left), np.dot(weights * response, right), rtol=1e-12)

    detection_locations = right_center + mark_half_width * nodes
    wrong_initial = np.abs(detection_locations - left_center) <= 0.5
    right_initial = np.abs(detection_locations - right_center) <= 0.5
    assert not wrong_initial.any() and right_initial.all()


def check_leakage():
    nodes, weights = leggauss(120)
    positions = 0.8 + 0.2 * nodes
    response = np.cos(pi * (positions - 0.8) / 0.4) ** 2
    edge_terms = 1 / (positions + 1.3) ** 4 + 1 / (positions + 0.3) ** 4
    coefficient = 0.2 * pi * np.dot(weights, response * edge_terms)
    np.testing.assert_allclose(coefficient, 0.481083918972, rtol=1e-10)
    for angle in (0.02, 0.01, 0.005):
        wrong_density = np.abs(propagated_packet(positions, angle, -0.8)) ** 2
        probability = 0.2 * np.dot(weights, response * wrong_density)
        np.testing.assert_allclose(probability, coefficient * angle**3, rtol=0.003)
        if angle == 0.01:
            benchmark = probability
    np.testing.assert_allclose(benchmark, 4.814834755e-7, rtol=1e-8)
    return coefficient, benchmark


def check_reference():
    bell = np.array([1, 0, 0, 1]) / sqrt(2)
    rng = np.random.default_rng(202612161733)
    for ref in np.eye(2):
        for _ in range(32):
            local = rng.normal(size=2) + 1j * rng.normal(size=2)
            local /= np.linalg.norm(local)
            assert abs(bell @ np.kron(local, ref)) ** 2 <= 0.5
    hit_probability = 1 - exp(-1)
    np.testing.assert_allclose((1 - hit_probability) + hit_probability / 2, (1 + exp(-1)) / 2)


def main():
    check_marks()
    coefficient, probability = check_leakage()
    check_reference()
    print(f"False-click cubic coefficient: {coefficient:.10f}")
    print(f"Wrong-window probability at 0.01 radians: {probability:.10e}")
    print("Checked 17 quarter-period marks, three phase errors and the protected-reference bounds.")


if __name__ == "__main__":
    main()
