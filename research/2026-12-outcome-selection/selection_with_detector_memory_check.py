"""Check a memory-robust sharp-event bound and reanalyze Giarmatzi et al.'s counts."""

import argparse
from itertools import product
from pathlib import Path
import json

import numpy as np
from scipy.io import loadmat
from scipy.stats import beta


QUBIT_WIRES = (2, 2, 2, 2)
FIRST_PORT = 0
MIDDLE_PORT = 2
PAULI = {
    "x": np.array([[0, 1], [1, 0]]),
    "y": np.array([[0, -1j], [1j, 0]]),
    "z": np.diag([1, -1]),
    "i": np.eye(2),
}


def partial_trace(operator, dims, axis):
    remaining = operator.shape[0] // dims[axis]
    traced = np.trace(operator.reshape(dims + dims), axis1=axis, axis2=axis + len(dims))
    return traced.reshape(remaining, remaining)


def dephase(operator, dims, axis):
    indices = np.indices(dims)[axis].ravel()
    return operator * (indices[:, None] == indices)


def check_causal(process):
    np.testing.assert_allclose(np.trace(process), 4, atol=1e-9)
    last_trace = partial_trace(process, QUBIT_WIRES, 3)
    prefix = partial_trace(last_trace, (2, 2, 2), 2) / 2
    np.testing.assert_allclose(last_trace, np.kron(prefix, np.eye(2)), atol=2e-9)
    np.testing.assert_allclose(partial_trace(prefix, (2, 2), 1), np.eye(2), atol=2e-9)


def sharp_event_limit(process, axis):
    pinched = dephase(process, QUBIT_WIRES, axis)
    values, vectors = np.linalg.eigh(pinched)
    active = values > 1e-12
    np.testing.assert_allclose(process @ vectors[:, ~active], 0, atol=2e-9)
    root = vectors[:, active] / np.sqrt(values[active])
    return np.linalg.eigvalsh(root.conj().T @ process @ root)[0]


def memory_exchange():
    # The two input classes are even and odd system-memory parity on levels 0,1.
    # The odd states are routed into the same memory level 2.
    permutation = np.arange(6)
    permutation[[1, 2]] = permutation[[2, 1]]
    permutation[[3, 5]] = permutation[[5, 3]]
    return np.eye(6)[permutation]


def ideal_process(exchange):
    # Wire order (initial preparation, mid input, mid output, final input).
    amplitudes = np.zeros((3, 2, 2, 2, 2))
    for initial, returned in product(range(2), repeat=2):
        amplitudes[:, initial, initial, returned, :] = exchange[:, 3 * returned + initial].reshape(2, 3).T
    vectors = amplitudes.reshape(3, 16)
    return vectors.T @ vectors


def reference_state(exchange, flip, probability):
    # Preserve an external reference and copy the source value into the memory.
    joint = np.zeros((2, 2, 3))
    for reference in range(2):
        joint[reference, reference ^ flip, reference] = 1 / np.sqrt(2)
    state = np.outer(joint.ravel(), joint.ravel())
    state = (1 - probability) * state + probability * dephase(state, (2, 2, 3), 1)
    evolution = np.kron(np.eye(2), exchange)
    return partial_trace(evolution @ state @ evolution.T, (2, 2, 3), 2)


def check_memory_example():
    exchange = memory_exchange()
    process = ideal_process(exchange)
    check_causal(process)
    diagonal = dephase(process, QUBIT_WIRES, MIDDLE_PORT)
    restored = np.array([0, 1, 1, 0]) / np.sqrt(2)
    passive = np.diag([0.5, 0, 0, 0.5])
    plus = np.ones((2, 2)) / 2
    testers = []
    for gate in (np.eye(2), PAULI["x"]):
        vector = gate.T.ravel()
        operation = np.outer(vector, vector.conj())
        testers.append(np.kron(np.kron(plus.T, operation.T), plus))
    for probability in (0, 0.12, 0.37, 0.64, 1):
        observed = (1 - probability) * process + probability * diagonal
        check_causal(observed)
        np.testing.assert_allclose(sharp_event_limit(observed, MIDDLE_PORT), probability, atol=1e-12)
        np.testing.assert_allclose(reference_state(exchange, 0, probability), passive, atol=1e-14)
        fidelity = restored @ reference_state(exchange, 1, probability) @ restored
        np.testing.assert_allclose(fidelity, 1 - probability / 2, atol=1e-14)
        np.testing.assert_allclose([np.trace(observed @ tester) for tester in testers],
                                   [0.5, fidelity], atol=1e-14)
    print("memory model: unchanged passive state for all probabilities; controlled echo fidelity 1 - p/2")


def check_two_ports():
    strength = 0.6
    ready = np.diag([1.0, 0.0])
    diagonal = np.kron(np.kron(np.eye(2), ready), np.eye(4)) / 2
    cross = np.kron(np.kron(PAULI["x"], ready), np.kron(PAULI["x"], PAULI["z"])) / 2
    observed = diagonal + strength * cross
    check_causal(observed)
    for axis in (FIRST_PORT, MIDDLE_PORT):
        np.testing.assert_allclose(sharp_event_limit(observed, axis), 1 - strength, atol=1e-12)
    for first, middle in ((0.2, 0.25), (0.3, 0.3)):
        residual = observed
        for probability, axis in ((first, FIRST_PORT), (middle, MIDDLE_PORT)):
            residual = (residual - probability * dephase(residual, QUBIT_WIRES, axis)) / (1 - probability)
        check_causal(residual)
        expectation = min(0, (1 - strength / ((1 - first) * (1 - middle))) / 2)
        np.testing.assert_allclose(np.linalg.eigvalsh(residual)[0], expectation, atol=1e-12)
    print("two-port model: each cap is 0.4; the simultaneous survival product must be at least 0.6")


