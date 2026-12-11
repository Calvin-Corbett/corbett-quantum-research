"""Reproduce the burst figure and check bounds for collective diagonal records."""

import argparse
from hashlib import sha256
from math import comb
from pathlib import Path

import numpy as np
from numpy.testing import assert_allclose
from scipy.integrate import quad


PDF_HASH = "0317b05f3c2856060210d14c5079e5e8dc05a8936b4eeeb347cffbf730d8ac56"
N_QUBITS = 60
ZERO_LINES = (149.125, 205.466, 261.809)
WINDOWS = ((-300, -50), (0, 50), (75, 275), (250, 500), (500, 1000))


def read_traces(pdf_path):
    import fitz

    assert sha256(pdf_path.read_bytes()).hexdigest() == PDF_HASH
    with fitz.open(pdf_path) as pdf:
        paths = pdf[2].get_drawings()
    traces = []
    for zero in ZERO_LINES:
        path = next(
            path
            for path in paths
            if path["type"] == "s"
            and len(path["items"]) > 600
            and abs(path["rect"].y1 - zero) < 0.01
            and path["rect"].x0 > 75
        )
        x, y = np.array(
            [tuple(path["items"][0][1])] + [tuple(line[2]) for line in path["items"]]
        ).T
        sample = (x - 75.4) / ((227.865 - 75.4) / 801)
        error_count = (zero - y) * 40 / 45.073
        samples = np.rint(sample).astype(int)
        counts = np.rint(error_count).astype(int)
        assert_allclose(sample, samples, atol=0.01, rtol=0)
        assert_allclose(error_count, counts, atol=0.003, rtol=0)
        assert samples[0] == 0 and samples[-1] == 801
        assert np.all(np.diff(samples) > 0)
        traces.append((samples, counts))
    return traces


def trace_statistics(trace, start, end):
    indices, values = trace
    grid = np.arange(802)
    time_us = -500 + 5 * grid
    in_window = (time_us >= start) & (time_us < end)
    displayed = np.interp(grid, indices, values)
    present = in_window[indices]
    rounds = np.count_nonzero(in_window)
    missing = rounds - np.count_nonzero(present)
    high_fill = (values[present].sum() + N_QUBITS * missing) / rounds
    return displayed[in_window].mean(), high_fill, missing


def individual_influences(labels, n):
    strings = np.arange(2**n)
    return np.array(
        [np.mean(labels != labels[strings ^ (1 << i)]) for i in range(n)]
    )


def check_influence():
    rng = np.random.default_rng(891)
    for n in range(2, 7):
        strings = np.arange(2**n)
        for _ in range(16):
            labels = rng.integers(0, 5, size=2**n)
            phases = rng.normal(size=2**n)
            amplitudes = np.exp(1j * phases) / np.sqrt(2**n)
            state = np.outer(amplitudes, amplitudes.conj())
            state[labels[:, None] != labels[None, :]] = 0
            ideal = (labels[:, None] == labels[None, :]) / 2**n
            influences = individual_influences(labels, n)
            for i, influence in enumerate(influences):
                other = strings ^ (1 << i)
                assert_allclose(np.sum(ideal[strings, other]), 1 - influence, atol=1e-14)
                assert np.sum(state[strings, other]).real <= 1 - influence + 1e-14
            complement_probability = np.mean(labels != labels[strings ^ (2**n - 1)])
            assert complement_probability <= influences.sum() + 1e-14
        weights = np.array([int(z).bit_count() for z in strings])
        for threshold in range(1, n + 1):
            found = individual_influences(weights >= threshold, n).sum()
            assert_allclose(found, n * comb(n - 1, threshold - 1) / 2**(n - 1))


def qp_echo():
    # A deliberately coherent stress case based on the reported frequency range,
    # maximum shift and fit parameters. These are not per-cell flux measurements.
    f_qubit = 6e9
    initial_shift = 3e6
    recovery_time = 88e-9 * 0.77 * f_qubit / initial_shift
    hold = 0.75e-6
    for age in (75e-6, 500e-6):
        for toggles in ((), (hold / 2,), (hold / 4, 3 * hold / 4)):
            edges = (0, *toggles, hold)
            terms = []
            for index, (left, right) in enumerate(zip(edges, edges[1:])):
                sign = (-1) ** index
                exact = (
                    initial_shift
                    * recovery_time
                    * np.log1p((right - left) / (recovery_time + age + left))
                )
                integral = quad(
                    lambda t: initial_shift / (1 + (age + t) / recovery_time), left, right
                )[0]
                assert_allclose(exact, integral, atol=1e-13, rtol=1e-12)
                terms.append(sign * exact)
            phase = 2 * np.pi * N_QUBITS * sum(terms)
            print(f"burst age={age*1e6:.0f} us, pulses={len(toggles)}, aligned phase={phase:.8f}")
            if len(toggles) == 2:
                curvature = 2 * initial_shift * recovery_time / (recovery_time + age)**3
                bound = np.pi / 16 * N_QUBITS * curvature * hold**3
                assert abs(phase) <= bound
                print(f"  curvature bound={bound:.8f} rad")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("willow_pdf", type=Path)
    traces = read_traces(parser.parse_args().willow_pdf)
    print("Fig. 2b identifiable vertices:", [len(trace[0]) for trace in traces])
    for start, end in WINDOWS:
        stats = [trace_statistics(trace, start, end) for trace in traces]
        means = [round(float(s[0]), 4) for s in stats]
        print(f"{start}..{end} us, displayed means {means}")
    echo, high_echo, missing = trace_statistics(traces[1], 500, 1000)
    assert_allclose((echo, high_echo, missing), (1.265, 7.7, 11))
    sign_influence = N_QUBITS * comb(N_QUBITS - 1, N_QUBITS // 2 - 1) / 2**(N_QUBITS - 1)
    print(f"per-window all-edge declaration upper={2*echo/N_QUBITS:.6f}, "
          f"arbitrary-fill upper={2*high_echo/N_QUBITS:.6f}")
    print(f"central threshold influence={sign_influence:.6f}, upper={2*echo/sign_influence:.6f}")
    target_decay = np.log(10) / N_QUBITS**2
    predicted_local_errors = -N_QUBITS * np.expm1(-target_decay) / 2
    print(f"Gaussian mark with 90% aligned coherence loss gives {predicted_local_errors:.8f} local errors")
    check_influence()
    print("80 partitions checked, including collective threshold and complementary-pair bounds")
    qp_echo()


if __name__ == "__main__":
    main()
