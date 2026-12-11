"""Check the mass-history readout example using NumPy and SciPy."""
import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh_tridiagonal


def double_well(points):
    """Compute the lowest two eigenstates of an even double well."""
    position = np.linspace(-5.0, 5.0, points + 2)[1:-1]
    step = position[1] - position[0]
    potential = 0.5 * (position**2 - 4.0)**2
    energies, modes = eigh_tridiagonal(
        potential + 1.0 / step**2,
        np.full(points - 1, -0.5 / step**2),
        select="i",
        select_range=(0, 1),
    )
    even, odd = modes.T
    assert np.max(np.abs(even - even[::-1])) < 1e-8
    assert np.max(np.abs(odd + odd[::-1])) < 1e-8
    left = slice(0, points // 2)
    if np.dot(even[left], odd[left]) < 0:
        odd = -odd
    localized_left = (even + odd) / math.sqrt(2.0)
    leakage = np.dot(localized_left[points // 2:], localized_left[points // 2:])
    transfer = 1.0 - 2.0 * leakage
    reference_density = (even**2 + odd**2) / 2.0
    thresholds = []
    for phase in np.linspace(0.0, math.pi, 41):
        state_a = (even + np.exp(-1j * phase) * odd) / math.sqrt(2.0)
        state_b = (even - np.exp(-1j * phase) * odd) / math.sqrt(2.0)
        density = (abs(state_a)**2 + abs(state_b)**2) / 2.0
        assert np.max(np.abs(reference_density - density)) < 1e-12
        thresholds.append(np.sum(abs(state_a[left])**2))
    assert np.all(np.diff(thresholds) < 0.0)
    uniform_quantiles = (np.arange(100_000) + 0.5) / 100_000
    flips = (uniform_quantiles < thresholds[0]) != (
        uniform_quantiles < thresholds[-1]
    )
    assert abs(np.mean(flips) - transfer) < 2e-5
    return energies[1] - energies[0], transfer


def meter_checks():
    """Integrate the actual jump currents and check the two observed marginals."""
    rng = np.random.default_rng(20261210)
    phases = np.linspace(0.0, math.pi, 2001)
    co = np.cos(phases / 2.0)[:, None]
    si = np.sin(phases / 2.0)[:, None]
    for _ in range(120):
        probabilities = rng.dirichlet(np.ones(4), size=2)
        a, b = np.sqrt(probabilities) / 2.0
        distinguishability = np.abs(probabilities[0] - probabilities[1]).sum() / 2.0
        readouts = []
        flip_weights = []
        for superposed in (False, True):
            joint = np.zeros((len(phases), 2, len(a)))
            flips = 0.0
            for label in (0, 1):
                if superposed:
                    start_0, start_1 = a, (-1)**label * b
                elif label == 0:
                    start_0, start_1 = math.sqrt(2.0) * a, np.zeros_like(b)
                else:
                    start_0, start_1 = np.zeros_like(a), math.sqrt(2.0) * b
                evolved_0 = co * start_0 - 1j * si * start_1
                evolved_1 = co * start_1 - 1j * si * start_0
                joint += np.stack((abs(evolved_0)**2, abs(evolved_1)**2), axis=1)
                currents = (evolved_0 * np.conj(evolved_1)).imag
                # Every fixed-label, fixed-meter current has one sign.
                assert np.all(currents.max(axis=0) * currents.min(axis=0) >= -1e-14)
                flips += np.trapezoid(np.abs(currents).sum(axis=1), phases)
            readouts.append(joint)
            flip_weights.append(flips)
        assert np.max(np.abs(readouts[0] - readouts[1])) < 1e-14
        assert abs(flip_weights[0] - 1.0) < 3e-7
        assert abs(flip_weights[1] - distinguishability) < 3e-7


def echo_checks():
    """Check opposite kicks using phase matrices at independent probe positions."""
    rng = np.random.default_rng(40217)
    swap = np.array([[0.0, 1.0], [1.0, 0.0]])

    def pulse(strength, position):
        phase = strength * position
        return np.diag([np.exp(1j * phase), np.exp(-1j * phase)])

    for first, second, position in rng.normal(size=(72, 3)):
        actual = pulse(second, position) @ swap @ pulse(first, position)
        expected = pulse(second - first, position) @ swap
        assert np.max(np.abs(actual - expected)) < 3e-15

    for position in rng.normal(size=24):
        equal_echo = pulse(0.4, position) @ swap @ pulse(0.4, position)
        assert np.max(np.abs(equal_echo - swap)) < 3e-15


def main():
    gap, transfer = double_well(8192)
    coarse_gap, coarse_transfer = double_well(4096)
    assert abs(coarse_gap - gap) < 2e-6
    assert abs(coarse_transfer - transfer) < 2e-6
    print(f"Double-well gap: {gap:.8f}")
    print(f"Double-well transfer: {transfer:.8f}")
    print(f"Continuum wrong-side preparation probability: {(1-transfer)/2:.8f}")

    mass = quad(lambda p: 0.25 * math.pi * math.cos(math.pi * p / 2), -1, 1)[0]
    second_moment = quad(
        lambda p: p*p * 0.25 * math.pi * math.cos(math.pi * p / 2), -1, 1,
    )[0]
    assert abs(mass - 1.0) < 1e-14
    assert abs(second_moment - (1.0 - 8.0 / math.pi**2)) < 1e-14
    print(f"Normalized switched impulse variance: {second_moment:.8f}")
    meter_checks()
    echo_checks()
    print("Both continuum grids, 120 meter calibrations and 96 pulse checks passed.")


if __name__ == "__main__":
    main()
