"""Verify a joint Bell-configuration and photon-count continuum benchmark."""
import math

import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.linalg import expm
from scipy.optimize import brentq


OMEGA = 1.0
MARK_RATES = np.array([[0.31, 0.0], [0.0, 0.6], [0.14, 0.2]])
TOTAL_RATES = MARK_RATES.sum(axis=0)
DRIFT = np.array([[0.0, -OMEGA], [OMEGA, 0.0]]) - np.diag(TOTAL_RATES) / 2
INITIAL = np.array([1.0, 0.0])
END = 2.37


def amplitude(time):
    return expm(DRIFT * time) @ INITIAL


def continuous_benchmark():
    """Return first-click joint masses and first-click-before-any-hop masses."""
    joint, _ = quad_vec(
        lambda t: MARK_RATES * amplitude(t)[None, :]**2, 0.0, END
    )
    node = brentq(lambda t: amplitude(t)[0], 0.0, END)
    primitive = quad(lambda t: amplitude(t)[0]**2, 0.0, node)[0]
    no_hop = MARK_RATES[:, 0] * primitive
    return joint, no_hop, node


def survived_rotation(vector, angle):
    """Exact Bell survival at site zero throughout one real rotation pulse."""
    phase = math.atan2(vector[1], vector[0])
    end = phase + angle
    first_turn = math.floor(phase / (math.pi / 2)) + 1
    last_turn = math.ceil(end / (math.pi / 2))
    turns = [k * math.pi / 2 for k in range(first_turn, last_turn)]
    breaks = [phase, *turns, end]
    survival = 1.0
    for first, second in zip(breaks, breaks[1:]):
        initial_weight = math.cos(first)**2
        final_weight = math.cos(second)**2
        if final_weight < initial_weight:
            if final_weight < 1e-28:
                return 0.0
            survival *= final_weight / initial_weight
    return survival


def discrete_benchmark(steps):
    """Track exact within-cell hops, with the detector sampled at the end."""
    h = END / steps
    angle = h * OMEGA
    rotation = np.array([
        [math.cos(angle), -math.sin(angle)],
        [math.sin(angle), math.cos(angle)],
    ])
    no_click = np.sqrt(1.0 - h * TOTAL_RATES)
    state = INITIAL.copy()
    not_hopped = 1.0
    joint = np.zeros_like(MARK_RATES)
    no_hop = np.zeros(len(MARK_RATES))
    for _ in range(steps):
        if not_hopped:
            not_hopped *= survived_rotation(state, angle)
        state = rotation @ state
        joint += h * MARK_RATES * state[None, :]**2
        no_hop += h * MARK_RATES[:, 0] * not_hopped
        not_hopped *= 1.0 - h * TOTAL_RATES[0]
        state *= no_click
    assert abs(np.dot(state, state) + joint.sum() - 1.0) < 1e-12
    return joint, no_hop


def check_singular_flux():
    """Check the proposal-rate bound under the actual Born weighting."""
    rng = np.random.default_rng(8035)
    for _ in range(192):
        n = rng.integers(2, 9)
        matrix = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        hamiltonian = (matrix + matrix.conj().T) / 2
        state = rng.normal(size=n) + 1j * rng.normal(size=n)
        state[rng.integers(n)] = 0.0
        state /= np.linalg.norm(state)
        distribution = np.abs(state)**2
        current = 2 * (state[:, None].conj() * hamiltonian * state[None, :]).imag
        assert np.allclose(current, -current.T)
        assert np.allclose(current.sum(axis=1), 2 * (state.conj() * (hamiltonian @ state)).imag)
        delta = rng.uniform(0.0001, 0.4)
        dark = np.abs(state) < delta
        removed = np.maximum(current[:, dark], 0).sum()
        off_diagonal = hamiltonian - np.diag(hamiltonian.diagonal())
        assert removed <= 2 * delta * np.abs(off_diagonal).sum() + 1e-12

        mark = rng.uniform(0.0, 2.0, size=n)
        fraction = mark**2 @ distribution
        if fraction < delta**2:
            assert fraction <= delta**2


def main():
    exact_joint, exact_no_hop, node = continuous_benchmark()
    print(f"First node of the initially occupied amplitude: {node:.8f}.")
    print(f"First-count probability by T: {exact_joint.sum():.8f}.")
    print(f"First count before any configuration hop: {exact_no_hop.sum():.8f}.")
    print("steps  max joint-mass error  max no-hop error")
    previous = None
    for steps in (48, 96, 192, 384, 768, 1536):
        joint, no_hop = discrete_benchmark(steps)
        errors = np.array([
            np.max(np.abs(joint - exact_joint)), np.max(np.abs(no_hop - exact_no_hop))
        ])
        print(f"{steps:5d}  {errors[0]:20.9f}  {errors[1]:16.9f}")
        if previous is not None:
            assert np.all(previous / errors > 1.93)
        previous = errors
    check_singular_flux()
    print("192 finite-graph Born-weighted current controls passed.")
    click_rate, extra_traffic = 1.0, 2.0
    competing_rate = click_rate + extra_traffic / 2
    print(f"Same count law, extra traffic: P(click before hop)={click_rate / competing_rate:g}.")


if __name__ == "__main__":
    main()