def pauli_cases(axis, preparing):
    labels = ("zp", "zm") if axis == "i" else (axis + "p", axis + "m")
    if not preparing:
        labels = ("0", "1")
    return ((labels[0], 1), (labels[1], 1 if axis == "i" else -1))


def reconstruct(counts):
    frequencies = {
        setting: {bits: value / sum(results.values()) for bits, value in results.items()}
        for setting, results in counts.items()
    }
    result = np.zeros((16, 16), dtype=complex)
    for a, b, c, d in product(PAULI, repeat=4):
        settings = [pauli_cases(axis, preparing) for axis, preparing in
                    ((a, True), (b, False), (c, True), (d, False))]
        expectation = 0.0
        for ((initial, sign_a), (first, sign_b), (returned, sign_c), (second, sign_d)) in product(*settings):
            key = ",".join((initial, "z" if b == "i" else b, returned, "z" if d == "i" else d))
            expectation += frequencies[key][first + second] * sign_a * sign_b * sign_c * sign_d
        basis = np.kron(np.kron(PAULI[a].T, PAULI[b]), np.kron(PAULI[c].T, PAULI[d]))
        result += expectation * basis / 16
    return result


def binomial_bound(counts, position, tail, upper, failure_bit="1"):
    number = sum(counts.values())
    failures = sum(value for bit_pair, value in counts.items() if bit_pair[position] == failure_bit)
    if upper:
        endpoint = 1 if failures == number else beta.ppf(1 - tail, failures + 1, number - failures)
    else:
        endpoint = 0 if failures == 0 else beta.ppf(tail, failures, number - failures + 1)
    return endpoint


def setting_bound(counts, position, tail, preparation_error):
    if position == 0:
        coherent, controls = "xp,x,xp,x", ("zp,x,xp,x", "zm,x,xp,x")
    else:
        coherent, controls = "xp,x,xp,x", ("xp,x,zp,x", "xp,x,zm,x")
    failure_upper = binomial_bound(counts[coherent], position, tail, upper=True)
    control_lower = sum(binomial_bound(counts[key], position, tail, upper=False) for key in controls) / 2
    denominator = control_lower - preparation_error
    limit = min(1, failure_upper / denominator) if denominator > 0 else 1.0
    return limit, failure_upper, control_lower


def check_archive(arguments):
    exp_matrices = loadmat(arguments.experimental)
    phys_matrices = loadmat(arguments.physical)
    cloud = json.loads(arguments.cloud.read_text(encoding="utf-8"))
    lab = json.loads(arguments.lab.read_text(encoding="utf-8"))
    runs = {}
    for delay, counts in cloud.items():
        first, second = delay.split(",")
        key = f"ibm_{first.split('.')[0]}{second.split('.')[0]}"
        runs[key] = (delay, counts)
    runs["uq_9797"] = next(iter(lab.items()))
    assert set(runs) == set(key.removeprefix("Wexp_") for key in exp_matrices if key.startswith("Wexp_"))
    tail = 0.05 / (len(runs) * 2 * 3)
    bounds = []
    maximum_difference = 0.0
    print("run               first port cap    middle port cap    fitted caps (within numerical tolerance)")
    for name, (delay, counts) in runs.items():
        reconstructed = reconstruct(counts)
        difference = abs(reconstructed - exp_matrices["Wexp_" + name]).max()
        maximum_difference = max(difference, maximum_difference)
        np.testing.assert_allclose(difference, 0, atol=2e-13)
        fitted = phys_matrices["Wph_" + name]
        check_causal(fitted)
        assert np.linalg.eigvalsh(fitted)[0] > -2e-9
        spectral = [sharp_event_limit(fitted, axis) for axis in (FIRST_PORT, MIDDLE_PORT)]
        caps = [setting_bound(counts, position, tail, arguments.preparation_error)
                for position in (0, 1)]
        bounds.append([row[0] for row in caps])
        print(f"{name:12s} {delay:15s} {caps[0][0]:14.6f} {caps[1][0]:16.6f} "
              f"{spectral[0]:17.2e} {spectral[1]:11.2e}")
    print(f"largest raw experiment matrix entry reconstruction discrepancy {maximum_difference:.3e}")
    print("the intervals account for shot noise; replacement preparation errors require a supplied bound")
    if arguments.preparation_error == 0:
        best = np.min(bounds[:-1], axis=0)
        assert np.all((best > 0.01) & (best < 0.027))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("experimental", type=Path)
    parser.add_argument("physical", type=Path)
    parser.add_argument("cloud", type=Path)
    parser.add_argument("lab", type=Path)
    parser.add_argument("--preparation-error", type=float, default=0,
                        help="Independently calibrated bound on the change in control probability")
    arguments = parser.parse_args()
    if not 0 <= arguments.preparation_error <= 1:
        parser.error("preparation-error must be between zero and one")
    check_memory_example()
    check_two_ports()
    check_archive(arguments)


if __name__ == "__main__":
    main()
