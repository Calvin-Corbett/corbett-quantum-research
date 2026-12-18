#!/usr/bin/env python3
"""Check the quantized reference required by a causal coherent-output detector."""

from math import exp, expm1, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import poisson

from dp_damped_meter_record_check import meter_sequence


def sector_failure(signal_mean, reference_probabilities):
    signal = poisson.pmf(np.arange(90), signal_mean)
    signed_signal = signal*(-1)**np.arange(signal.size)
    signed_sector_weights = np.convolve(signed_signal, reference_probabilities)
    return np.sum(abs(signed_sector_weights)), signed_sector_weights


def check_bound_and_shape():
    signal_mean = 1.0
    unrestricted = -expm1(-2*signal_mean)
    for reference_mean in (0, 0.25, 1, 3):
        reference = poisson.pmf(np.arange(90), reference_mean)
        failure, sectors = sector_failure(signal_mean, reference)
        formula = exp(-2*min(signal_mean, reference_mean))
        assert_allclose(failure, formula, atol=2e-15)
        assert_allclose(np.sum(sectors), exp(-2*signal_mean), atol=2e-15)
        print(f"Coherent reference A={signal_mean:.2f}, B={reference_mean:.2f}: "
              f"balanced exact report={1-failure:.9f}")
    failure, _ = sector_failure(signal_mean, [0, 1])
    assert_allclose(failure, 1, atol=1e-15)
    weaker_reference = [0.75, 0.25]
    failure, _ = sector_failure(signal_mean, weaker_reference)
    assert -expm1(-0.5) < 1-failure < min(0.5, unrestricted)
    print(f"Nonclassical reference A=1.00, B=0.25: balanced exact report={1-failure:.9f}, "
          "number-state reference alone=0")
    # A reference obtained by convolving Poisson(A) with any extra number
    # distribution saturates the unlimited-reference ceiling.
    reference = np.convolve(poisson.pmf(np.arange(90), signal_mean), [0.3, 0.0, 0.7])
    failure, sector = sector_failure(signal_mean, reference)
    assert_allclose(1-failure, unrestricted, atol=2e-15)
    assert_allclose(sector[:3], exp(-2*signal_mean)*np.array([0.3, 0.0, 0.7]), atol=2e-15)
    print("Poisson(A) reference number law convolved with an extra distribution "
          "attains the unlimited-reference result.")


def check_causal_counter_and_eraser():
    stored, emitted = meter_sequence(1, 1, ((1, 1),))
    signal_mean = emitted/2
    for proportion in (0.25, 1.0):
        reference_mean = proportion*signal_mean
        used = min(signal_mean, reference_mean)
        beam_splitter = np.array([[1, 1], [1, -1]])/sqrt(2)
        plus = beam_splitter @ np.array([sqrt(used), sqrt(used)])
        minus = beam_splitter @ np.array([-sqrt(used), sqrt(used)])
        assert_allclose(abs(plus)**2, [2*used, 0], atol=1e-17)
        assert_allclose(abs(minus)**2, [0, 2*used], atol=1e-17)
        write_prob = -expm1(-2*used)
        count_return = (1+exp(-2*used))/2
        print(f"Leaking meter Omega*H=1, B/A={proportion:.2f}: "
              f"exact count={write_prob:.9f}, erasing spare modes after count={count_return:.9f}")

    # Photon-number parity undoes the sign of either optical state, even
    # when its global phase varies from shot to shot.
    total_signal_mean = signal_mean+stored/2
    amplitudes = np.sqrt(poisson.pmf(np.arange(60), total_signal_mean))
    target = np.array([1, 1])/sqrt(2)
    for optical_phase in (0, 0.11, 1.7, 2.9):
        overlap = 0.0
        for number, amplitude in enumerate(amplitudes):
            parity = (-1)**number
            tagged = amplitude*np.exp(1j*number*optical_phase)*np.array([1, parity])*target
            restored = np.array([1, parity])*tagged
            overlap += abs(np.vdot(target, restored))**2
        assert_allclose(overlap, 1, atol=1e-14)
    print(f"With full signal capture, number-parity return=1; "
          f"a prior exact projection explaining total loss would cap F={(1+exp(-stored-emitted))/2:.9f}.")


if __name__ == "__main__":
    check_bound_and_shape()
    check_causal_counter_and_eraser()
    print("All number-sector, finite reference and parity-erasure checks passed.")
