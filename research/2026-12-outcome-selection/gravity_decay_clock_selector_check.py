"""Check rates, label probabilities, and reversal for the decay-clock model."""

from math import e, exp, log, log1p, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad, quad_vec


def verify_time_record(delta, exposure):
    rates = np.array([1 + delta / 2, 1 - delta / 2])
    fast, slow = rates
    crossing = log(fast / slow) / delta
    stop = min(crossing, exposure)
    silence = np.exp(-exposure * rates)
    distance = exp(-slow * stop) - exp(-fast * stop)

    def probability_at(time, power):
        # Distinct release schedules with the same integrated exposure.
        accumulated = exposure * time**power
        derivative = exposure * power * time**(power - 1)
        return derivative * rates * np.exp(-accumulated * rates)

    for power in (1, 2, 4):
        split = (stop / exposure)**(1 / power)
        observed_distance = quad(
            lambda time: abs(np.diff(probability_at(time, power))[0]), 0, 1, points=[split],
        )[0] / 2 + abs(silence[0] - silence[1]) / 2
        assert_allclose(observed_distance, distance, atol=1e-13)
        accepted_weights = quad_vec(lambda time: probability_at(time, power), 0, 1)[0]
        assert_allclose(accepted_weights + silence, 1, atol=1e-13)
    return distance


def check_reversal(delta, exposure):
    rates = np.array([1 + delta / 2, 1 - delta / 2])
    distance = verify_time_record(delta, exposure)
    silence = np.exp(-exposure * rates)
    target = np.ones(2) / sqrt(2)

    def output_for(probs, time):
        # The two coordinates represent |00>, |11> of source and reference.
        phases = np.array([time / 3, -time**2])
        amplitude = np.sqrt(probs) * np.exp(1j * phases)
        phase_return = np.diag(np.exp(-1j * phases))
        ket = phase_return @ np.diag(amplitude) @ target
        exact_return = np.diag(np.sqrt(min(probs) / probs)) @ ket
        assert_allclose(exact_return, np.sqrt(min(probs)) * target, atol=1e-13)
        joint_state = np.outer(ket, ket.conj())
        return joint_state, np.vdot(exact_return, exact_return).real

    def continuous_output(time):
        state, success = output_for(rates * np.exp(-rates * time), time)
        return np.append(state.ravel(), success)

    cross = log(rates[0] / rates[1]) / delta
    integrated = quad_vec(continuous_output, 0, exposure, points=[min(cross, exposure)])[0]
    click_state = integrated[:4].reshape((2, 2))
    blank_state, blank_success = output_for(silence, exposure)
    ordinary = blank_state + click_state
    projected = blank_state + np.diag(np.diag(click_state))
    expected = (1 + exp(-exposure) + sqrt(np.prod(rates)) * (1 - exp(-exposure))) / 2
    fidelity = np.vdot(target, ordinary @ target).real
    chosen = np.vdot(target, projected @ target).real
    assert_allclose(fidelity, expected, atol=1e-13)
    assert_allclose(chosen, (1 + exp(-exposure)) / 2, atol=1e-13)
    assert_allclose(integrated[4].real + blank_success, 1 - distance, atol=1e-13)
    assert_allclose(blank_success, exp(-rates[0] * exposure), atol=1e-13)
    return 0.5 + distance / 2, fidelity, chosen, 1 - distance, blank_success


def verify_branch_label_weights(delta, exposure):
    rates = np.array([1 + delta / 2, 1 - delta / 2])
    initial = np.array([0.5, 0.5])
    true_click_masses = quad_vec(lambda time: initial * rates * np.exp(-rates * time), 0, exposure)[0]
    assert_allclose(true_click_masses, initial * (1 - np.exp(-rates * exposure)), atol=1e-13)
    completed_click_masses = quad_vec(lambda time: initial * rates * np.exp(-rates * time), 0, np.inf)[0]
    assert_allclose(completed_click_masses, initial, atol=1e-13)
    fixed_hazards = initial * rates
    assert np.sum(initial * np.exp(-rates * exposure)) > exp(-exposure * fixed_hazards.sum())
    print(f"fast label among completed decays: {completed_click_masses[0]:.9f}")
    print(f"fast label in finite emission window: {true_click_masses[0] / true_click_masses.sum():.9f}")
    print(f"fast label in the fixed-weight race: {fixed_hazards[0] / fixed_hazards.sum():.9f}")


def report_weak_field():
    gravitational_constant = 6.67430e-11
    speed_of_light = 299792458
    delta = gravitational_constant * 90e-6 * (1 / 0.002 - 1 / 0.004) / speed_of_light**2
    # Use stable small-shift forms when subtracting from one rounds to zero.
    required = log(0.19) / log1p(-(delta / 2)**2)
    print(f"direct proper-time fractional difference: {delta:.9g}")
    print(f"direct clock-only advantage over a guess: {delta / (2 * e):.9g}")
    print(f"necessary number of complete decays for 95% guessing: {required:.9g}")


if __name__ == "__main__":
    for delta, exposure in ((0.4, 0.2), (0.15, 5), (1.0, 0.8)):
        check_reversal(delta, exposure)
    values = check_reversal(0.4, 3)
    for label, value in zip(
        ("clock-only guessing", "ordinary Bell fidelity", "projected Bell fidelity",
         "ordinary exact return", "projected exact return ceiling"), values, strict=True,
    ):
        print(f"{label}: {value:.9f}")
    verify_branch_label_weights(0.4, 3)
    report_weak_field()
    print("All gravity decay-clock selector checks passed.")
