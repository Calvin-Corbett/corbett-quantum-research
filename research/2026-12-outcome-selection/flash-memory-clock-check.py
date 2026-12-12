"""Check prefix and path-exchange predictions for a finite flash memory."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from scipy.integrate import quad


PDF_SHA256 = "0ded79b153b39deaff97b7a25a5ac1829b985ad632598046e048c7b0dbf7bc28"


def check_onset():
    for deadline in (0.12, 0.7, 1.0, 2.1):
        area, _ = quad(lambda t: min(t, 1)**2, 0, deadline, points=[1] if deadline > 1 else None)
        predicted = deadline**3 / 3 if deadline <= 1 else deadline - 2 / 3
        np.testing.assert_allclose(area, predicted, atol=1e-12)
    print("Box memory, empty preparation at half a memory time: cumulative exact hazard = a*tau / 24.")
    print("A prior occupancy in both cells gives zero cumulative exact hazard at that deadline.")


def square_primitive(time, cycles):
    clipped = np.clip(time, 0, cycles)
    fraction = clipped - np.floor(clipped)
    return min(fraction, 1 - fraction)


def check_swaps():
    for cycles in (1, 2, 5):
        def signal(time):
            return square_primitive(time, cycles) - square_primitive(time - 1, cycles)

        completed, _ = quad(lambda t: signal(t)**2, 0, cycles,
                            points=np.arange(.5, cycles, .5), epsabs=1e-12)
        pending, _ = quad(lambda t: signal(t)**2, cycles, cycles + 1, points=[cycles + .5], epsabs=1e-12)
        np.testing.assert_allclose([completed, pending], [1 / 12, 1 / 12], atol=1e-13)

        def held(time):
            return float(np.clip(time, 0, cycles) - np.clip(time - 1, 0, cycles))

        held_budget, _ = quad(lambda t: held(t)**2, 0, cycles + 1, points=[1, cycles], epsabs=1e-12)
        np.testing.assert_allclose(held_budget, cycles - 1 / 3, atol=1e-13)
        print(f"Box memory, {cycles} swap periods: integrated contrast {completed + pending:.8f} tau;"
              f" held contrast {held_budget:.8f} tau.")

    for dwell in (0.05, 0.25, 1., 2., 5.):
        radius = np.tanh(dwell / 2)
        averaged, _ = quad(lambda t: (1 - (1 + radius) * np.exp(-t))**2 / dwell,
                           0, dwell, epsabs=1e-12)
        prediction = 1 - 2 * radius / dwell
        np.testing.assert_allclose(averaged, prediction, atol=1e-13)
        print(f"Exponential memory, dwell/tau={dwell:.2f}: relative information rate={prediction:.8f},"
              f" relative flash rate={(1 + prediction) / 2:.8f}.")


def check_qubit_model():
    rng = np.random.default_rng(50332)
    for _ in range(24):
        histories = rng.uniform(0, 1, size=(2, 7, 2))
        weights = rng.dirichlet(np.ones(7))
        strengths = 0.02 * np.einsum("s,jsk->jk", weights, np.sqrt(histories))
        states = np.array([np.kron([np.cos(theta[0]), -1j * np.sin(theta[0])],
                                   [np.cos(theta[1]), -1j * np.sin(theta[1])]) for theta in strengths])
        direct_overlap = np.vdot(states[1], states[0])
        expected_overlap = np.prod(np.cos(strengths[1] - strengths[0]))
        np.testing.assert_allclose(direct_overlap, expected_overlap, atol=1e-14)
        expected_probabilities = np.column_stack((np.cos(strengths[:, 0])**2, np.sin(strengths[:, 0])**2))
        np.testing.assert_allclose((abs(states.reshape(2, 2, 2))**2).sum(axis=2), expected_probabilities, atol=1e-14)
    clean = np.array([[.07, 0.], [0., .07]])
    occupied = clean + .03
    np.testing.assert_allclose(np.sin(clean)[1, 0], 0, atol=1e-14)
    assert (np.sin(occupied)**2).min() > 0
    np.testing.assert_allclose(np.prod(np.cos(clean[0] - clean[1])),
                               np.prod(np.cos(occupied[0] - occupied[1])), atol=1e-14)
    print("Verified 24 finite two-qubit event amplitudes, coherence overlaps and record probabilities.")


def get_benchmark(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as document:
        first = document[0].get_text()
        methods = document[3].get_text()
        drawings = {entry["seqno"]: entry for entry in document[1].get_drawings()}
    spacing = float(re.search(r"spacing d ¼ (\d+) nm", first)[1])
    timings = re.search(r"(\d+) μs per shift plus τπ ¼ (\d+) μs per π pulse", methods)
    shift, pulse = map(float, timings.groups())

    def center(seq):
        rect = drawings[seq]["rect"]
        return (rect.x0 + rect.x1) / 2, (rect.y0 + rect.y1) / 2

    x0, x4 = 2 * center(666)[0] - center(668)[0], center(665)[0]
    y0, y1 = center(677)[1], center(687)[1]
    points = {}
    for geometry, marker_ids in (("single", range(785, 808, 2)), ("double", range(809, 820, 2))):
        markers = {}
        for seq in marker_ids:
            x, y = center(seq)
            n = 4 * (x - x0) / (x4 - x0)
            assert abs(n - round(n)) < 0.13
            markers[round(n)] = (y0 - y) / (y0 - y1)
        points[geometry] = markers
    print(f"Published lattice spacing={spacing:g} nm, shift={shift:g} us, pulse={pulse:g} us.")
    print(f"Published contrasts at 24 shifts: single={points['single'][24]:.5f}, double={points['double'][24]:.5f}."
          f" At the matched maximum separation, single at 12 shifts={points['single'][12]:.5f}.")
    return spacing, shift, pulse


def diamond_lobe(step_time, pulse_time, spacing, sample):
    time, positions = [0.], [0.]
    for step in range(12):
        time.append(time[-1] + step_time)
        positions.append(positions[-1] + (spacing / 2 if step < 6 else -spacing / 2))
        if step not in (5, 11):
            time.append(time[-1] + pulse_time)
            positions.append(positions[-1])
    n = round(time[-1] / sample)
    return np.interp((np.arange(n) + .5) * sample, time, positions)


def spatial_budget(positions, sample, memory, width):
    squared_divisor = 8 * width**2
    if memory == 0:
        return sample * np.sum(-np.expm1(-4 * positions**2 / squared_divisor))
    times = np.arange(len(positions)) * sample
    correlation = np.maximum(0, memory - abs(times[:, None] - times)) / memory**2
    a, b = positions[:, None], positions[None, :]
    overlap = np.exp(-(a - b)**2 / squared_divisor) - np.exp(-(a + b)**2 / squared_divisor)
    return sample**2 * np.sum(correlation * overlap)


def shape_benchmark(spacing, shift, pulse):
    budgets = []
    for sample in (1.0, .5):
        lobe = diamond_lobe(shift, pulse, spacing, sample)
        middle = np.zeros(round(pulse / sample))
        equal_visit = np.concatenate((lobe, middle, lobe))
        exchange = np.concatenate((lobe, middle, -lobe))
        memory = len(exchange) * sample
        width = 100.
        markov = spatial_budget(equal_visit, sample, 0, width)
        np.testing.assert_allclose(spatial_budget(exchange, sample, 0, width), markov, atol=1e-12)
        hold = spatial_budget(equal_visit, sample, memory, width)
        swapped = spatial_budget(exchange, sample, memory, width)
        budgets.append((markov, hold, swapped))
    np.testing.assert_allclose(budgets[0], budgets[1], rtol=4e-5)
    markov, hold, swapped = budgets[-1]
    print(f"Illustrative shaped waveform at tau={memory:g} us: Markov budget={markov:.3f} us,"
          f" same sign finite memory={hold:.3f} us, exchange finite memory={swapped:.3f} us,"
          f" ratio={swapped / hold:.6f}.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("use the Bonn copy of the published PDF linked in the note")
    check_qubit_model()
    check_onset()
    check_swaps()
    shape_benchmark(*get_benchmark(pdf))


if __name__ == "__main__":
    main()
