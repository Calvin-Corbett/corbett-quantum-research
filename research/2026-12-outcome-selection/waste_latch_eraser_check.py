"""Check what the waste photon of a microwave counter can reveal about a click."""

import argparse
from collections import defaultdict
from math import comb
from pathlib import Path

import numpy as np
from scipy.integrate import cumulative_trapezoid, quad
from scipy.optimize import brentq


def read_published_envelope(path):
    """Read the filled envelope of Fig. 4(c) in the final PRX PDF."""
    import fitz

    with fitz.open(path) as document:
        page = document[4]
        candidates = [
            drawing for drawing in page.get_drawings()
            if drawing["fill"] is not None and len(drawing["items"]) > 300
            and 133 < drawing["rect"].y0 < 136 and drawing["rect"].y1 < 165
        ]
        if len(candidates) != 1:
            raise ValueError("Cannot uniquely locate the published mode-envelope polygon")
        items = candidates[0]["items"]
        if any(item[0] not in ("l", "c") for item in items):
            raise ValueError("Unexpected path geometry")
        # Two short near-baseline portions are Bezier curves. Use their endpoints.
        points = [point for item in items for point in (item[1], item[-1])]
        cross_sections = defaultdict(list)
        for point in points:
            cross_sections[round(point.x, 4)].append(point.y)

    columns = np.array(sorted(cross_sections))
    # Axis marks 0 and 0.5 microseconds are 80.637 and 110.133 page points.
    time = (columns - 80.637) / (2 * (110.133 - 80.637))
    amplitude = np.array([
        (max(cross_sections[x]) - min(cross_sections[x])) / 2 for x in columns
    ])
    return time, amplitude


def window_calibration(time, amplitude):
    cumulative = cumulative_trapezoid(amplitude**2, time, initial=0)
    cumulative /= cumulative[-1]
    starts = np.linspace(time[0], time[-1], 20001)

    def max_weight(width):
        left = np.interp(starts, time, cumulative)
        right = np.interp(starts + width, time, cumulative)
        return float(np.max(right - left))

    print(f"Median of the published mode: {np.interp(.5, cumulative, time):.6f} us")
    for width in (.05, .10, .20, .25, .50):
        weight = max_weight(width)
        central = min(1, (1 - .75) / (1 - weight))
        calibration = min(1, (1 - .66) / (1 - weight))
        print(f"{1000*width:.0f} ns: maximum weight {weight:.6f}, "
              f"tag fractions {central:.6f} (central), {calibration:.6f} (lower calibration)")
    for population in (.66, .75):
        width = brentq(lambda width: max_weight(width) - population, 0, time[-1])
        print(f"All-record model at P1={population:.2f} requires duration >= {width:.6f} us")


def balanced_number_witness():
    # The measured mode is a balanced sum of two normalized half-packet modes.
    # If the number in each half is dephased, the effect is evaluated on |n,m>.
    maximum = 0.0
    for total in range(1, 81):
        for left in range(total + 1):
            right = total - left
            prob = (left - right)**2 * comb(total, left) / (total * 2**total)
            maximum = max(maximum, prob)
    assert maximum <= .5
    print("3320 balanced-split Fock controls; largest single-mode P1 =", maximum)


def eraser_factor(decay, detuning, width):
    pole = decay - 1j * detuning
    if width is None:
        return decay / abs(pole)
    return decay / abs(pole) * abs(np.expm1(-pole * width)) / -np.expm1(-decay * width)


def check_eraser():
    rng = np.random.default_rng(20261210)
    for _ in range(160):
        decay = rng.uniform(.3, 5)
        detuning = rng.uniform(-8, 8)
        width = rng.uniform(.01, 2)
        real = quad(lambda t: decay * np.exp(-decay*t) * np.cos(detuning*t), 0, width)[0]
        imag = quad(lambda t: decay * np.exp(-decay*t) * np.sin(detuning*t), 0, width)[0]
        manual = abs(real + 1j*imag) / -np.expm1(-decay*width)
        calculated = eraser_factor(decay, detuning, width)
        assert abs(manual - calculated) < 2e-12

    for _ in range(128):
        a, b, mu = rng.uniform(.01, 1, 3)
        phase = rng.uniform(-np.pi, np.pi)
        mix = np.sqrt(a*b) * mu * np.exp(1j*phase)
        state = np.array([[a, mix], [mix.conjugate(), b]]) / (a+b)
        target = np.array([1., np.exp(-1j*phase)]) / np.sqrt(2)
        fidelity = np.vdot(target, state @ target).real
        assert abs(fidelity - (.5 + np.sqrt(a*b)*mu/(a+b))) < 1e-13

    decay = 2*np.pi*2.38
    detuning = 2*np.pi*5.0
    for width in (None, .1, .05, .02, .01):
        coherence = eraser_factor(decay, detuning, width)
        print(f"Eraser bin {width}: C={coherence:.6f}, Bell fidelity={(1+coherence)/2:.6f}")
    print("160 bin integrals and 128 heralded density-matrix checks passed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("paper", type=Path, help="Final published Lescanne et al. PRX PDF")
    args = parser.parse_args()
    window_calibration(*read_published_envelope(args.paper))
    balanced_number_witness()
    check_eraser()


if __name__ == "__main__":
    main()
