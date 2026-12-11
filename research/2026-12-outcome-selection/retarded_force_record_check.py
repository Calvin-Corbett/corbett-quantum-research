"""Check the full influence of finite-delay reciprocal measurement feedback."""

from itertools import product

import numpy as np
from scipy.integrate import quad


RNG = np.random.default_rng(89)
SIGNS = np.array(list(product((1, -1), repeat=2)), dtype=float)


def weights(h, d, g):
    root = np.sqrt(h*h - d*d - g*g)
    return (h + np.array([root, -root])) / (2 * (1 + (d/g)**2))


def influence(paths, m, d, g, dt, delay, prehistory, coefficients=(1.0,)):
    # All configurations are the histories of the two scaled binary sites.
    n = paths.shape[1]
    grid = np.arange(-prehistory, n)
    padded = np.zeros((len(paths), len(grid), 2))
    padded[:, prehistory:] = paths
    delayed = np.zeros_like(padded)
    for i, value in enumerate(coefficients):
        targets = grid + delay + i
        inside = (0 <= targets) & (targets < n)
        delayed[:, inside] += value * paths[:, targets[inside], ::-1]

    raw_measurement = np.sqrt(m) * padded
    accumulated_feedback = np.sqrt(m) * (d/g) * padded + g * delayed / (2*np.sqrt(m))
    delta_m = raw_measurement[:, None] - raw_measurement[None, :]
    sum_m = raw_measurement[:, None] + raw_measurement[None, :]
    delta_f = accumulated_feedback[:, None] - accumulated_feedback[None, :]
    decay = np.sum(delta_m**2 + delta_f**2, axis=(2, 3))/2
    phase = np.sum(delta_f * sum_m, axis=(2, 3))
    return np.exp(-dt * (decay + 1j*phase))


def state_after_histories(m, d, g, dt, delay, prehistory, interventions, psi):
    n = len(interventions) + 1
    paths = np.array(list(product(range(4), repeat=n)))
    amplitudes = psi[paths[:, 0]].copy()
    for k, gate in enumerate(interventions):
        amplitudes *= gate[paths[:, k+1], paths[:, k]]
    final = np.eye(4)[paths[:, -1]]
    weighted = amplitudes[:, None] * amplitudes[None, :].conj()
    return final.T @ (weighted * influence(SIGNS[paths], m, d, g, dt, delay, prehistory)) @ final


def unitary(dim):
    arr = RNG.normal(size=(dim, dim)) + 1j * RNG.normal(size=(dim, dim))
    return np.linalg.qr(arr)[0]


def check():
    checks = 0
    for _ in range(12):
        d, g = RNG.uniform(-0.8, 0.8), RNG.uniform(0.2, 1.3)
        h = np.sqrt(d*d + g*g) + RNG.uniform(0.1, 2)
        m1, m2 = weights(h, d, g)
        for delay in (0, 1, 2, 5):
            paths = SIGNS[RNG.integers(0, 4, size=(22, 5))]
            first = influence(paths, m1, d, g, 0.17, delay, delay)
            second = influence(paths, m2, d, g, 0.17, delay, delay)
            assert np.allclose(first, second, atol=2e-12)
            checks += 1
        psi = unitary(4)[:, 0]
        gates = [np.kron(unitary(2), unitary(2)) for _ in range(2)]
        for delay in (1, 2):
            rho1 = state_after_histories(m1, d, g, 0.2, delay, delay, gates, psi)
            rho2 = state_after_histories(m2, d, g, 0.2, delay, delay, gates, psi)
            assert np.allclose(rho1, rho2, atol=2e-12)
            assert np.isclose(np.trace(rho1), 1)
            checks += 2

        pair = np.array([[[1, 1]]*5, [[-1, 1]]*5])
        empty1 = abs(influence(pair, m1, d, g, 0.2, 8, 0)[0, 1])
        empty2 = abs(influence(pair, m2, d, g, 0.2, 8, 0)[0, 1])
        assert np.isclose(empty1, np.exp(-2*m1*(1+(d/g)**2)))
        assert np.isclose(empty2, np.exp(-2*m2*(1+(d/g)**2)))
        checks += 2
        filtering1 = influence(pair, m1, d, g, 0.2, 1, 2, (0.5, 0.5))
        filtering2 = influence(pair, m2, d, g, 0.2, 1, 2, (0.5, 0.5))
        assert not np.allclose(filtering1, filtering2)
        checks += 1

    for duration in (0.03, 0.18, 1.0, 8):
        for response_time in (0.08, 0.8, 3):
            # Double time integral of the causal one-pole filter's
            # autocorrelation against a unit Ramsey window.
            numerical = quad(lambda v: (duration-v)*np.exp(-v/response_time)
                             / response_time, 0, duration)[0]
            formula = duration + response_time*np.expm1(-duration/response_time)
            assert np.isclose(formula, numerical)
            checks += 1

    h, d, g = 1.0, 0.4, 0.3
    roots = weights(h, d, g)
    log_odds_threshold = np.log(99.0)
    mean_decision_time = log_odds_threshold * np.tanh(log_odds_threshold/2) / (8*roots)
    assert np.isclose(mean_decision_time[1]/mean_decision_time[0], roots[0]/roots[1])
    checks += 1
    print(f"Mean hidden-record decision times at 99% confidence: {mean_decision_time}.")
    idle_visibility = np.exp(-roots * (1 + (d/g)**2))
    one_pole_visibility = np.exp(-2 * (h - g*g/(4*roots) * (-np.expm1(-1))))
    print(f"Empty line Ramsey visibilities at half a time unit: {idle_visibility}.")
    print(f"Steady one-pole visibilities at one time unit: {one_pole_visibility}.")
    print(f"{checks} cases passed (delayed histories, interventions, and finite bandwidth).")


if __name__ == "__main__":
    check()
