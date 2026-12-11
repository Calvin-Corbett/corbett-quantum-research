"""Reconstruct the real NMR work traces and check the calibrated recurrence bounds."""

import argparse
from pathlib import Path

import fitz
import numpy as np
from PIL import Image
from scipy.optimize import least_squares


def contiguous_runs(indices):
    return [run for run in np.split(indices, np.flatnonzero(np.diff(indices) > 1) + 1)
            if run.size]


def extract_trace(image, top, marker_edge=11, minimum_diameter=15):
    # Top edge and six ticks set the horizontal scale. Use the blue marker
    # interior and reject columns where the connecting line is the longest run.
    rgb = np.asarray(image.crop((275, top, 2220, top + 1442)).convert("RGB"))
    near_black = rgb[6:19].max(axis=2) < 90
    columns = np.flatnonzero(near_black.sum(axis=0) > 9)
    _, x_zero, _, _, _, _, x_hundred = [run.mean() for run in contiguous_runs(columns)]
    red, green, blue = np.moveaxis(rgb, 2, 0)
    marker = (blue > 120) & (red < 85) & (green < 85)
    right_edge = np.nonzero(marker)[1].max()
    positions = np.linspace(x_zero, right_edge - marker_edge, 360)
    times, signal = [], []
    for position in positions:
        runs = contiguous_runs(np.flatnonzero(marker[:, round(position)]))
        longest = max(runs, key=len, default=np.array([]))
        if len(longest) >= minimum_diameter:
            times.append(100 * (position - x_zero) / (x_hundred - x_zero))
            signal.append((720 - longest.mean()) / 1309)
    return np.array(times), np.array(signal)


def fit_decay_rate(time, signal):
    # Both frequency guesses follow from the figure time axis and the
    # two positive work frequencies. Free phases accommodate small time shifts.
    def residual(parameters):
        rate, freq_low, freq_high, offset, c_low, s_low, c_high, s_high = parameters
        low = 2 * np.pi * freq_low * time
        high = 2 * np.pi * freq_high * time
        oscillation = (c_low * np.cos(low) + s_low * np.sin(low)
                       + c_high * np.cos(high) + s_high * np.sin(high))
        return offset + np.exp(-rate * time) * oscillation - signal

    guess = [0.002, 0.161, 0.376, 0, 0.25, 0, 0.25, 0]
    result = least_squares(residual, guess, loss="soft_l1", f_scale=0.02)
    if not result.success:
        raise RuntimeError(result.message)
    return 1000 * result.x[0], np.median(np.abs(result.fun)), result.x[1:3]


def read_figures(pdf):
    # Upper axis edge coordinates in the native figures embedded on each page.
    figures = {6: (180, 2039, 3879, 5663, 7544),
               7: (180, 2020, 3854, 5645, 7521)}
    with fitz.open(pdf) as document:
        for page_index, tops in figures.items():
            xref = max(document[page_index].get_images(), key=lambda row: row[2] * row[3])[0]
            pixmap = fitz.Pixmap(document, xref)
            with Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples) as image:
                for top in tops:
                    yield page_index, [extract_trace(image, top, marker_edge)
                                       for marker_edge in (9, 11, 13)]


def check_recurrence():
    rng = np.random.default_rng(1914)
    line_centres = np.array([-3500, -1500, 1500, 3500])
    for _ in range(500):
        weights = rng.dirichlet(np.ones(4))
        repetition = rng.integers(1, 21)
        virtual_time = repetition * 0.001
        elapsed_time = rng.uniform(0.01, 0.2)
        error = rng.uniform(0, 0.20 / virtual_time)
        timing_error = rng.uniform(-0.05, 0.05) / (max(abs(line_centres)) + error)
        actual_time = virtual_time + timing_error
        leakage = rng.uniform(0, 0.05)
        gamma = rng.uniform(0, 10)
        ordinary_transfer = rng.uniform(0.2, 1)

        phase = np.exp(2j * np.pi * virtual_time * line_centres)
        assert np.isclose(abs(phase @ weights), 1, atol=1e-12)
        detuned = line_centres + rng.uniform(-error, error, len(weights))
        unbroadened = ((1 - leakage) * (np.exp(2j * np.pi * actual_time * detuned) @ weights)
                       + leakage * np.exp(rng.uniform(-np.pi, np.pi) * 1j))
        measured = abs(unbroadened) * ordinary_transfer * np.exp(-gamma * elapsed_time)
        arc = 2 * np.pi * (error * abs(actual_time) + max(abs(line_centres)) * abs(timing_error))
        floor = (1 - leakage) * np.cos(arc) - leakage
        ratio = measured / ordinary_transfer
        upper_rate = -np.log(ratio) / elapsed_time
        lower_rate = max(0, np.log(floor / ratio) / elapsed_time) if floor > 0 else 0
        assert lower_rate <= gamma + 1e-9
        assert gamma <= upper_rate + 1e-9

        # A phase flip and the unobserved selection have identical reduced
        # states, including off-diagonal blocks for a two-level reference.
        amplitudes = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        state = amplitudes @ amplitudes.conj().T
        state /= state.trace()
        z = np.diag([1, 1, -1, -1])
        dephased = state.copy()
        dephased[:2, 2:] = dephased[2:, :2] = 0
        no_selection = np.exp(-gamma * elapsed_time)
        after_selection = no_selection * state + (1 - no_selection) * dephased
        odd_parity = (1 - no_selection) / 2
        after_flips = (1 - odd_parity) * state + odd_parity * (z @ state @ z)
        np.testing.assert_allclose(after_selection, after_flips, atol=1e-12)
    print("Verified 500 recurrence bounds and 500 phase-flip channel comparisons.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, help="arXiv:1308.3241v2 PDF")
    arguments = parser.parse_args()
    rates = {6: [], 7: []}
    print("direction row kept decay_per_second median_residual frequency_cycles_per_ms")
    for page, trace_variants in read_figures(arguments.pdf):
        fits = np.array([fit_decay_rate(*trace)[:2] for trace in trace_variants])
        central_trace = trace_variants[1]
        central_rate, error, frequencies = fit_decay_rate(*central_trace)
        rates[page].append(fits[:, 0])
        direction = "F" if page == 6 else "R"
        print(f"{direction} {len(rates[page])} {len(central_trace[0])} {central_rate:.3f} "
              f"{error:.4f} {frequencies[0]:.5f} {frequencies[1]:.5f}")
        assert error < 0.02
    forward, reverse = np.median(rates[6], axis=0), np.median(rates[7], axis=0)
    print(f"Median rates F={forward[1]:.3f} and R={reverse[1]:.3f} inverse seconds.")
    ratios = reverse / forward
    print(f"Reverse/forward {ratios[1]:.3f}; marker-edge sensitivity "
          f"{min(ratios):.3f}–{max(ratios):.3f}.")
    assert np.all(ratios > 2)
    check_recurrence()


if __name__ == "__main__":
    main()
