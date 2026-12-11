"""Recheck detection coincidences and the timing budget for a capture witness."""

import math

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.stats import binom


def pair_probability():
    # Kuroyama et al., 27 captures and the published rounded random-window rates.
    observed = np.array([12, 11, 4])
    background = np.array([0.605, 0.270, 0.089])
    shifted = np.r_[0.0, background[:-1]]
    contrast = shifted - background

    def score(probability):
        return np.dot(observed, contrast / (background + probability * contrast))

    maximum = brentq(score, 0.0, 0.99)
    assert math.isclose(maximum, 0.24505217, abs_tol=1e-7)
    zero_count_tail = binom.cdf(observed[0], sum(observed), background[0])
    assert math.isclose(zero_count_tail, 0.06699224, abs_tol=1e-8)
    print(f"Matched-pair probability, multinomial maximum: {maximum:.5f}")
    print(f"Zero-photon-window one-sided binomial tail: {zero_count_tail:.5f}")
    return maximum


def spin_report_scale():
    # Fujita et al., zero-illumination calibration at 1.65 T.
    slow_ms, fast_ms = 324, 5.68
    threshold = math.log(slow_ms / fast_ms) / (1 / fast_ms - 1 / slow_ms)
    parallel, antiparallel = (math.exp(-threshold / lifetime) for lifetime in (slow_ms, fast_ms))
    initialization = 1 / (1 + math.exp(-11.3 / 8.6))
    alpha = (parallel - antiparallel) * (2 * initialization - 1)
    assert math.isclose(threshold, 23.378587, abs_tol=1e-6)
    assert math.isclose(alpha, 0.5268253, abs_tol=1e-7)
    print(f"Best dwell threshold: {threshold:.3f} ms, population response amplitude {alpha/2:.4f}")
    return alpha


def accepted_pair_fraction(partner_probability, background_mean):
    # Condition on exactly one detected photon in the gate. The common e^-mean cancels.
    true_weight = partner_probability
    false_weight = (1 - partner_probability) * background_mean
    return true_weight / (true_weight + false_weight)


def gate_probability(window_over_jitter, end_to_end):
    return end_to_end * math.erf(window_over_jitter / (2 * math.sqrt(2)))


def optimal_purity_scale(end_to_end):
    def derivative_numerator(width):
        capture = gate_probability(width, end_to_end)
        derivative = end_to_end * math.exp(-width**2 / 8) / math.sqrt(2 * math.pi)
        return width * derivative - capture * (1 - capture)

    optimum = brentq(derivative_numerator, 1e-3, 15)
    capture = gate_probability(optimum, end_to_end)
    return capture / (optimum * (1 - capture))


def verify_timing(pair_mle, scale):
    rate_per_us = 0.055
    paper_fit = 0.31
    for probability, expected in ((paper_fit, 0.44960), (pair_mle, 0.37114)):
        ratio = accepted_pair_fraction(probability, 10 * rate_per_us)
        assert math.isclose(ratio, expected, abs_tol=1e-5)

    for probability, expected in ((paper_fit, 0.91470), (pair_mle, 0.69698)):
        purity_scale = optimal_purity_scale(probability)
        max_jitter = purity_scale * (scale * 2.6 - 1) / rate_per_us
        assert math.isclose(max_jitter, expected, abs_tol=1e-5)
        print(f"Maximum timing jitter for a predicted raw witness at 0.8 contrast: {max_jitter:.4f} us")

    timing_jitter = 0.5

    def counting_margin(width):
        true = gate_probability(width / timing_jitter, paper_fit)
        mean = rate_per_us * width
        purity = accepted_pair_fraction(true, mean)
        accepted = math.exp(-mean) * (true + (1 - true) * mean)
        return (scale * 2.6 * purity - 1) * math.sqrt(accepted)

    chosen = minimize_scalar(lambda width: -counting_margin(width), method="bounded", bounds=(0.01, 15))
    assert math.isclose(chosen.x, 1.18394, abs_tol=1e-4)
    print(f"Illustrative gate width at 0.5 us jitter: {chosen.x:.3f} us")


def verify_coherence_witness():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    witness = np.kron(x, x) - np.kron(y, y) + np.kron(z, z)
    for c in (0.0, 0.18, 0.8, 1.0):
        state = np.diag([0.5, 0.0, 0.0, 0.5])
        state[0, 3] = state[3, 0] = c / 2
        assert math.isclose(np.trace(state @ np.kron(z, z)), 1.0)
        assert np.isclose(np.trace(state @ witness), 1.0 + 2 * c)


if __name__ == "__main__":
    verify_timing(pair_probability(), spin_report_scale())
    verify_coherence_witness()
