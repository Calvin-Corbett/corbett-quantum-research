"""Verify the pump record and the ideal two-output erasure of a detector latch."""

import numpy as np
from scipy.linalg import expm
from scipy.special import gammaln


def conversion_amplitudes(total, pulse):
    return np.sin(pulse * np.sqrt(np.arange(total + 1)))


def split_number_state(total):
    n = np.arange(total + 1)
    log_weights = gammaln(total + 1) - gammaln(n + 1) - gammaln(total - n + 1)
    return np.exp((log_weights - total * np.log(2)) / 2)


def matched_pump_state(amplitudes):
    if np.any(amplitudes[1:] <= 0):
        raise ValueError("Matching construction requires nonzero positive amplitudes")
    logs = np.r_[0, np.cumsum(np.log(amplitudes[:0:-1]) - np.log(amplitudes[1:]))]
    result = np.exp(logs - np.max(logs))
    return result / np.linalg.norm(result)


def conversion_maps(amplitudes):
    total = len(amplitudes) - 1
    arm_a = np.zeros((total, total + 1))
    arm_b = np.zeros_like(arm_a)
    m = np.arange(total)
    arm_a[m, m+1] = amplitudes[m+1]
    arm_b[m, m] = amplitudes[total-m]
    return arm_a, arm_b


def conversion_stats(pump, amplitudes):
    left = pump[1:] * amplitudes[1:]
    right = pump[:-1] * amplitudes[:0:-1]
    eta = (np.linalg.norm(left)**2 + np.linalg.norm(right)**2) / 2
    return eta, abs(np.vdot(right, left)) / eta


def exact_erasure_from_twirl(weights, amplitudes):
    return np.dot(weights, amplitudes * amplitudes[::-1]) / np.dot(weights, amplitudes**2)


def matrix_checks():
    rng = np.random.default_rng(20261210)
    checks = 0
    for total in range(1, 33):
        for _ in range(8):
            pulse = rng.uniform(.15, 2.95) / np.sqrt(total)
            s = conversion_amplitudes(total, pulse)
            # Each exact resonant block couples n pump quanta at sqrt(n).
            explicit = np.array([
                (1j * expm(-1j * pulse * np.sqrt(n) * np.array([[0, 1], [1, 0]])))[1, 0]
                for n in range(total+1)
            ])
            assert np.allclose(s, explicit.real, atol=1e-14)
            theta = rng.uniform(-np.pi, np.pi)
            n = np.arange(total + 1)
            pump = matched_pump_state(s) * np.exp(1j * theta * n)
            a, b = conversion_maps(s)
            coherent = np.outer(pump, pump.conj())
            twirled = np.diag(np.abs(pump)**2)
            for arm in (a, b):
                assert np.allclose(
                    np.trace(arm @ coherent @ arm.conj().T),
                    np.trace(arm @ twirled @ arm.conj().T),
                )
            eta, visibility = conversion_stats(pump, s)
            assert abs(visibility - 1) < 1e-12
            assert abs(np.trace(a @ twirled @ b.conj().T)) < 1e-14
            assert abs(np.trace(a @ coherent @ b.conj().T) - eta*np.exp(1j*theta)) < 2e-13
            phase_basis = np.exp(2j*np.pi*np.outer(np.arange(total), np.arange(total))/total)
            phase_basis /= np.sqrt(total)
            branch_cross = a @ twirled @ b.conj().T
            observed = np.diag(phase_basis.conj().T @ branch_cross @ phase_basis)
            prediction = exact_erasure_from_twirl(np.abs(pump)**2, s)
            assert abs(np.abs(observed).sum() / eta - prediction) < 1e-12
            checks += 1
    print(f"{checks} finite-pump, identical-count, and joint-erasure controls passed")


def two_photon_control():
    # Latch label, waste arm, and remaining pump arm are three logical two-state systems.
    # Each outgoing signal is one photon, with its bit encoding its arm.
    g, e = np.eye(2)
    plus = (g + e) / np.sqrt(2)
    h = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
    state = (np.kron(g, np.kron(g, e)) + np.kron(e, np.kron(e, g))) / np.sqrt(2)
    after_waste = (np.kron(np.eye(2), np.kron(h, np.eye(2))) @ state).reshape(2,2,2)
    after_both = (np.kron(np.eye(2), np.kron(h, h)) @ state).reshape(2,2,2)
    for waste in (0, 1):
        conditional = after_waste[:, waste, :]
        reduced = conditional @ conditional.conj().T
        assert np.isclose(plus @ reduced @ plus / np.trace(reduced), .5)
        for pump in (0, 1):
            latch = after_both[:, waste, pump]
            correct = np.diag([1, (-1) ** (waste+pump)])
            assert np.isclose(np.linalg.norm(latch)**2, .25)
            assert np.isclose(abs(plus @ correct @ latch)**2 / np.linalg.norm(latch)**2, 1)
    print("All four time-independent pump/waste port signs verified")


def print_benchmarks():
    print("N, split efficiency, split visibility, tailored efficiency, tuned tailored efficiency")
    for n in (2, 4, 8, 16, 64, 1024):
        nominal = conversion_amplitudes(n, np.pi / np.sqrt(2*n))
        tuned_pulse = np.pi/2 - (np.pi/(16*n)) ** (1/3)
        tuned = conversion_amplitudes(n, tuned_pulse / np.sqrt(n/2))
        eta, visibility = conversion_stats(split_number_state(n), nominal)
        matched = conversion_stats(matched_pump_state(nominal), nominal)[0]
        tuned_eta = conversion_stats(matched_pump_state(tuned), tuned)[0]
        print(f"{n:4d}  {eta:.9f}  {visibility:.9f}  {matched:.9f}  {tuned_eta:.9f}")
    n = 65536
    chosen = np.pi/2 - (np.pi/(16*n)) ** (1/3)
    amplitudes = conversion_amplitudes(n, chosen / np.sqrt(n/2))
    eta, _ = conversion_stats(matched_pump_state(amplitudes), amplitudes)
    print("Large-N tailored loss coefficient:",
          (1-eta)*n**(2/3), "asymptotic", 3*(np.pi/16)**(2/3))


if __name__ == "__main__":
    matrix_checks()
    two_photon_control()
    print_benchmarks()
