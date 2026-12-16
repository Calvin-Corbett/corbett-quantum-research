"""Verify the local support witness and limits on repairing a remote trigger."""

from math import exp, sqrt

import numpy as np
from scipy.optimize import minimize_scalar


def projector(vector):
    return np.outer(vector, vector.conj())


def setup(overlap):
    u = np.array([1.0, 0.0])
    v = np.array([overlap, sqrt(1 - overlap ** 2)])
    phase_positive = np.kron([1, 1], u) / sqrt(2)
    phase_negative = np.kron([1, -1], v) / sqrt(2)
    support = projector(phase_positive) + projector(phase_negative)
    return support, phase_positive, phase_negative


def path_projector(label):
    return np.kron(np.diag([1, 0] if label == 0 else [0, 1]), np.eye(2))


def lower_probability(c, fidelity):
    if fidelity <= c:
        return 0.0
    return 1 - (sqrt(c * fidelity) + sqrt((1 - c) * (1 - fidelity))) ** 2


def check_support_bounds():
    cases = 0
    for overlap in (0.0, 0.18, 0.43, 0.72, exp(-0.08), 0.98, 1.0):
        support, phase_positive, phase_negative = setup(overlap)
        complement = np.eye(4) - support
        c = (1 + overlap) / 2
        for label, sign in enumerate((1, -1)):
            path = path_projector(label)
            conditional = (phase_positive + sign * phase_negative) / sqrt(2)
            np.testing.assert_allclose(conditional @ path @ conditional, c, atol=1e-12)
            np.testing.assert_allclose(conditional @ complement @ conditional, 0, atol=1e-12)
            eigenvalues, eigenvectors = np.linalg.eigh(path @ support @ path)
            np.testing.assert_allclose(eigenvalues[-1], c, atol=1e-12)
            for fidelity in (0.5, 0.77, 0.95, 0.99, 0.999, 1.0):
                bound = lower_probability(c, fidelity)
                if c < fidelity < 1:
                    optimum = minimize_scalar(
                        lambda multiplier: np.linalg.eigvalsh(support + multiplier * path)[-1] - multiplier * fidelity,
                        bounds=(0, 100), method='bounded', options={'xatol': 1e-11},
                    )
                    assert optimum.success
                    np.testing.assert_allclose(1 - optimum.fun, bound, atol=1e-10)
                if fidelity <= c:
                    saturating = conditional
                elif fidelity == 1:
                    saturating = eigenvectors[:, -1]
                else:
                    in_path = eigenvectors[:, -1]
                    in_support = support @ in_path / sqrt(c)
                    outside_path = (in_support - sqrt(c) * in_path) / sqrt(1 - c)
                    saturating = sqrt(fidelity) * in_path + sqrt(1 - fidelity) * outside_path
                assert saturating @ path @ saturating >= fidelity - 1e-12
                np.testing.assert_allclose(saturating @ complement @ saturating, bound, atol=1e-12)
                cases += 1
    return cases


def check_repair_cap():
    overlap = exp(-0.08)
    support, _, _ = setup(overlap)
    complement = np.eye(4) - support
    positive, negative = path_projector(0), path_projector(1)
    ideal = support / 2
    event = positive @ ideal @ positive + negative @ ideal @ negative
    np.testing.assert_allclose(np.trace(complement @ event), (1 - overlap ** 2) / 2)
    assert np.linalg.eigvalsh(ideal - 1e-6 * event)[0] < -1e-9
    for noise in (0.002, 0.02, 0.1, 0.6, 1.0):
        baseline = (1 - noise) * ideal + noise * np.eye(4) / 4
        eigenvalues, eigenvectors = np.linalg.eigh(baseline)
        whitener = (eigenvectors / np.sqrt(eigenvalues)) @ eigenvectors.T
        cap = 1 / np.linalg.eigvalsh(whitener @ event @ whitener)[-1]

        # Bisection on the least eigenvalue uses positivity directly.
        feasible, infeasible = 0.0, 1.0
        for _ in range(48):
            midpoint = (feasible + infeasible) / 2
            if np.linalg.eigvalsh(baseline - midpoint * event)[0] >= 0:
                feasible = midpoint
            else:
                infeasible = midpoint
        np.testing.assert_allclose(cap, feasible, atol=1e-12)
        assert cap <= np.trace(complement @ baseline) / np.trace(complement @ event) + 1e-12


if __name__ == '__main__':
    checked = check_support_bounds()
    check_repair_cap()
    overlap = exp(-0.08)
    c = (1 + overlap) / 2
    q = 0.25
    print(f'ordinary conditional agreement={c:.9f}')
    print(f'all-trial failure floor, sharp={q * lower_probability(c, 1):.9f}')
    print(f'all-trial failure floor, 99% agreement={q * lower_probability(c, 0.99):.9f}')
    print(f'all-trial failure for calibrated projection={q * (1 - overlap ** 2) / 2:.9f}')
    print(f'Checked {checked} support bounds and five noisy positivity limits.')
