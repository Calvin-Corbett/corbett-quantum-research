"""Verify the count-trigger comparison in a truncated two-mode Fock basis."""

from math import comb, cos, erf, exp, factorial, isclose, pi, sin, sqrt

import numpy as np


BRIGHT_MEAN = 0.5
PHOTON_CUTOFF = 18
FRACTION = 0.25 * sin(pi / 4) ** 2
SWITCH_FLAG_RATE = (1 - sqrt(pi / FRACTION) * erf(sqrt(FRACTION)) / 2) / 3
OCCUPATIONS = [(first, total - first) for total in range(PHOTON_CUTOFF + 1) for first in range(total + 1)]


def rotated_coherent_state(first_component, second_component):
    """Rotate each occupied Fock sector by the binomial splitter action."""
    return np.array([
        exp(-BRIGHT_MEAN / 2) * sqrt(BRIGHT_MEAN ** (first + second) / factorial(first + second))
        * sqrt(comb(first + second, first)) * first_component ** first * second_component ** second
        for first, second in OCCUPATIONS
    ])


def port_masks(left, right):
    exclusive_left = (left != 0) & (right == 0)
    exclusive_right = (right != 0) & (left == 0)
    exactly_one = np.array([(first == 0) != (second == 0) for first, second in OCCUPATIONS])
    return exclusive_left, exclusive_right, exactly_one


def path_probabilities(left, right, accepted):
    return np.dot(left[accepted], left[accepted]), np.dot(right[accepted], right[accepted])


def echo(left, right, trigger):
    """Coherent switch flag and two count registers before their direct inverse."""
    flags_amplitudes = np.sqrt([1 - SWITCH_FLAG_RATE, SWITCH_FLAG_RATE])
    positive = np.outer(flags_amplitudes, left)
    negative = np.outer(flags_amplitudes, right)
    unresolved = np.stack([np.ones_like(trigger), ~trigger])
    cross_block = np.outer(positive.ravel(), negative.ravel())
    surviving_cross_block = cross_block * np.outer(unresolved.ravel(), unresolved.ravel())
    return positive.ravel() @ surviving_cross_block @ negative.ravel()


def close(actual, expected):
    assert isclose(actual, expected, rel_tol=5e-10, abs_tol=1e-12), (actual, expected)


def main():
    accepted_at_alignment = SWITCH_FLAG_RATE * (1 - exp(-BRIGHT_MEAN))
    for rotation in (0.0, 0.000001, 0.001, 0.04, 0.22, pi / 4):
        left = rotated_coherent_state(cos(rotation), sin(rotation))
        right = rotated_coherent_state(sin(rotation), -cos(rotation))
        close(left @ left, 1)
        close(right @ right, 1)
        close(left @ right, exp(-BRIGHT_MEAN))
        if rotation > 0:
            assert np.all((left != 0) & (right != 0))

        exclusive_left, exclusive_right, exactly_one = port_masks(left, right)
        exact_trigger = exclusive_left | exclusive_right
        one_port_probabilities = path_probabilities(left, right, exactly_one)
        exact_path_probabilities = path_probabilities(left, right, exact_trigger)
        expected_exact = accepted_at_alignment if rotation == 0 else 0
        for probability in exact_path_probabilities:
            close(SWITCH_FLAG_RATE * probability, expected_exact)

        correct = np.array([first > 0 and second == 0 for first, second in OCCUPATIONS])
        a, b = path_probabilities(left, right, correct)
        large_mean = BRIGHT_MEAN * cos(rotation) ** 2
        small_mean = BRIGHT_MEAN * sin(rotation) ** 2
        close(a, exp(-small_mean) * (1 - exp(-large_mean)))
        close(b, exp(-large_mean) * (1 - exp(-small_mean)))
        if rotation == pi / 4:
            assert np.allclose(left ** 2, right ** 2, rtol=5e-10, atol=1e-12)

        close(one_port_probabilities[0], one_port_probabilities[1])
        q_one = SWITCH_FLAG_RATE * one_port_probabilities[0]
        for prior in (0.12, 0.5, 0.73):
            sharp_positive = prior * SWITCH_FLAG_RATE * one_port_probabilities[0]
            sharp_negative = (1 - prior) * SWITCH_FLAG_RATE * one_port_probabilities[1]
            close(sharp_positive / (sharp_positive + sharp_negative), prior)
        w_strict = echo(left, right, exact_trigger)
        w_one = echo(left, right, exactly_one)
        w_switch = echo(left, right, np.ones_like(exact_trigger))
        w_coherent = echo(left, right, np.zeros_like(exact_trigger))
        close(w_strict, (1 - expected_exact) ** 2)
        close(w_one, (1 - q_one) ** 2)
        close(w_switch, (1 - SWITCH_FLAG_RATE) ** 2)
        close(w_coherent, 1)
        print(f"angle={rotation:.6f}  error={b / (a + b):.8g}  exact echo={w_strict:.9f}  one-port echo={w_one:.9f}")

    print("Checked Fock-basis support, optical overlap, Born weights and projected echo on six settings.")


if __name__ == "__main__":
    main()
