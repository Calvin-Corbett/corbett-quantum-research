"""Check the vacuum disturbance witness and the squeezed-vacuum heat optimum."""

import numpy as np
from scipy.optimize import brentq, minimize
from scipy.special import rel_entr


def binary_divergence(x, y):
    return rel_entr(x, y) + rel_entr(1-x, 1-y)


def local_state(vector, dimension):
    bipartite = vector.reshape(dimension, -1)
    return bipartite @ bipartite.conj().T


def random_kraus(rng, dimension, strength):
    raw = rng.normal(size=(3*dimension, dimension)) + 1j*rng.normal(
        size=(3*dimension, dimension))
    isometry, _ = np.linalg.qr(raw)
    return [np.sqrt(1-strength)*np.eye(dimension),
            *[np.sqrt(strength)*block for block in np.split(isometry, 3)]]


def channel_checks(rng):
    dimension = 3
    for _ in range(160):
        weights = rng.uniform(.3, 1, dimension)
        probabilities = weights/weights.sum()
        vacuum = np.diag(np.sqrt(probabilities)).ravel()
        probe = rng.normal(size=dimension**2) + 1j*rng.normal(size=dimension**2)
        probe /= np.linalg.norm(probe)
        kraus = random_kraus(rng, dimension, np.exp(rng.uniform(-12, -.1)))
        vacuum_overlap = np.array([np.vdot(vacuum, np.kron(k, np.eye(dimension)) @ vacuum)
                                   for k in kraus])
        survival = np.linalg.norm(vacuum_overlap)**2
        q = 1-survival
        chi = vacuum_overlap/np.sqrt(survival)
        a = sum(c.conj()*k for c, k in zip(chi, kraus))
        normalized_effect = (np.eye(dimension)-(a+a.conj().T)/2)/2
        assert np.all(np.linalg.eigvalsh(normalized_effect) >= -1e-14)
        assert np.all(np.linalg.eigvalsh(normalized_effect) <= 1+1e-14)
        rho = local_state(probe, dimension)
        x = np.trace(normalized_effect @ rho).real
        y = (1-np.sqrt(survival))/2
        assert np.isclose(y, np.dot(normalized_effect.diagonal().real, probabilities),
                          atol=2e-15, rtol=0)
        fidelity = sum(abs(np.vdot(probe, np.kron(k, np.eye(dimension)) @ probe))**2
                       for k in kraus)
        assert x >= (1-np.sqrt(fidelity))/2 - 1e-14
        relative_entropy = np.sum(rel_entr(np.linalg.eigvalsh(rho), 1))
        relative_entropy -= np.dot(rho.diagonal().real, np.log(probabilities))
        assert binary_divergence(x, y) <= relative_entropy + 1e-13
        assert q >= 1-(np.sqrt(fidelity)+np.sqrt(2*relative_entropy))**2 - 1e-13
    print("160 reference-protected channel and relative-entropy controls passed")


def optimal_angles(weights, target=np.pi/2):
    if len(weights) == 1:
        return np.array([target])
    ratios = weights.min()/weights
    common = brentq(lambda value: np.arcsin(value*ratios).sum()-target, 0, 1)
    return np.arcsin(common*ratios)


def two_mode_checks(rng):
    largest_difference = 0
    occupations = np.arange(768)
    for _ in range(100):
        z = rng.uniform(.35, .93)
        m = int(rng.integers(0, 8))
        n = m+int(rng.integers(1, 8))
        needed = rng.uniform(.15, np.pi/2)
        edges = np.arange(m+1, n+1)
        weights = edges*z**edges
        angles = optimal_angles(weights, needed)
        assert np.isclose(angles.sum(), needed, atol=1e-11)
        if len(weights) > 1:
            relative_weights = weights/weights.max()
            fitted = minimize(
                lambda x: np.dot(relative_weights, 1-np.cos(x)),
                np.full(len(weights), needed/len(weights)),
                jac=lambda x: relative_weights*np.sin(x),
                bounds=[(0, np.pi/2)]*len(weights),
                constraints={"type": "eq", "fun": lambda x: x.sum()-needed,
                             "jac": lambda x: np.ones(len(x))},
                method="SLSQP", options={"ftol": 2e-14})
            assert fitted.success
            assert np.isclose(fitted.fun, np.dot(relative_weights, 1-np.cos(angles)),
                              atol=1e-12)
        phase = np.zeros(len(occupations))
        phase[edges] = np.cumsum(angles)
        phase[n+1:] = needed
        p = (1-z)*z**occupations
        diag_energy = np.dot(p, (2*(1+z)*occupations+2*z)/(1-z))
        coherence = (occupations[1:]*np.sqrt(p[1:]*p[:-1])
                     * np.cos(np.diff(phase))).sum()
        direct_energy = diag_energy-4*np.sqrt(z)*coherence/(1-z)
        optimum = 4*np.dot(weights, 1-np.cos(angles))
        largest_difference = max(largest_difference, abs(optimum-direct_energy))
        assert np.isclose(optimum, direct_energy, atol=5e-13, rtol=0)
        assert np.isclose(np.cos(phase[n]-phase[m]), np.cos(needed))
        vacuum_fidelity = abs(np.dot(p, np.exp(2j*phase)))**2
        q = (1-vacuum_fidelity)/2
        assert optimum >= q-1e-13  # The positive reference Hamiltonian has a unit gap.
    print("100 two-mode heat and independent optimization controls passed "
          f"(largest energy difference {largest_difference:.3g})")


def example():
    z, m, n = 0.5, 2, 6
    edges = np.arange(m+1, n+1)
    weights = edges*z**edges
    angles = optimal_angles(weights)
    print("Adjacent occupations 2 and 3, minimum heat in hbar omega:", 4*3*z**3)
    print("Occupations 2 and 6, minimum heat in hbar omega:",
          4*np.dot(weights, 1-np.cos(angles)))
    fidelity = 0.5
    x = (1-np.sqrt(fidelity))/2
    for entropy_budget in (0.001, 0.1, 1):
        y = brentq(lambda y: binary_divergence(x, y)-entropy_budget, 1e-20, x)
        print(f"50% echo fidelity and D <= {entropy_budget:g} nat imply q >= {4*y*(1-y):.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    channel_checks(rng)
    two_mode_checks(rng)
    example()
