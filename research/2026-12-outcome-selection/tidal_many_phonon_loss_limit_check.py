"""Check all-trial exact selection for a damped two-mode fixed-number probe."""

from math import atan, comb, cos, exp, pi, sin, sqrt

import numpy as np


def attenuated_state(excitations, transmission, phase):
    dimension = excitations + 1
    output = np.zeros((dimension**2, dimension**2), dtype=complex)
    for lost_c in range(dimension):
        for lost_d in range(dimension):
            component = np.zeros((dimension, dimension), dtype=complex)
            if lost_d == 0:
                component[excitations - lost_c, 0] += (
                    np.exp(-1j * phase) * sqrt(comb(excitations, lost_c) / 2)
                    * transmission ** ((excitations - lost_c) / 2) * (1 - transmission) ** (lost_c / 2)
                )
            if lost_c == 0:
                component[0, excitations - lost_d] += (
                    np.exp(1j * phase) * sqrt(comb(excitations, lost_d) / 2)
                    * transmission ** ((excitations - lost_d) / 2) * (1 - transmission) ** (lost_d / 2)
                )
            flattened = component.ravel()
            output += np.outer(flattened, flattened.conj())
    return output


def check_loss_sectors():
    for excitations in (1, 2, 4, 7):
        for transmission in (0.39, 0.8, 1):
            phase = 0.29
            plus = attenuated_state(excitations, transmission, phase)
            minus = attenuated_state(excitations, transmission, -phase)
            dimension = excitations + 1
            labels = (np.arange(dimension)[:, None] + np.arange(dimension)).ravel()
            no_loss = labels == excitations
            erased = plus.copy()
            erased[np.ix_(no_loss, no_loss)] = minus[np.ix_(no_loss, no_loss)]
            np.testing.assert_allclose(erased, minus, atol=2e-14)
            np.testing.assert_allclose(np.trace(plus), 1, atol=2e-14)
            pp = plus[np.ix_(no_loss, no_loss)]
            mm = minus[np.ix_(no_loss, no_loss)]
            survival = np.trace(pp).real
            np.testing.assert_allclose(survival, transmission**excitations)
            cross_weight = sqrt(max(0, np.trace(pp @ mm).real))
            np.testing.assert_allclose(survival - cross_weight, transmission**excitations * (1 - abs(cos(2 * phase))))


def check_optimum():
    for ratio in (0.4, 2, 4, 16):
        optimum = pi / 4 if ratio <= 2 else atan(2 / ratio)
        peak = exp(-ratio * optimum) * (1 - cos(2 * optimum))
        grid = np.linspace(0, pi, 20_001)
        discrete_peak = np.max(np.exp(-ratio * grid) * (1 - abs(np.cos(2 * grid))))
        np.testing.assert_allclose(discrete_peak, peak, rtol=8e-5)
    comparison_peak = exp(-4 * atan(0.5)) * (1 - cos(2 * atan(0.5)))
    astronomical_ratio = 1e-3 / 2.54684719672595e-14
    gravity_peak = exp(-astronomical_ratio * atan(2 / astronomical_ratio)) * 8 / (astronomical_ratio**2 + 4)
    np.testing.assert_allclose([comparison_peak, gravity_peak], [0.0626068133165, 7.02274342663e-22], rtol=4e-11, atol=0)
    return comparison_peak, gravity_peak


def check_correctable_code():
    dimension = 5
    one_mode = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    c, d = np.kron(one_mode, np.eye(dimension)), np.kron(np.eye(dimension), one_mode)
    basis = np.eye(dimension**2)
    code = np.column_stack(((basis[:, 4 * dimension] + basis[:, 4]) / sqrt(2), basis[:, 2 * dimension + 2]))
    np.testing.assert_allclose(code.T @ c.T @ c @ code, 2 * np.eye(2))
    np.testing.assert_allclose(code.T @ d.T @ d @ code, 2 * np.eye(2))
    for matrix in (c, d, c.T @ d, d.T @ c, c.T @ c - d.T @ d):
        np.testing.assert_allclose(code.T @ matrix @ code, np.zeros((2, 2)), atol=2e-14)


def main():
    check_loss_sectors()
    example, gravity = check_optimum()
    check_correctable_code()
    print(f"Optimal exact fraction at kappa/J=4: {example:.8%}")
    print(f"Tabletop gravity benchmark per-attempt ceiling: {gravity:.8e}")
    print("Checked twelve attenuated probes, four optimization regimes, and an exact single-loss code.")


if __name__ == "__main__":
    main()
