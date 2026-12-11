"""Verify the traveling-pulse entanglement witness and readout calculations."""

import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from scipy.special import erf


X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULIS = (X, Y, Z)


def hybrid_state(overlap, phase):
    plus = np.sqrt((1 + overlap)/2)
    minus = np.sqrt((1 - overlap)/2)
    first = np.array([plus, minus, 0, 0])
    second = np.array([0, 0, plus, -minus])
    branches = np.stack((first, second))
    return branches.T @ np.array([[1, phase], [phase, 1]]) @ branches / 2


def negativity(state):
    partial_transpose = state.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)
    eigenvalues = np.linalg.eigvalsh(partial_transpose)
    return -sum(eigenvalues[eigenvalues < 0])


def phase_bin_overlap(detected_strength):
    harmonics = np.arange(1, 81)
    terms = ((-1.0)**(harmonics + 1) * np.exp(-4 * harmonics**2 * detected_strength)
             / (4 * harmonics**2 - 1))
    return 2/np.pi + 4/np.pi * terms.sum()


def homodyne_score(strength, efficiency, phase, qubit_contrast):
    detected = efficiency * strength
    label = erf(np.sqrt(detected))
    corrected = phase * np.exp(-(1 - efficiency) * strength) * phase_bin_overlap(detected)
    return 2 * qubit_contrast * np.hypot(label, corrected)


def ideal_field_optimum(efficiency, phase, qubit_contrast):
    optimum = np.log(efficiency / ((1-efficiency)*phase**2)) / (2 * (2*efficiency-1))
    overlap = np.exp(-efficiency * optimum)
    residual = phase * np.exp(-(1-efficiency) * optimum)
    return optimum, 2 * qubit_contrast * np.sqrt(1 - overlap**2 + residual**2)


def check_formulas():
    rng = np.random.default_rng(215)
    for _ in range(120):
        overlap, phase, selected = rng.uniform(0, 1, 3)
        state = hybrid_state(overlap, phase)
        expected = (np.sqrt((1 + phase)**2 - 4*phase*overlap**2) - (1 - phase))/4
        np.testing.assert_allclose(negativity(state), expected, atol=1e-13)
        dephased = hybrid_state(overlap, 0)
        mixture = (1-selected)*state + selected*dephased
        assert negativity(mixture) <= (1-selected)/2 + 1e-13
        correlations = np.array([[np.trace(state @ np.kron(left, right)).real for right in PAULIS]
                                 for left in PAULIS])
        singular = np.linalg.svd(correlations, compute_uv=False)
        np.testing.assert_allclose(2*np.linalg.norm(singular[:2]),
                                   2*np.sqrt(1 - overlap**2 + phase**2), atol=1e-13)

    for u in (0.03, 0.25, 1.1, 2.5, 9.0):
        wave_number = 2*np.sqrt(u)
        zeros = ((np.arange(60) + 0.5) * np.pi / wave_number)
        integral = quad(lambda p: np.exp(-p*p)*abs(np.cos(wave_number*p)), 0, 9,
                        points=zeros[zeros < 9], epsabs=1e-12)[0] * 2/np.sqrt(np.pi)
        np.testing.assert_allclose(phase_bin_overlap(u), integral, atol=1e-12)


def main():
    check_formulas()
    for pulses, measured in ((1, 0.192), (2, 0.135)):
        print(f"Reported N for {pulses} pulse(s): {measured:.3f}, "
              f"upper early sharp fraction {1-2*measured:.3f}")

    cavity_escape = 2.23/(2.23+0.22)
    phase, qubit_contrast = 0.90, 0.94
    print("line efficiency  total efficiency   homodyne D,S   ideal field D,S")
    for line in (0.90, 0.95, 0.98, 1.0):
        efficiency = cavity_escape * line
        def score(strength):
            return homodyne_score(strength, efficiency, phase, qubit_contrast)

        optimum = minimize_scalar(lambda strength: -score(strength), bounds=(0.02, 12),
                                  method="bounded")
        assert optimum.success
        assert -optimum.fun >= max(map(score, np.linspace(0.02, 12, 1200)))
        low_ceiling = 2*qubit_contrast*np.hypot(erf(np.sqrt(efficiency*0.02)), phase)
        high_ceiling = 2*qubit_contrast*np.hypot(1, phase*np.exp(-(1-efficiency)*12))
        assert -optimum.fun >= max(low_ceiling, high_ceiling)
        ideal_strength, ideal_score = ideal_field_optimum(efficiency, phase, qubit_contrast)
        print(f"{line:14.2f}  {efficiency:16.6f}   {optimum.x:.5f},{-optimum.fun:.6f}"
              f"   {ideal_strength:.5f},{ideal_score:.6f}")


if __name__ == "__main__":
    main()
