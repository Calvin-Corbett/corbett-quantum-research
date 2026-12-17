"""Finite-cadence checks for the first-emission path-selection test."""

from cmath import cosh, sinh, sqrt
from math import exp, pi

import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.testing import assert_allclose
from scipy.integrate import quad
from scipy.linalg import expm

from tidal_bright_loss_code_check import I, READY, X, a, b, exchange, flatten, liouvillian, v, w


MODE_REFLECTION = np.kron(np.diag([1, 1, -1]), I)
DETECTOR_SWAP = np.kron(np.diag([1, 1, -1]), X)
LEAK = MODE_REFLECTION @ w


def predicted_port_probability(interval, coupling, bright, dark, port):
    gamma = (bright + dark) / 4
    delta = (bright - dark) / 4
    root = sqrt(delta**2 - coupling**2)
    rate, direction = (bright, -1) if port == "a" else (dark, 1)

    def density(t):
        c = cosh(root * t).real
        b = (sinh(root * t) / root).real if root else t
        return rate * exp(-2 * gamma * t) * ((c + direction * delta * b)**2
                                             + (coupling * b)**2) / 2

    return quad(density, 0, interval, epsabs=1e-13)[0]


def check_coherent_bath(interval, coupling, bright, dark):
    """Store coherent time-mode amplitudes using a converged quadrature."""
    damping = (bright * a.T @ a + dark * b.T @ b) / 2
    points, weights = leggauss(20)
    time_nodes = (points + 1) * interval / 2
    quadrature_weights = weights * interval / 2
    ready = np.ones(2) / np.sqrt(2)
    branches = []
    for sign in (1, -1):
        generator = -1j * sign * coupling * exchange - damping
        no_jump = expm(interval * generator) @ w @ ready
        columns = [w.T @ no_jump, LEAK.T @ no_jump]
        for rate, operator in ((bright, a), (dark, b)):
            for time, weight in zip(time_nodes, quadrature_weights, strict=True):
                evolved = expm(time * generator) @ w @ ready
                columns.append(np.sqrt(rate * weight) * v.T @ operator @ evolved)
        joint = np.column_stack(columns)
        assert_allclose(np.linalg.norm(joint), 1, atol=1e-12)
        branches.append(joint)
    plus, minus = branches
    signs = np.ones(plus.shape[1])
    signs[-len(time_nodes):] = -1
    assert_allclose(minus, (X @ plus) * signs, atol=1e-12)
    if dark == 0:
        assert_allclose(plus.T @ plus.conj(), minus.T @ minus.conj(), atol=1e-12)


def recovered_maps(interval, coupling, bright, dark, right_sign):
    """Propagate a full six-level detector block, then apply the three resets."""
    dim = exchange.shape[0]
    identity = np.eye(dim)
    damp = liouvillian(np.zeros_like(exchange), [np.sqrt(bright) * a, np.sqrt(dark) * b])
    hamiltonian = -1j * coupling * (np.kron(identity, exchange)
                                   - right_sign * np.kron(exchange.T, identity))
    evolve = expm(interval * (hamiltonian + damp))
    no_emission = np.empty((4, 4), dtype=complex)
    any_record = np.empty((4, 4), dtype=complex)
    for index, entry in enumerate(np.eye(4)):
        physical = w @ entry.reshape((2, 2), order="F") @ w.T
        result = (evolve @ flatten(physical)).reshape((dim, dim), order="F")
        retained = w.T @ result @ w + LEAK.T @ result @ LEAK
        no_emission[:, index] = flatten(retained)
        any_record[:, index] = flatten(retained + v.T @ result @ v)
    return any_record, no_emission


def evolved_ready(channel, cycles):
    return (np.linalg.matrix_power(channel, cycles) @ flatten(READY)).reshape((2, 2), order="F")


def check_echo(coupling, bright, dark, hold, cycles):
    interval = hold / cycles
    p_a = predicted_port_probability(interval, coupling, bright, dark, "a")
    p_b = predicted_port_probability(interval, coupling, bright, dark, "b")
    q = 1 - (1 - p_a - p_b)**cycles
    any_record, no_emission = recovered_maps(interval, coupling, bright, dark, right_sign=1)
    assert_allclose(np.trace(evolved_ready(any_record, cycles)), 1, atol=1e-12)
    assert_allclose(np.trace(evolved_ready(no_emission, cycles)), 1 - q, atol=1e-12)

    # On a Bell input, the final source-reference off-diagonal block is half
    # the trace of this logical cross block, after the source-controlled swap.
    any_record, no_emission = recovered_maps(interval, coupling, bright, dark, right_sign=-1)
    overlap = np.trace(evolved_ready(any_record, cycles) @ X)
    fidelity = (1 + overlap) / 2
    assert_allclose(fidelity, (1 + (1 - 2 * p_b)**cycles) / 2, atol=1e-12)
    print(f"cycles={cycles:2d}, J={coupling:+g}, dark={dark:g}: "
          f"count fraction={q:.9f}, ordinary fidelity={fidelity.real:.9f}")
    if dark == 0:
        # An actual path projection on any first emission kills only the
        # off-diagonal block of that sector. Diagonal source weights stay fixed.
        overlap = np.trace(evolved_ready(no_emission, cycles) @ X)
        projected_fidelity = (1 + overlap) / 2
        assert_allclose(projected_fidelity, 1 - q / 2, atol=1e-12)
        print(f"  first-emission projection fidelity={projected_fidelity.real:.9f}")


if __name__ == "__main__":
    assert_allclose(DETECTOR_SWAP @ exchange @ DETECTOR_SWAP, -exchange)
    assert_allclose(DETECTOR_SWAP @ a @ DETECTOR_SWAP, a)
    assert_allclose(DETECTOR_SWAP @ b @ DETECTOR_SWAP, -b)
    for syndrome in (w, v, LEAK):
        assert_allclose(DETECTOR_SWAP @ syndrome, syndrome @ X)
        assert_allclose(syndrome.T @ syndrome, I)
    assert_allclose(w.T @ LEAK, 0, atol=1e-14)
    for bright, dark in ((4.0, 0), (4.0, 0.02), (7.0, 1.0)):
        check_coherent_bath(pi / 4, 1.0, bright, dark)
    print("Coherent bath symmetry and equal one-bath export states verified.")
    for cycles in (1, 4, 16):
        check_echo(1.0, 4.0, 0, pi / 4, cycles)
        check_echo(1.0, 4.0, 0.02, pi / 4, cycles)
    check_echo(-1.0, 7.0, 1.0, pi / 4, 4)
    print("All finite-cadence emission tests passed.")
