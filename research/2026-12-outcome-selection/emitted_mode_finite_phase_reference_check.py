"""Check excitation-conserving exact readout of a mixed emitted mode."""

from math import exp, lgamma, log, sqrt

import numpy as np
from scipy.linalg import expm


def displacement(amplitude, dimension=40):
    annihilation = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    return expm(amplitude * (annihilation.T - annihilation))


def sector_vectors(operation, total, reference):
    numbers = np.array(sorted(total - k for k in reference if k <= total))
    coefficient = np.array([reference[total - m] for m in numbers])
    return numbers, operation[numbers, :2] * coefficient[:, None]


def check_two_levels(plus, minus):
    for levels in ((0,), (0, 1), (1, 3), (0, 4)):
        coherence = {level: 1 / sqrt(len(levels)) for level in levels}
        for sector in range(min(levels), 8):
            _, plus_vectors = sector_vectors(plus, sector, coherence)
            _, minus_vectors = sector_vectors(minus, sector, coherence)
            assert np.linalg.matrix_rank(plus_vectors) == plus_vectors.shape[0]
            assert np.linalg.matrix_rank(minus_vectors) == minus_vectors.shape[0]


def probability_formula(total, beta, eta):
    x = beta**2
    inverse = [3 * exp(x + lgamma(m + 1) - m * log(x)) for m in range(total - 2, total + 1)]
    denominator = max(inverse[0] + inverse[2], 4 * inverse[1])
    return 8 * (eta + (1 - eta) * ((total - 1 - x) / beta) ** 2) / denominator


def check_three_levels(plus, minus, beta, eta):
    reference = {0: 1 / sqrt(3), 1: 1 / sqrt(3), 2: 1 / sqrt(3)}
    total_rate = 0.0
    occupations = np.array([eta, 1 - eta])
    for sector in range(2, 21):
        _, vp = sector_vectors(plus, sector, reference)
        _, vm = sector_vectors(minus, sector, reference)
        plus_null = np.linalg.svd(vp, full_matrices=True)[0][:, -1]
        minus_null = np.linalg.svd(vm, full_matrices=True)[0][:, -1]
        confidence_weight = 1 / (1 + abs(plus_null @ minus_null))
        eplus = confidence_weight * np.outer(minus_null, minus_null)
        eminus = confidence_weight * np.outer(plus_null, plus_null)
        assert np.linalg.eigvalsh(np.eye(3) - eplus - eminus).min() >= -2e-15

        sp = (vp * occupations) @ vp.T
        sm = (vm * occupations) @ vm.T
        np.testing.assert_allclose(np.trace(eplus @ sm), 0, atol=1e-15)
        np.testing.assert_allclose(np.trace(eminus @ sp), 0, atol=1e-15)
        probability = probability_formula(sector, beta, eta)
        np.testing.assert_allclose(np.trace(eplus @ sp), probability, rtol=5e-11, atol=1e-20)
        np.testing.assert_allclose(np.trace(eminus @ sm), probability, rtol=5e-11, atol=1e-20)
        # Number-diagonal reference preparation deletes the sector off-diagonals.
        np.testing.assert_allclose(np.diag(sp), np.diag(sm), atol=1e-15)
        total_rate += probability

    # Bound any omitted report by the total probability reaching its sectors.
    full_signal_weights = (plus[:, :2] ** 2) @ occupations
    assert sum(full_signal_weights[19:]) < 1e-20
    return total_rate


def main():
    beta, eta = 1 / (2 * sqrt(2)), 0.5
    plus, minus = displacement(beta), displacement(-beta)
    check_two_levels(plus, minus)
    total = check_three_levels(plus, minus, beta, eta)
    first = probability_formula(2, beta, eta)
    echo = 1 - total / 2
    np.testing.assert_allclose([first, total, echo], [0.06499008197328, 0.07695665783956, 0.96152167108022])
    print(f"Exact labels in sector two and across all sectors: {first:.8%}, {total:.8%}")
    print(f"Bell fidelity ceiling for that proposed early choice: {echo:.8%}")
    print("Checked two-level rank, 19 three-level sectors, and dephased reference symmetry.")


if __name__ == "__main__":
    main()
