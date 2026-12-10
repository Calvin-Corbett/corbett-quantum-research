"""Check Bell correlations, thresholds, and reversal for outcome-dependent clocks."""

import argparse
from pathlib import Path
import urllib.request

import numpy as np
from scipy.integrate import quad
from scipy.optimize import root

from bell_setting_dependent_deadline_check import OUTPUTS, SIGNS, URL, read_archive, score


def clock_score(time, ratio, label_score, marginal_score):
    survival_fast, survival_slow = np.exp(-ratio * time), np.exp(-time)
    bias = 1 - survival_fast - survival_slow
    gain = survival_slow - survival_fast
    return 2 * bias**2 + marginal_score * bias * gain + label_score * gain**2


def critical_ratio(label_score, marginal_score, initial_guess):
    def equations(parameters):
        time, ratio = parameters
        slow, fast = np.exp(-time), np.exp(-ratio * time)
        bias, gain = 1 - slow - fast, slow - fast
        bias_derivative, gain_derivative = slow + ratio * fast, -slow + ratio * fast
        return (
            clock_score(time, ratio, label_score, marginal_score) - 2,
            4 * bias * bias_derivative
            + marginal_score * (bias * gain_derivative + gain * bias_derivative)
            + 2 * label_score * gain * gain_derivative,
        )

    result = root(equations, initial_guess, tol=1e-10)
    if not result.success:
        raise RuntimeError(result.message)
    time, ratio = result.x
    assert time > 0 and ratio > 2
    step = time * 1e-3
    assert clock_score(time - step, ratio, label_score, marginal_score) < 2
    assert clock_score(time + step, ratio, label_score, marginal_score) < 2
    np.testing.assert_allclose(equations(result.x), [0, 0], atol=1e-10)
    return time, ratio


def check_clock_probabilities(rng):
    count = 78
    outcomes = np.array(OUTPUTS)
    for _ in range(count):
        probability = rng.dirichlet(np.ones(4), size=(2, 2))
        correlation = score(probability.reshape(2, 2, 2, 2))
        marginals = np.sum(SIGNS * (probability @ outcomes.sum(axis=1)))
        time, ratio = rng.uniform(0.03, 2), rng.uniform(1.1, 40)
        survival = np.exp(-time * np.array([ratio, 1]))
        local_mean = 1 - 2 * survival
        direct = np.sum(SIGNS * (probability @ np.outer(local_mean, local_mean).ravel()))
        np.testing.assert_allclose(direct, clock_score(time, ratio, correlation, marginals), atol=1e-14)
    return count


def check_reversal(rng):
    count = 80
    for _ in range(count):
        fast, slow = sorted(rng.uniform(0.08, 2, size=2), reverse=True)
        deadline = rng.uniform(0.05, 8)
        crossing = np.log(fast / slow) / (fast - slow)
        boundary = min(crossing, deadline)
        time_distance = np.exp(-slow * boundary) - np.exp(-fast * boundary)
        integral, _ = quad(
            lambda t: min(fast * np.exp(-fast * t), slow * np.exp(-slow * t)),
            0, deadline,
            points=[boundary],
        )
        success = integral + np.exp(-fast * deadline)
        np.testing.assert_allclose(success, 1 - time_distance, atol=1e-13)

        sample = rng.uniform(0, deadline)
        density = np.array([fast * np.exp(-fast * sample), slow * np.exp(-slow * sample)])
        filter_weights = np.sqrt(min(density) / density)
        np.testing.assert_allclose(filter_weights * np.sqrt(density), np.sqrt(np.min(density)))
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--archive", type=Path)
    args = parser.parse_args()
    rng = np.random.default_rng(729)
    count = check_clock_probabilities(rng) + check_reversal(rng)
    ideal_time, ideal_ratio = critical_ratio(2 * np.sqrt(2), 0, (0.14, 24.4))
    print(f"{count} clock distribution and reversal checks passed.")
    print(f"Maximally entangled: critical fast/slow ratio {ideal_ratio:.6f}, scaled time {ideal_time:.6f}")
    distance_at_threshold = (
        np.exp(-np.log(ideal_ratio) / (ideal_ratio - 1))
        - np.exp(-ideal_ratio * np.log(ideal_ratio) / (ideal_ratio - 1))
    )
    print(f"Joint reversal probability at threshold: {(1 - distance_at_threshold)**2:.9f}")
    gain = 2**(-1/4)
    balanced_ratio = np.log((1 - gain) / 2) / np.log((1 + gain) / 2)
    print(f"Maximally entangled with unbiased time labels: critical ratio {balanced_ratio:.6f}")

    if args.archive:
        archive = args.archive.read_bytes()
    else:
        request = urllib.request.Request(URL, headers={"User-Agent": "Bell-record-check/1.0"})
        with urllib.request.urlopen(request, timeout=35) as response:
            archive = response.read()
    counts, _ = read_archive(archive)
    probability = counts / counts.sum(axis=(2, 3), keepdims=True)
    label_score = score(probability)
    marginal_score = np.sum(
        SIGNS * (probability.reshape(2, 2, 4) @ np.array([2, 0, 0, -2]))
    )
    time, ratio = critical_ratio(label_score, abs(marginal_score), (0.015, 370))
    print(f"ETH label data: S={label_score:.9f}, signed marginal term {marginal_score:.9f}")
    print(f"Predicted with timing encoder: critical ratio {ratio:.6f}, scaled time {time:.6f}")
    alternate_time, alternate_ratio = critical_ratio(
        label_score, -abs(marginal_score), (0.015, 380)
    )
    print(f"Reverse polarity: critical ratio {alternate_ratio:.6f}, scaled time {alternate_time:.6f}")


if __name__ == "__main__":
    main()
