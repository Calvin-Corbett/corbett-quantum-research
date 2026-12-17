"""Deterministic checks of the recovered tidal-exchange detector model."""

from math import exp, factorial, log, pi, sin, cos

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
READY = (I + X) / 2

# Each motional basis state (vacuum, a, b) has two internal memory states.
vac, mode_a, mode_b = np.eye(3)
w = np.column_stack((
    np.kron((mode_a + mode_b) / np.sqrt(2), I[:, 0]),
    np.kron((mode_a - mode_b) / np.sqrt(2), I[:, 1]),
))
v = np.kron(vac[:, None], I)
a = np.kron(np.outer(vac, mode_a), I)
b = np.kron(np.outer(vac, mode_b), I)
exchange = a.T @ b + b.T @ a


def flatten(matrix):
    return matrix.reshape(-1, order="F")


def liouvillian(hamiltonian, loss_operators):
    identity = np.eye(hamiltonian.shape[0])
    generator = -1j * (np.kron(identity, hamiltonian)
                       - np.kron(hamiltonian.T, identity))
    for loss in loss_operators:
        occupation = loss.conj().T @ loss
        generator += np.kron(loss.conj(), loss)
        generator -= (np.kron(identity, occupation)
                      + np.kron(occupation.T, identity)) / 2
    return generator


def logical_branches(interval, sign, bright_rate, dark_rate):
    """Unnormalized maps for zero or one vacuum syndrome in one cycle."""
    loss_operators = [np.sqrt(bright_rate) * a, np.sqrt(dark_rate) * b]
    propagation = expm(interval * liouvillian(sign * exchange, loss_operators))
    code = np.empty((4, 4), dtype=complex)
    vacuum = np.empty((4, 4), dtype=complex)
    for index, entry in enumerate(np.eye(4)):
        encoded = w @ entry.reshape((2, 2), order="F") @ w.T
        evolved = (propagation @ flatten(encoded)).reshape((6, 6), order="F")
        # The orthogonal one-excitation subspace is flagged as leakage.
        code[:, index] = flatten(w.T @ evolved @ w)
        vacuum[:, index] = flatten(v.T @ evolved @ v)
    return code, vacuum


def check_finite_cadence():
    hold = pi / 4  # Time in units 1/|J|.
    bright_rate = 4.0
    for sign, dark_rate in ((1, 0.0), (-1, 0.02), (1, 0.8)):
        want = (I + sign * exp(-dark_rate * hold) * Y) / 2
        p_zero = exp(-(bright_rate + dark_rate) * hold / 2)
        want_zero = p_zero * (I + sign * Y) / 2
        errors = []
        for cycles in (128, 512, 2048):
            code, vacuum = logical_branches(hold / cycles, sign, bright_rate, dark_rate)
            full = np.linalg.matrix_power(code + vacuum, cycles) @ flatten(READY)
            no_vacuum = np.linalg.matrix_power(code, cycles) @ flatten(READY)
            errors.append(max(np.linalg.norm(full - flatten(want)),
                              np.linalg.norm(no_vacuum - flatten(want_zero))))
        assert errors[1] < errors[0] / 3.8
        assert errors[2] < errors[1] / 3.8
        assert errors[-1] < 0.001
        print(f"finite cadence s={sign:+d}, dark={dark_rate:g}, errors: "
              + ", ".join(f"{value:.8g}" for value in errors))


def check_counted_readout():
    hold = pi / 4
    bright_rate, dark_rate = 4.0, 0.02
    mean = (bright_rate + dark_rate) * hold / 2
    hidden_flip = dark_rate / (bright_rate + dark_rate)
    outputs = {1: np.zeros((2, 2), dtype=complex),
               -1: np.zeros((2, 2), dtype=complex)}
    total = 0.0
    for count in range(24):
        weight = exp(-mean) * mean**count / factorial(count)
        total += weight
        factor = (1 - 2 * hidden_flip)**count
        for sign in outputs:
            conditional = (I + sign * factor * Y) / 2
            spectrum = np.linalg.eigvalsh(conditional)
            if count:
                assert spectrum[0] > 0
            else:
                assert_allclose(spectrum, [0, 1], atol=1e-14)
                assert_allclose(conditional @ (I - sign * Y), 0, atol=1e-14)
            outputs[sign] += weight * conditional
    assert_allclose(total, 1, atol=1e-14)
    for sign, output in outputs.items():
        assert_allclose(output, (I + sign * exp(-dark_rate * hold) * Y) / 2)
    error = (1 - np.abs(np.linalg.eigvalsh(outputs[1] - outputs[-1])).sum() / 2) / 2
    assert_allclose(error, (1 - exp(-dark_rate * hold)) / 2)
    j_tabletop = 2.54684719672595e-14
    seconds_per_year = 365.25 * 24 * 3600
    lifetime = hold / (-log(0.98) * j_tabletop)
    print(f"exact fraction at T*: {exp(-mean):.9f}")
    print(f"guessing error at T*: {error:.9f}")
    print(f"tabletop hold (years): {hold / j_tabletop / seconds_per_year:.8g}")
    print(f"minimum dark lifetime for 1% error (years): {lifetime / seconds_per_year:.8g}")
    return exp(-mean)


def check_protected_reference(exact_fraction):
    hold = pi / 4
    generator = np.kron(np.kron(Z, I), Z)  # source, isolated reference, probe
    controlled_exchange = cos(hold) * np.eye(8) - 1j * sin(hold) * generator
    undo = controlled_exchange.conj().T
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    bell_projector = np.outer(bell, bell)
    emitted_phase = np.kron(np.eye(4), Z)
    initial = np.kron(bell_projector, READY)
    written = controlled_exchange @ initial @ undo
    for parity_average in (1.0, 0.4, 0.0, -0.17):
        odd = (1 - parity_average) / 2
        degraded = (1 - odd) * written + odd * emitted_phase @ written @ emitted_phase
        recovered = undo @ degraded @ controlled_exchange
        source_reference = np.trace(recovered.reshape((4, 2, 4, 2)), axis1=1, axis2=3)
        assert_allclose(source_reference, bell_projector, atol=1e-14)

    selected = np.zeros((8, 8), dtype=complex)
    for sign in (1, -1):
        path_projector = np.kron((I + sign * Z) / 2, np.eye(4))
        selected += path_projector @ written @ path_projector
    for actual_fraction in (0.0, exact_fraction, 1.0):
        recovered = undo @ ((1 - actual_fraction) * written
                            + actual_fraction * selected) @ controlled_exchange
        fidelity = np.trace(np.kron(bell_projector, I) @ recovered).real
        assert_allclose(fidelity, 1 - actual_fraction / 2)
        print(f"reference fidelity at projected fraction {actual_fraction:.9f}: {fidelity:.9f}")


if __name__ == "__main__":
    assert_allclose(w.T @ w, I)
    assert_allclose(v.T @ w, 0)
    assert_allclose(exchange @ w, w @ Z)
    assert_allclose(a @ w, v / np.sqrt(2))
    assert_allclose(b @ w, v @ Z / np.sqrt(2))
    assert_allclose(w.T @ a.T @ a @ w, I / 2)
    assert_allclose(w.T @ b.T @ b @ w, I / 2)
    check_finite_cadence()
    exact_fraction = check_counted_readout()
    check_protected_reference(exact_fraction)
    print("All bright-loss detector checks passed.")
