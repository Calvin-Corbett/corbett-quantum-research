"""Audit the photon-heralded source witness from published Pauli counts.

Requires NumPy. Counts and readout matrices: Ruskuc et al. (Nature, 2025),
Supplementary Information P.1 and P.2, https://arxiv.org/html/2402.16224v2.
"""

import math

import numpy as np


# Observed outcomes 00, 01, 10, 11 in each row. Only the three Pauli settings
# in the fixed Bell witness are needed. Matrix columns label prepared states.
SINGLE_CLICK = (
    [[1493, 489, 492, 1385], [1472, 492, 486, 1442], [356, 1646, 1673, 349]],
    [[.959, .052, .044, .002], [.018, .925, .001, .042],
     [.023, .001, .937, .051], [.000, .022, .018, .905]],
)
DOUBLE_CLICK = (
    [[134, 29, 35, 129], [119, 36, 35, 117], [15, 122, 102, 19]],
    [[.936, .052, .049, .003], [.027, .911, .001, .048],
     [.035, .002, .923, .051], [.001, .034, .027, .898]],
)


def measure_witness(counts, calibration, alpha=0.05):
    """Evaluate the linear Bell witness and a counting-only Hoeffding bound."""
    counts = np.asarray(counts)
    totals = counts.sum(axis=1)
    observed = counts / totals[:, None]
    calibration = np.asarray(calibration, dtype=float)
    calibration /= calibration.sum(axis=0)
    parity = np.array([1, -1, -1, 1])
    parity_weights = np.linalg.solve(calibration.T, parity)
    xx, yy, zz = observed @ parity_weights
    fidelity = (1 + xx + yy - zz) / 4
    fidelity_raw = (1 + np.array([1, 1, -1]) @ observed @ parity) / 4
    margin = np.ptp(parity_weights) * math.sqrt(
        math.log(1 / alpha) * sum(1 / totals) / 2
    ) / 4
    return totals, fidelity_raw, fidelity, margin


def max_separable_fraction(fidelity):
    # A separable two-qubit state has fidelity <= 1/2 with |Psi+>.
    return min(1.0, 2 * (1 - fidelity))


def timing_noise_factor(detuning_mhz, jitter_ns):
    phase_sigma = math.tau * detuning_mhz * jitter_ns / 1000
    return math.exp(-phase_sigma ** 2 / 2)


def main():
    for name, dataset, expected_total, reference in (
        ("single click", SINGLE_CLICK, 11775, .723),
        ("two clicks", DOUBLE_CLICK, 892, .81),
    ):
        totals, raw, fidelity, margin = measure_witness(*dataset)
        assert totals.sum() == expected_total
        assert abs(fidelity - reference) < .012
        lower = fidelity - margin
        print(f"{name}: XX, YY, ZZ totals {totals.tolist()}")
        print(f"  raw linear fidelity {raw:.5f}, corrected {fidelity:.5f}")
        print(f"  counting-only 95% lower fidelity {lower:.5f}")
        print(f"  separable fraction <= {max_separable_fraction(fidelity):.5f} at point")
        print(f"  separable fraction <= {max_separable_fraction(lower):.5f} at 95%")
        assert .5 < lower < fidelity < 1

    # At the same observed fidelity, a Bell state mixed with label 01 alone
    # attains the bound. Verify by explicit density matrix arithmetic.
    bell = np.array([0, 1, 1, 0]) / math.sqrt(2)
    label = np.array([0, 1, 0, 0])
    for q in np.linspace(0, 1, 101):
        rho = (1 - q) * np.outer(bell, bell) + q * np.outer(label, label)
        assert abs(max_separable_fraction(bell @ rho @ bell) - q) < 1e-14

    for jitter_ns in (0, 1, 5, 10):
        factor = timing_noise_factor(31, jitter_ns)
        print(f"31 MHz with {jitter_ns:2} ns synthetic RMS jitter: {factor:.5f}")
    assert math.isclose(timing_noise_factor(31, 0), 1)
    assert .60 < timing_noise_factor(31, 5) < .63
    assert .14 < timing_noise_factor(31, 10) < .16


if __name__ == "__main__":
    main()
