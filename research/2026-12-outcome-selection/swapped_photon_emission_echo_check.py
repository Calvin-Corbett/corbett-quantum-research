"""Check the photon exchange eraser and its first-order-record control."""

from itertools import combinations_with_replacement
from math import exp, sqrt

import numpy as np
from numpy.polynomial.legendre import leggauss
from numpy.testing import assert_allclose


def check_beam_splitter():
    # Expand one photon per input into normalized two-photon output Fock states.
    internal_modes = 3
    fock_labels = list(combinations_with_replacement(range(2 * internal_modes), 2))
    fock_rows = {label: index for index, label in enumerate(fock_labels)}
    transform = np.zeros((len(fock_labels), internal_modes**2))
    for i in range(internal_modes):
        for j in range(internal_modes):
            for a_port in (0, 1):
                for b_port in (0, 1):
                    a_mode = a_port * internal_modes + i
                    b_mode = b_port * internal_modes + j
                    pair = tuple(sorted((a_mode, b_mode)))
                    amplitude = (-1)**b_port * (sqrt(2) if a_mode == b_mode else 1) / 2
                    transform[fock_rows[pair], i * internal_modes + j] += amplitude
    assert_allclose(transform.T @ transform, np.eye(internal_modes**2), atol=1e-13)
    port_parities = np.array([1 if i // internal_modes == j // internal_modes else -1
                              for i, j in fock_labels])
    order = np.arange(internal_modes**2).reshape((internal_modes, internal_modes)).T.ravel()
    exchange = np.eye(internal_modes**2)[order]
    assert_allclose(transform.T @ (port_parities[:, None] * transform), exchange, atol=1e-13)

    modes = np.eye(internal_modes)
    for first, second in ((modes[0], modes[1]), (modes[0], modes[0]),
                          (modes[0], (modes[0] + 1j * modes[1]) / sqrt(2))):
        plus = transform @ np.kron(first, second)
        minus = transform @ np.kron(second, first)
        assert_allclose(minus, port_parities * plus, atol=1e-13)
        assert_allclose(np.dot(port_parities, abs(plus)**2), abs(np.vdot(first, second))**2)
    print("Two-photon Fock transformation measures exchange parity, including orthogonal modes.")


def temporal_states(fast_rate, slow_rate, deadline, phase_rate):
    nodes, weights = leggauss(40)
    fractions = (nodes + 1) / 2
    weights = weights / 2
    earlier = deadline * fractions[:, None]
    later_offset = (deadline - earlier) * fractions[None, :]
    later = earlier + later_offset
    measure = (weights[:, None] * weights[None, :]
               * deadline * (deadline - earlier))
    p_fast = 1 - exp(-fast_rate * deadline)
    p_slow = 1 - exp(-slow_rate * deadline)

    def f(times):
        return sqrt(fast_rate / p_fast) * np.exp((-fast_rate + 1j * phase_rate) * times / 2)

    def g(times):
        return sqrt(slow_rate / p_slow) * np.exp((-slow_rate - 1j * phase_rate) * times / 2)

    # Integrate ordered times in two triangles rather than treating quadrature
    # points on the exact-time diagonal as a real tie outcome.
    forward = (np.sqrt(measure) * f(earlier) * g(later)).ravel()
    backward = (np.sqrt(measure) * f(later) * g(earlier)).ravel()
    overlap = sqrt(fast_rate * slow_rate / (p_fast * p_slow))
    exponent = -(fast_rate + slow_rate) / 2 + 1j * phase_rate
    overlap *= np.expm1(exponent * deadline) / exponent
    return forward, backward, abs(overlap)**2, p_fast * p_slow


def check_order_record(forward, backward, overlap, eta, source_fraction):
    first_tag = np.array([1, 0])
    second_tag = np.array([eta, sqrt(1 - eta**2)])
    plus = np.concatenate((forward[:, None] * first_tag, backward[:, None] * second_tag))
    minus = np.concatenate((backward[:, None] * first_tag, forward[:, None] * second_tag))
    assert_allclose(np.linalg.norm(plus), 1, atol=1e-13)
    assert_allclose(np.linalg.norm(minus), 1, atol=1e-13)
    size = len(forward)

    def exchanged(wave):
        return np.concatenate((wave[size:], wave[:size]))

    corrected = np.zeros((2, 2), dtype=complex)
    probabilities = []
    for parity in (1, -1):
        plus_found = ((plus + parity * exchanged(plus)) / 2).ravel()
        minus_found = ((minus + parity * exchanged(minus)) / 2).ravel()
        outgoing = np.stack((plus_found, minus_found)) / sqrt(2)
        branch_state = outgoing @ outgoing.conj().T
        assert_allclose(branch_state[0, 0], branch_state[1, 1], atol=1e-13)
        probabilities.append(np.trace(branch_state).real)
        source_phase = np.diag([1, parity])
        branch_state *= np.array([[1, 1 - source_fraction], [1 - source_fraction, 1]])
        corrected += source_phase @ branch_state @ source_phase
    assert_allclose(probabilities, (1 + eta * overlap * np.array([1, -1])) / 2, atol=1e-13)
    assert_allclose(np.trace(corrected), 1, atol=1e-13)
    bell = np.ones(2) / sqrt(2)
    fidelity = np.vdot(bell, corrected @ bell).real
    assert_allclose(fidelity, (1 + (1 - source_fraction) * eta) / 2, atol=1e-13)
    return probabilities[0], fidelity


if __name__ == "__main__":
    check_beam_splitter()
    for settings in ((1.2, 0.8, 3, 1), (1.4, 0.6, 2, 6), (1, 1, 4, 0)):
        forward, backward, overlap, pair_probability = temporal_states(*settings)
        show = settings == (1.2, 0.8, 3, 1)
        if show:
            print(f"two-photon all-trial acceptance: {pair_probability:.9f}")
            print(f"squared optical waveform overlap: {overlap:.9f}")
        for eta, alpha in ((1, 0), (0, 0), (1, 1), (0.8, 0), (0.8, 0.3)):
            bunch, fidelity = check_order_record(forward, backward, overlap, eta, alpha)
            if show:
                print(f"order overlap={eta:g}, source projection={alpha:g}: "
                      f"bunching={bunch:.9f}, Bell fidelity={fidelity:.9f}")
    print("All swapped-photon emission checks passed.")
