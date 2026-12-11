"""Verify success-weighted outcome bounds and a phase-correctable coarse readout."""

from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.special import erfc


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
IDENTITY = np.eye(2)
CARDINALS = [(IDENTITY + sign * op) / 2 for op in (X, Y, Z) for sign in (1, -1)]
LOGICAL_TARGET = np.eye(3, 2, dtype=complex)


def score(operators, inputs):
    passed, correct = 0, 0
    for state in inputs:
        output = sum(k @ state @ k.conj().T for k in operators)
        passed += np.trace(output).real
        target = LOGICAL_TARGET @ state @ LOGICAL_TARGET.conj().T
        correct += np.trace(target @ output).real
    return passed / len(inputs), correct / len(inputs)


def choi_quantities(operators):
    code_operators = [LOGICAL_TARGET.conj().T @ k for k in operators]
    survival = sum(np.trace(k.conj().T @ k).real for k in code_operators) / 2
    correct_bell = sum(abs(np.trace(k))**2 for k in code_operators) / 4
    return survival, correct_bell


def verify_record_witness():
    rng = np.random.default_rng(8372)
    for z_only in (False, True):
        for _ in range(128):
            events = []
            for j in (0, 1):
                left = rng.normal(size=3) + 1j * rng.normal(size=3)
                left /= np.linalg.norm(left)
                right = np.eye(2)[j] if z_only else rng.normal(size=2) + (
                    1j * rng.normal(size=2))
                right = right / np.linalg.norm(right)
                events.append(rng.uniform(0, 0.6) * np.outer(left, right.conj()))
            effect = sum(k.conj().T @ k for k in events)
            eigenvalues, vectors = np.linalg.eigh(IDENTITY - effect)
            survivor = vectors @ np.diag(np.sqrt(eigenvalues)) @ vectors.conj().T
            rotation, _ = np.linalg.qr(rng.normal(size=(3, 2))
                                       + 1j * rng.normal(size=(3, 2)))
            passed_ops = [*events, rng.uniform() * rotation @ survivor]
            passed, correct = score(passed_ops, CARDINALS)
            event_passed, _ = score(events, CARDINALS)
            code_passed, bell_correct = choi_quantities(passed_ops)
            assert np.isclose(correct, (code_passed + 2 * bell_correct) / 3)
            assert event_passed <= 3 * (passed - correct) + 1e-14
            if z_only:
                passed_x, correct_x = score(passed_ops, CARDINALS[:2])
                assert np.isclose(passed_x, passed)
                assert event_passed <= 2 * (passed_x - correct_x) + 1e-14
    print("256 exact trace-decreasing instrument and leakage controls passed")


def verify_equality_cases():
    for accepted in (0.02, 0.32, 0.64, 0.97, 1):
        for q in (0, 0.001, 0.15, 0.5, 1):
            good = sqrt(accepted * (1 - q)) * LOGICAL_TARGET
            selected = [sqrt(accepted * q) * np.outer(np.eye(3)[j], np.eye(2)[j])
                        for j in (0, 1)]
            ops = [good, *selected]
            passed, correct = score(ops, CARDINALS)
            _, correct_x = score(ops, CARDINALS[:2])
            assert np.isclose(3 * (1 - correct/passed), q)
            assert np.isclose(2 * (1 - correct_x/passed), q)
    print("25 saturation controls passed")


def verify_pointer_readout():
    checks = 0
    for amplitude in (0, 0.3, 1.1, 1.5):
        for mismatch in (0, 0.07, 0.35, 1):
            for efficiency in (0.2, 0.6, 0.8, 1):
                A = sqrt(efficiency) * amplitude
                b = sqrt(efficiency) * mismatch
                loss = exp(-2 * (1 - efficiency) * mismatch**2)

                def density(x):
                    return sqrt(2/pi) * exp(-2 * (x - A)**2)

                early = quad(lambda x: density(x) * np.cos(4*b*x), 0, np.inf)[0]
                late = quad(lambda x: density(x) * np.sin(4*b*x), 0, np.inf)[0]
                bright = early + 1j * late
                total = np.exp(-2 * b*b + 4j*b*A)
                explicit_bright = total * erfc(-sqrt(2) * (A + 1j*b)) / 2
                assert np.isclose(bright, explicit_bright, atol=1e-11)
                bit_recovery = loss * (abs(bright) + abs(total - bright))
                assert loss * abs(total) - 1e-13 <= bit_recovery <= loss + 1e-13
                false_flag = quad(density, -np.inf, 0)[0]
                assert np.isclose(false_flag, erfc(sqrt(2)*A)/2)
                checks += 1
    print(f"{checks} pointer, detection and recovery controls passed")


def published_points():
    p1, p2 = 2.8e-4, 2.2e-4
    pauli = (sqrt(1 - p1/4 - p2/2) * LOGICAL_TARGET,
             sqrt(p1/4) * LOGICAL_TARGET @ X,
             sqrt(p1/4) * LOGICAL_TARGET @ Y,
             sqrt((p2 - p1/2)/2) * LOGICAL_TARGET @ Z)
    passed, correct = score(pauli, CARDINALS)
    _, correct_x = score(pauli, CARDINALS[:2])
    _, correct_z = score(pauli, CARDINALS[4:])
    assert np.isclose(3*(1 - correct/passed), p2 + p1/2)
    assert np.isclose(2*(1 - correct_x/passed), p2)
    assert np.isclose(2*(1 - correct_z/passed), p1)
    print(f"Hung et al.: any decisive logical event <= {p2 + p1/2:.6f}; "
          f"input-Z and input-X tags <= {p2:.6f} and {p1:.6f} in the fitted model")
    print(f"de Graaf et al.: accepted fitted Pauli model <= {2 * 0.0031:.6f}")


if __name__ == "__main__":
    verify_record_witness()
    verify_equality_cases()
    verify_pointer_readout()
    published_points()
