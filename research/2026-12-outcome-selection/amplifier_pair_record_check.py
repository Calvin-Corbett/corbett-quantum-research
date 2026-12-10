"""Check record information and reversal bounds in pair amplifiers."""

from math import acosh, asinh, pi, sqrt

import numpy as np
from scipy.linalg import expm, eigh_tridiagonal
from scipy.optimize import brentq
from scipy.stats import binom


def pair_probabilities(gain, seed, size):
    count = np.arange(size)
    ratio = 1 - 1 / gain
    distribution = (ratio**count) / gain
    if seed:
        distribution = distribution * (count + 1) / gain
    return distribution


def total_variation(pair_first, pair_second):
    first = np.outer(pair_first, pair_second)
    return np.abs(first - first.T).sum() / 2


def verify_marginal_records():
    checks = 0
    for gain in (1, 1.01, 1.5, 2, 6, 12):
        size = max(70, int(36 * gain))
        p_empty = pair_probabilities(gain, 0, size)
        p_occupied = pair_probabilities(gain, 1, size)
        assert np.isclose(p_empty.sum(), 1)
        assert np.isclose(p_occupied.sum(), 1)
        signal_seeded = np.r_[0, p_occupied[:-1]]
        n = np.arange(size)
        for efficiency in (0, 0.13, 0.5, 0.83, 1):
            thinning = binom.pmf(n[:, None], n[None, :], efficiency)
            blank = thinning @ p_empty
            sig = thinning @ signal_seeded
            idler = thinning @ p_occupied
            denominator = 1 + 2 * efficiency * (gain - 1)
            assert np.isclose(total_variation(sig, blank), efficiency * gain / denominator,
                              rtol=0, atol=2e-12)
            assert np.isclose(total_variation(idler, blank), efficiency * (gain - 1) / denominator,
                              rtol=0, atol=2e-12)
            checks += 1

        for efficiency in (0, 0.26, 0.6, 0.98):
            denominator = gain - (gain - 1) * efficiency
            perfect_signal = p_empty @ (efficiency**n)
            perfect_idler = p_occupied @ (efficiency**(n+1))
            assert np.isclose(perfect_signal, 1 / denominator, atol=1e-12)
            assert np.isclose(perfect_idler, efficiency / denominator**2, atol=1e-12)
            checks += 1
    print(f"{checks} marginal discrimination, loss and exact-count cases passed")


def verify_exact_and_reversed_pair_numbers():
    checks = 0
    for gain in (1.001, 1.1, 1.5, 2.4, 4):
        size = 260
        for seed in (0, 1):
            r = acosh(sqrt(gain))
            n = np.arange(size)
            coupling = np.sqrt((n[:-1] + 1) * (n[:-1] + 1 + seed))
            generator = np.diag(coupling, -1) - np.diag(coupling, 1)
            amplifier = expm(r * generator)
            predicted = pair_probabilities(gain, seed, size)
            actual = np.abs(amplifier[:, 0])**2
            assert np.allclose(predicted, actual, atol=2e-12, rtol=0)
            assert np.allclose(amplifier.T @ amplifier[:, 0], np.eye(size)[:, 0],
                               atol=2e-12, rtol=0)
            for reported in (0, 1, 3, 6):
                after_reversal = np.abs(amplifier[reported, :])**2
                expected_idler = (2*gain - 1)*reported + (gain - 1)*(seed + 1)
                assert np.isclose(n @ after_reversal, expected_idler, atol=5e-7, rtol=0)
                checks += 1
    for gain in (1, 2, 10, 200, 5000):
        n = int(37 * gain) + 1
        p0 = pair_probabilities(gain, 0, n)
        p1 = pair_probabilities(gain, 1, n)
        echo = np.sqrt(p0 * p1).sum()**2
        assert pi / 4 <= echo <= 1 + 1e-12
        checks += 1
    assert abs(echo - pi/4) < 0.0002
    print(f"{checks} exact squeeze, record and reversal controls passed")


def verify_continuous_count_record():
    branch_a = np.array([1.])
    branch_b = branch_a.copy()
    for count in range(1, 81):
        k = np.arange(count)
        left_a = (2 + k) / (count + 2)
        left_b = (1 + k) / (count + 2)
        branch_a = np.r_[branch_a * (1 - left_a), 0.] + np.r_[0., branch_a * left_a]
        branch_b = np.r_[branch_b * (1 - left_b), 0.] + np.r_[0., branch_b * left_b]
        k = np.arange(count + 1)
        assert np.allclose(branch_a, 2 * (k + 1) / ((count + 1) * (count + 2)))
        assert np.allclose((branch_a + branch_b) / 2, 1 / (count + 1))
        assert np.allclose(branch_a / (branch_a + branch_b), (k + 1) / (count + 2))
        if count == 1:
            assert np.isclose(np.maximum(branch_a, branch_b).sum() / 2, 2/3)
    print("80 continuous idler count-history cases passed")


def verify_finite_pump():
    checks = 0
    minimum_one_pair, maximum_one_pair = np.inf, 0
    for total_atoms in (200, 250, 300, 400, 500):
        n = np.arange(total_atoms // 2 + 1)
        k = n[:-1]
        coupling = (k+1) * np.sqrt((total_atoms - 2*k) * (total_atoms - 2*k - 1))
        frequencies, vectors = eigh_tridiagonal(np.zeros_like(n, dtype=float),
                                               coupling / total_atoms)

        def transfer_matrix(pulse_area):
            return (vectors * np.exp(-1j * pulse_area * frequencies)) @ vectors.T

        for pre_pair_mean in (1.3, 1.4, 1.5):
            def calibration(pulse_area):
                return n @ np.abs(transfer_matrix(pulse_area)[:, 0])**2 - pre_pair_mean

            amplitude = brentq(calibration, asinh(sqrt(pre_pair_mean)) - 0.15,
                              asinh(sqrt(pre_pair_mean)) + 0.15)
            counts_after_inverse = n @ np.abs(transfer_matrix(amplitude).conj().T)**2
            assert np.isclose(counts_after_inverse[0], pre_pair_mean, atol=1e-10)
            assert np.argmin(counts_after_inverse[1:]) == 0
            minimum_one_pair = min(minimum_one_pair, counts_after_inverse[1])
            maximum_one_pair = max(maximum_one_pair, counts_after_inverse[1])
            checks += 1
    print(f"{checks} resonant finite-pump tests passed; occupied-record floor ranges "
          f"from {minimum_one_pair:.6f} to {maximum_one_pair:.6f} pairs")


if __name__ == "__main__":
    verify_marginal_records()
    verify_exact_and_reversed_pair_numbers()
    verify_continuous_count_record()
    verify_finite_pump()
    intermediate_pairs, residual_pairs = 1.4, 0.65
    print(f"Linnemann ideal-calibration point bounds: any count <= "
          f"{residual_pairs/intermediate_pairs:.6f}, nonzero count <= "
          f"{residual_pairs/(1+3*intermediate_pairs):.6f}")
