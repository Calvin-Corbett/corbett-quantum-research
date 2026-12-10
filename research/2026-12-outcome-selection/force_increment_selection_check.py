"""Check the paired force-kick statistic. Requires NumPy and SciPy."""

from math import exp, expm1, log, pi, sin, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import roots_hermitenorm


def jump_sine_moment(time, width, theta, order):
    if not width:
        return -expm1(-time) * sin(theta)**order
    early = quad(lambda t: exp(-t) * sin(theta * t / width)**order,
                 0, width, epsabs=1e-16)[0]
    gap = exp(-width) * -expm1(width - time) * sin(theta)**order
    late = quad(lambda t: exp(-t) * sin(theta * (time + width - t) / width)**order,
                time, time + width, epsabs=1e-16)[0]
    return early + gap + late


def verify_clock_models():
    nodes, weights = roots_hermitenorm(160)
    weights /= weights.sum()
    times = (0.0001, 0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.2)
    angles = (0.05, pi / 12, pi / 6, pi / 4)
    profiles_checked = 0
    for time in times:
        posterior_log_odds_half = 2 * time + sqrt(2 * time) * nodes
        posterior = np.tanh(posterior_log_odds_half)
        visibility = weights @ (1 / np.cosh(posterior_log_odds_half))
        assert abs(visibility - exp(-time)) < 1e-12
        assert (weights @ posterior**4) <= 12 * time**2
        if time <= 0.0001:
            assert abs((weights @ posterior**4) / time**2 - 12) < 0.05
        for theta in angles:
            diffusion_fourth = weights @ np.sin(theta * posterior)**4
            diffusion_bound = 12 * theta**4 * time**2
            assert diffusion_fourth <= diffusion_bound
            for width_ratio in (0, 0.01, 0.1, 0.5, 1):
                width = time * width_ratio
                for order in (2, 4):
                    moment = jump_sine_moment(time, width, theta, order)
                    lower = exp(-width) * -expm1(width - time) * sin(theta)**order
                    upper = -expm1(-time - width) * sin(theta)**order
                    assert lower - 1e-15 <= moment <= upper + 1e-15
                    if not width:
                        assert abs(moment - lower) < 1e-15
                    profiles_checked += 1
    print(f"{profiles_checked} finite-window and angle cases passed")
    time, width, theta = 0.025, 0.0025, pi / 4
    jump = jump_sine_moment(time, width, theta, 4)
    continuous_bound = 12 * theta**4 * time**2
    assert jump > continuous_bound
    shots = int(8 * log(100) / (jump - continuous_bound)**2) + 1
    print(f"midpoint test sufficient sample count: {shots:,}")
    print(f"example: jump={jump:.10f}, continuous bound={continuous_bound:.10f}, "
          f"gap={jump-continuous_bound:.10f}")


def verify_mark_boundary():
    theta = pi / 4
    for amplitude in (0.1, 0.5, 0.9, 1):
        for rate in (0.01, 0.5, 2):
            for bracket_rate in (0, 0.01, 0.5):
                second = theta**2 * bracket_rate + rate * sin(theta * amplitude)**2
                fourth = rate * sin(theta * amplitude)**4
                gap = sin(theta)**2 * second - fourth
                assert gap >= -1e-15
                assert (abs(gap) < 1e-15) == (amplitude == 1 and bracket_rate == 0)
    print("36 local jump-size and diffusion cases passed")


def verify_quantum_echo():
    rng = np.random.default_rng(20261210)
    dim = 4
    symmetric_bath_generator = rng.normal(size=(dim, dim))
    symmetric_bath_generator += symmetric_bath_generator.T
    bath_unitary = expm(1j * symmetric_bath_generator)
    pointer_z_on_source_and_bath = np.diag(np.repeat([1, -1], dim))
    branch_projectors = [(np.eye(2 * dim) + sign * pointer_z_on_source_and_bath) / 2
                         for sign in (1, -1)]
    middle_unitary = np.block([[bath_unitary, np.zeros_like(bath_unitary)],
                               [np.zeros_like(bath_unitary), bath_unitary.conj().T]])
    kraus_operators = [middle_unitary, *(p @ middle_unitary for p in branch_projectors)]
    probe_z_sum = np.array([4 - 2 * j.bit_count() for j in range(16)])
    probes_plus = np.ones(16) / 4
    state = rng.normal(size=2 * dim) + 1j * rng.normal(size=2 * dim)
    state /= np.linalg.norm(state)
    initial = np.outer(state, probes_plus)
    y = np.array([[0, -1j], [1j, 0]])
    both_probe_observables = (np.kron(np.kron(y, y), np.eye(4)),
                             np.kron(np.kron(y, y), np.kron(y, y)))
    cases = 0
    for theta in (0.05, pi / 12, pi / 6, pi / 4):
        late_kick = np.exp(-0.5j * theta
                           * np.outer(pointer_z_on_source_and_bath.diagonal(), probe_z_sum))
        for operation in kraus_operators:
            final = late_kick * (operation @ (late_kick.conj() * initial))
            expected = np.outer(operation @ state, probes_plus)
            assert np.allclose(final, expected, rtol=0, atol=1e-14)
            cases += 1
        for step in (-1, -0.2, 0.1, 0.8, 1):
            final = np.exp(-0.5j * step * theta * probe_z_sum) * probes_plus
            for order, observable in zip((2, 4), both_probe_observables):
                actual = np.vdot(final, observable @ final).real
                assert abs(actual - sin(theta * step)**order) < 1e-14
                cases += 1
    print(f"{cases} quantum cancellation and Ramsey product cases passed")


def verify_common_phase_control():
    rng = np.random.default_rng(207)
    signal = rng.uniform(-pi / 4, pi / 4, 128)
    weights = rng.random(len(signal))
    weights /= weights.sum()
    cases = 0
    for correlation in (-2, -0.3, 0, 0.4, 2):
        for noise_scale in (0, 0.1, 0.5, 2):
            background = correlation * signal + noise_scale * rng.normal(size=len(signal))
            signal_norm = (weights @ np.sin(signal)**4)**0.25
            noise_norm = (weights @ np.sin(background)**4)**0.25
            measured_norm = (weights @ np.sin(signal + background)**4)**0.25
            assert abs(measured_norm - signal_norm) <= noise_norm + 1e-15
            cases += 1
    print(f"{cases} common-phase controls passed")


if __name__ == "__main__":
    verify_clock_models()
    verify_mark_boundary()
    verify_quantum_echo()
    verify_common_phase_control()
