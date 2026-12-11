"""Verify a noise-spectrum-independent bound for forced harmonic receivers."""

import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, linprog
from scipy.special import eval_laguerre


def two_phonon_floor(vacuum_survival):
    log_survival = np.log(vacuum_survival)
    return vacuum_survival * (1 + 2 * log_survival + log_survival**2 / 2)


def check_general_bound():
    rng = np.random.default_rng(5201)
    scales = np.geomspace(1e-7, 35, 500)
    weights = rng.uniform(size=scales.size)
    x, y = scales * weights, scales * (1 - weights)
    decay = np.exp(-scales)
    for number in (1, 2, 3, 8, 24, 67):
        transfer = decay * eval_laguerre(number, x) * eval_laguerre(number, y)
        missing = -np.expm1(-scales)
        assert np.all(1 - transfer <= (number + 1) * missing + 3e-14)
        assert abs((1-transfer[0]) / missing[0] - (number + 1)) < 3e-4
    print("Spectrum-independent slope and its small-displacement limit checked")


def check_two_phonon_envelope():
    total = np.linspace(0, 24, 2401)
    products = total[:, None]**2 * np.linspace(0, 1 / 4, 101)
    candidates = 1 - 2 * total[:, None] + total[:, None]**2 / 2
    candidates = candidates + (3 - total[:, None]) * products + products**2 / 4
    minima = np.where(total <= 3, 1 - 2 * total + total**2/2, -(total - 4)**2 / 2)
    assert np.all(candidates >= minima[:, None] - 2e-13)

    for survival in (0.5, 0.62, 0.8, 0.95, 0.99):
        augmented = np.concatenate((total, [-np.log(survival)]))
        generating = np.exp(-augmented)
        split_minima = np.where(augmented <= 3, 1 - 2*augmented + augmented**2/2,
                                -(augmented - 4)**2/2)
        result = linprog(generating * split_minima,
                         A_eq=np.stack([np.ones(len(augmented)), generating]),
                         b_eq=[1, survival], bounds=(0, None), method="highs")
        assert result.success and abs(result.fun - two_phonon_floor(survival)) < 1e-9
    minimum_dark = 1 - brentq(lambda survival: two_phonon_floor(survival) - 0.1, 0.5, 1)
    print(f"Sharp two-phonon bound: 90% phase loss requires at least {minimum_dark:.8f} vacuum exits")
    print(f"At a 1% vacuum-exit rate, maximum phase loss {1-two_phonon_floor(0.99):.8f}")


def check_phase_cycle():
    maximum_number = 12
    lowering = np.diag(np.sqrt(np.arange(1, maximum_number)), k=1)
    state_left = np.zeros(maximum_number**2)
    state_right = state_left.copy()
    index_left, index_right = 2 * maximum_number, 2
    state_left[index_left] = 1
    state_right[index_right] = 1

    # Correlate both mode displacements and allow anisotropic, non-Gaussian outcomes.
    trajectories = [(0.1+0.13j, 0.22j, 0.3), (0.27-0.09j, -0.05+0.14j, 0.2),
                    (-0.12-0.03j, 0.07-0.17j, 0.5)]
    phases = np.arange(4) * np.pi / 2
    outcomes = np.zeros(len(phases), dtype=complex)
    vacuum_survival, phase_transfer = 0.0, 0.0
    for alpha_left, alpha_right, weight in trajectories:
        left_pulse = expm(alpha_left*lowering.T - alpha_left.conjugate()*lowering)
        right_pulse = expm(alpha_right*lowering.T - alpha_right.conjugate()*lowering)
        propagator = np.kron(left_pulse, right_pulse)
        for i, phase in enumerate(phases):
            state = (state_left + np.exp(1j * phase)*state_right) / np.sqrt(2)
            evolved = propagator @ state
            outcomes[i] += weight * evolved[index_left] * evolved[index_right].conjugate()
        x, y = abs(alpha_left)**2, abs(alpha_right)**2
        vacuum = np.exp(-x-y)
        vacuum_survival += weight * abs(propagator[0, 0])**2
        phase_transfer += weight * vacuum * eval_laguerre(2, x) * eval_laguerre(2, y)
    extracted = 2 * np.mean(np.exp(1j*phases) * outcomes)
    assert abs(extracted - phase_transfer) < 1e-13
    assert abs(2*outcomes[0] - extracted) > 1e-5
    assert extracted.real >= two_phonon_floor(vacuum_survival)
    print(f"Phase cycling extracts {extracted.real:.8f} at vacuum survival {vacuum_survival:.8f}")


def check_joint_force_and_detuning():
    rng = np.random.default_rng(9105)
    # The largest kicks and largest detunings can occur on the very same trials.
    x, y = rng.lognormal(size=(2, 2000)) / 20
    angle = 4 * (x-y)
    vacuum = np.exp(-x-y)
    missing = np.mean(1 - vacuum)
    first = np.mean(vacuum * (1-x) * (1-y) * np.exp(-1j*angle))
    for number in (2, 3, 7):
        transfer = np.mean(vacuum * eval_laguerre(number, x) * eval_laguerre(number, y) * np.exp(-1j*number*angle))
        allowance = (number + 1 + 2*number**2)*missing + number**2*(1-first.real)
        assert 1 - transfer.real <= allowance


if __name__ == "__main__":
    check_general_bound()
    check_two_phonon_envelope()
    check_phase_cycle()
    check_joint_force_and_detuning()
