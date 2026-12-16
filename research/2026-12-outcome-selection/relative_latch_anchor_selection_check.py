"""Check the relative-latch recoil and the shared-anchor decision bound."""

from math import erfc, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.stats import norm


def trace_anchor(state, source_pointer_size, anchor_size):
    grouped = state.reshape(source_pointer_size, anchor_size, source_pointer_size, anchor_size)
    return np.trace(grouped, axis1=1, axis2=3)


def check_marginals(rng):
    pointer_positions = np.array([-1.2, -0.13, 0.77])
    anchor_positions = np.array([-0.5, -0.2, 0.1, 0.3])
    pointer_with_reference = np.repeat(pointer_positions, 2)
    size, anchor_size = pointer_with_reference.size, anchor_positions.size
    for _ in range(24):
        vector = rng.normal(size=size * anchor_size) + 1j * rng.normal(size=size * anchor_size)
        vector /= np.linalg.norm(vector)
        state = np.outer(vector, vector.conj())
        reduced = trace_anchor(state, size, anchor_size)
        relative_output = np.zeros_like(reduced)
        absolute_output = np.zeros_like(reduced)
        for kick, probability in zip((-2.1, -0.7, 0, 0.7, 2.1), (0.1, 0.2, 0.4, 0.2, 0.1), strict=True):
            absolute = np.exp(1j * kick * pointer_with_reference)
            anchor_part = np.exp(-1j * kick * anchor_positions)
            joint_phase = np.kron(absolute, anchor_part)
            relative_output += probability * trace_anchor(
                state * np.outer(joint_phase, joint_phase.conj()), size, anchor_size
            )
            absolute_output += probability * reduced * np.outer(absolute, absolute.conj())
        np.testing.assert_allclose(relative_output, absolute_output, atol=1e-14)


def check_recoil_and_support():
    fraction = 0.25
    half_width = 0.10
    variance = (pi / (2 * half_width)) ** 2
    shifts = np.array([[sqrt(variance), -sqrt(variance)], [-sqrt(variance), sqrt(variance)], [0, 0]])
    weights = np.array([fraction / 2, fraction / 2, 1 - fraction])
    added = (shifts.T * weights) @ shifts
    np.testing.assert_allclose(weights @ shifts, [0, 0], atol=1e-14)
    np.testing.assert_allclose(added, fraction * variance * np.array([[1, -1], [-1, 1]]))
    np.testing.assert_allclose(added @ np.ones(2), [0, 0], atol=1e-14)

    packet_half_width, pointer_half_width, anchor_half_width = 0.30, 0.10, 0.20
    total_half_width = packet_half_width + pointer_half_width + anchor_half_width + half_width
    gap = 1.60 - 2 * total_half_width
    np.testing.assert_allclose(gap, 0.20)
    return gap


def check_static_error(rng):
    half_distance, anchor_sigma = 0.80, 0.40
    limiting_error = erfc(half_distance / (anchor_sigma * sqrt(2))) / 2
    overlap_error = 0.5 * quad(
        lambda y: min(norm.pdf(y, -half_distance, anchor_sigma), norm.pdf(y, half_distance, anchor_sigma)),
        -np.inf,
        np.inf,
    )[0]
    np.testing.assert_allclose(overlap_error, limiting_error, rtol=1e-12)

    trials = 130_000
    shifted_position = half_distance + rng.normal(scale=anchor_sigma, size=trials)
    noise = np.zeros(trials)
    for count in range(1, 65):
        noise += rng.uniform(-0.65, 0.65, size=trials)
        if count == 1:
            single_mark_error = np.mean(shifted_position + noise < 0)
    long_record_error = np.mean(shifted_position + noise / count < 0)
    assert single_mark_error > long_record_error
    uncertainty = sqrt(limiting_error * (1 - limiting_error) / trials)
    assert abs(long_record_error - limiting_error) < 6 * uncertainty
    return limiting_error


def main():
    rng = np.random.default_rng(202612162033)
    check_marginals(rng)
    gap = check_recoil_and_support()
    floor = check_static_error(rng)
    print(f"Compact record gap: {gap:.4f} in the chosen length units")
    print(f"Shared Gaussian anchor error floor: {floor:.8%}")
    print("Checked 24 correlated marginal states, recoil balance and 130,000 shared-anchor simulations.")


if __name__ == "__main__":
    main()
