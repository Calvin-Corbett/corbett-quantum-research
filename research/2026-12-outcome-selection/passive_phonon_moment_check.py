"""Verify a sharp one-to-two phonon coherence test for passive networks."""

from itertools import product
from math import factorial, prod, sqrt

import numpy as np


def fixed_number_output(column, number):
    return {
        occupations: sqrt(factorial(number) / prod(factorial(n) for n in occupations))
        * prod(amplitude**n for amplitude, n in zip(column, occupations))
        for occupations in product(range(number + 1), repeat=len(column))
        if sum(occupations) == number
    }


def check_network():
    rng = np.random.default_rng(901)
    phases = np.arange(4) * np.pi / 2
    for number in (1, 2, 3, 4):
        for _ in range(8):
            matrix = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
            unitary, _ = np.linalg.qr(matrix)
            left = fixed_number_output(unitary[:, 0], number)
            right = fixed_number_output(unitary[:, 1], number)
            assert abs(sum(abs(value)**2 for value in left.values()) - 1) < 1e-14
            assert abs(sum(abs(value)**2 for value in right.values()) - 1) < 1e-14
            # All N detected quanta returned to the declared modes, so the two
            # inaccessible output modes must both remain in vacuum here.
            left_label, right_label = (number, 0, 0, 0), (0, number, 0, 0)
            amp_left = (left[left_label] + np.exp(1j*phases)*right[left_label]) / sqrt(2)
            amp_right = (left[right_label] + np.exp(1j*phases)*right[right_label]) / sqrt(2)
            coherence = amp_left * amp_right.conjugate()
            extracted = 2 * np.mean(np.exp(1j*phases) * coherence)
            one_particle_product = unitary[0, 0] * unitary[1, 1].conjugate()
            assert abs(extracted - one_particle_product**number) < 2e-14
    print("Phase cycling verified against number-space amplitudes with two lost output modes")


def two_point_measure(mean, second_absolute_moment, direction):
    """Intersect the line through mean with the circle of the prescribed radius."""
    offset = np.real(mean * direction.conjugate())
    half_width = sqrt(offset**2 + second_absolute_moment - abs(mean)**2)
    negative, positive = -offset - half_width, -offset + half_width
    values = mean + direction * np.array([negative, positive])
    weights = np.array([positive, -negative]) / (positive - negative)
    return values, weights


def check_exact_disk():
    rng = np.random.default_rng(8024)
    for _ in range(32):
        first = rng.uniform(0, .94) * np.exp(1j*rng.uniform(-np.pi, np.pi))
        second_absolute = rng.uniform(abs(first)**2, 1)
        angle = rng.uniform(-np.pi, np.pi)
        direction = np.exp(.5j*angle)
        values, weights = two_point_measure(first, second_absolute, direction)
        assert np.all(weights >= 0) and abs(weights.sum()-1) < 1e-14
        assert abs(weights @ values - first) < 1e-14
        assert abs(weights @ abs(values)**2 - second_absolute) < 1e-14
        edge = first**2 + (second_absolute - abs(first)**2)*np.exp(1j*angle)
        assert abs(weights @ values**2 - edge) < 1e-14
        # A symmetric beam splitter and local phases realize each sampled complex product.
        for value in values:
            radius = abs(value)
            splitter = np.array([[sqrt(radius), -sqrt(1-radius)], [sqrt(1-radius), sqrt(radius)]])
            circuit = np.diag([np.exp(1j*np.angle(value)), 1]) @ splitter
            assert np.allclose(circuit.conj().T @ circuit, np.eye(2))
            assert abs(circuit[0, 0]*circuit[1, 1].conjugate() - value) < 1e-14
    print("Full second-moment disk checked by explicit two-setting passive channels at its boundary")


def check_moment_hierarchy():
    phase = np.arange(65_536) * 2*np.pi / 65_536
    unit = np.exp(1j*phase)
    z = 0.87 * np.exp(0.37j)
    poisson = (1-abs(z)**2) / abs(unit-z)**2
    for order in range(9):
        assert abs(np.mean(poisson*unit**order) - z**order) < 2e-14
    # Uniform phase kicks with probability p reproduce a sharp dephasing map.
    probability = 0.31
    moments = np.ones(7, dtype=complex) - probability
    moments[0] = 1
    indices = np.arange(len(moments))
    toeplitz = moments[abs(indices[:, None]-indices)]
    assert abs(np.linalg.eigvalsh(toeplitz)[0] - probability) < 1e-14
    # A threshold projection that kills only the N=2 harmonic violates positivity.
    bad = np.array([[1, 1, 0], [1, 1, 1], [0, 1, 1]], dtype=float)
    assert np.linalg.eigvalsh(bad)[0] < 0
    example = 0.99
    print(f"At {example:.2f} one-phonon transfer, any passive two-phonon transfer is at least {2*example**2-1:.6f}")


def check_threshold_controls():
    rng = np.random.default_rng(17)
    # A common unflagged sector of dimension two and separate sharp flags.
    low = np.array([1, 0, 0, 0])
    for _ in range(30):
        q_left, q_right = rng.uniform(0, 1, size=2)
        left = np.array([sqrt(1-q_left), 0, sqrt(q_left), 0])
        right = np.array([sqrt(1-q_right), 0, 0, sqrt(q_right)])
        amplitudes = np.stack([low, left, right])
        acceptance = rng.uniform(.23, .97, size=3)
        amplitudes = amplitudes * np.sqrt(acceptance[:, None])
        gram = amplitudes @ amplitudes.T
        normalized = gram / np.sqrt(np.outer(acceptance, acceptance))
        first, second = normalized[1:, 0]
        distance = abs(normalized[1, 2] - first*second.conjugate())
        assert distance <= sqrt((1-abs(first)**2)*(1-abs(second)**2)) + 1e-14
        assert abs(abs(first)**2 - (1-q_left)) < 1e-14
        assert abs(abs(second)**2 - (1-q_right)) < 1e-14
    phases = np.exp(2j*np.pi*np.outer(np.arange(3), np.arange(3))/3)
    assert np.allclose(np.einsum('mi,mj->ij', phases, phases.conj())/3, np.eye(3))
    print("Threshold flag bounds and the equivalent three-phase dephasing channel verified")


if __name__ == "__main__":
    check_network()
    check_exact_disk()
    check_moment_hierarchy()
    check_threshold_controls()
