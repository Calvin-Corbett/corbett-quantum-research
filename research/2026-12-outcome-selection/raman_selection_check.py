"""Verify the Raman absorption witness and competing Markov-rate model."""

import math

import numpy as np
from scipy.integrate import quad, solve_ivp


def raman_pulse(selection_rate, detuning, center, width):
    # Units use the inverse unperturbed population-decay rate as the time unit.
    # The two integrals accumulate herald intensity with and without a selection.
    def evolve(time, state):
        amplitude, selected_population, _, _ = state
        envelope = np.exp(-((time - center) / width) ** 2 / 2)
        unselected_population = abs(amplitude) ** 2
        return [
            envelope - ((1 + selection_rate) / 2 + 1j * detuning) * amplitude,
            selection_rate * unselected_population - selected_population,
            unselected_population,
            unselected_population + selected_population,
        ]

    stop_time = center + 9 * width + 35
    times = [center + width, stop_time]
    solution = solve_ivp(
        evolve, (center - 9 * width, stop_time), np.zeros(4, dtype=complex),
        t_eval=times, rtol=1e-9, atol=1e-11, max_step=0.3,
    )
    assert solution.success
    return solution.y[2:].real


def lorentzian(detuning, selection_rate):
    width = 1 + selection_rate
    return width / ((width / 2) ** 2 + detuning**2)


def verify_rate_model():
    unperturbed_area = quad(lambda detuning: lorentzian(detuning, 0), -np.inf, np.inf)[0]
    for selection_rate in (0, 0.12, 0.8, 2.5):
        expected_visibility = 1 / (1 + selection_rate)
        for detuning, center, width in ((0.0, 0.0, 0.7), (0.9, 3.3, 3.0), (1.4, -2.0, 0.25)):
            unselected, total = raman_pulse(selection_rate, detuning, center, width)
            assert math.isclose(unselected[-1] / total[-1], expected_visibility, rel_tol=1e-8)
            if selection_rate:
                assert unselected[0] / total[0] > expected_visibility

        peak = lorentzian(0, selection_rate)
        assert math.isclose(lorentzian((1 + selection_rate) / 2, selection_rate), peak / 2)
        assert math.isclose(peak / lorentzian(0, 0), expected_visibility)
        area = quad(lambda detuning: lorentzian(detuning, selection_rate), -np.inf, np.inf)[0]
        assert math.isclose(area, unperturbed_area)


def dissipator(operator, state):
    squared = operator.conj().T @ operator
    return operator @ state @ operator.conj().T - (squared @ state + state @ squared) / 2


def verify_noise_equivalence():
    first = np.diag([1, 0, 0, 0])
    second = np.diag([0, 1, 0, 0])
    # Check the entire generator on a basis of matrices, including optical coherences.
    for state in np.eye(16).reshape(16, 4, 4):
        jumping = dissipator(first, state) + dissipator(second, state)
        hamiltonian_noise = (
            dissipator(first + second, state) + dissipator(first - second, state)
        ) / 2
        np.testing.assert_array_equal(jumping, hamiltonian_noise)


def report_published_limits():
    # Arenskötter et al., Table I and Section V. Use raw fidelities.
    for name, fidelity, error in (
        ("first passage", 0.780, 0.009),
        ("first 50 us of first passage", 0.840, 0.020),
        ("second passage", 0.520, 0.010),
    ):
        sharp_ceiling = 2 * (1 - fidelity)
        lower_visibility = 2 * fidelity - 1
        print(
            f"{name}: sharp fraction <= {sharp_ceiling:.3f} "
            f"({sharp_ceiling + 2 * error:.3f} at F minus one reported error); "
            f"ideal full-gate rate ratio lambda/gamma <= {1 / lower_visibility - 1:.3f}"
        )

    # The coincidence rate bounds apply to accepted trials only.
    runs = 511_670_886
    assert math.isclose(89_838 / runs, 1.76e-4, abs_tol=5e-7)
    assert math.isclose(11_322 / runs, 2.21e-5, abs_tol=5e-8)
    first_passage_limit = 1 / (2 * 0.780 - 1) - 1
    for lifetime_ns in (6.639, 6.924):
        print(f"Illustrative rate scale at {lifetime_ns} ns: {first_passage_limit / lifetime_ns:.3f}/ns")


if __name__ == "__main__":
    report_published_limits()
    verify_rate_model()
    verify_noise_equivalence()
    print("Verified finite and complete collection, resonance area, and noise-generator equivalence.")
