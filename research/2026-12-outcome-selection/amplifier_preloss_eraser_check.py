"""Check the lost-port eraser and read the measured curves in Murch Fig. 2d."""

import argparse
import hashlib
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import factorial


PDF_SHA256 = "93a616d601ebbcc9a0e5b520ebed539b83176a91f11cc1e6a3ced68f05590ba1"


def phase_recovery(log_overlap, upstream, downstream, gain, selector_log=0):
    amplified_fraction = downstream * gain / (downstream * gain + 1 - downstream)
    return np.exp(-selector_log - log_overlap * (1 - upstream * amplified_fraction))


def environment_overlap(log_overlap, upstream, downstream, gain, selector_log):
    upstream_overlap = np.exp(-log_overlap * (1 - upstream))
    x_variance = (downstream + (1 - downstream) / gain) / 2
    x_distance_squared = 4 * log_overlap * upstream * (1 - downstream) / gain
    downstream_overlap = np.exp(-x_distance_squared / (8 * x_variance))
    return np.exp(-selector_log) * upstream_overlap * downstream_overlap


def accessible_state(log_overlap, upstream, selector_log):
    """Qubit-field state for an equal superposition at the amplifier input."""
    occupation = np.arange(48)
    alpha = np.sqrt(log_overlap * upstream / 2)
    positive = np.exp(-alpha**2 / 2) * alpha**occupation / np.sqrt(factorial(occupation))
    negative = (-1) ** occupation * positive
    off_diagonal = np.exp(-selector_log - log_overlap * (1 - upstream)) * np.outer(positive, negative)
    return np.block(
        [[np.outer(positive, positive), off_diagonal], [off_diagonal.T, np.outer(negative, negative)]]
    ) / 2


def check_loss():
    for upstream in (0.3, 0.6, 1.0):
        for downstream in (0.1, 0.66, 1.0):
            for gain in (1, 3, 100):
                np.testing.assert_allclose(
                    phase_recovery(0.9, upstream, downstream, gain, 0.07),
                    environment_overlap(0.9, upstream, downstream, gain, 0.07),
                    atol=1e-12,
                )
    pure_loss = accessible_state(1.0, 0.6, 0.0)
    lost_and_selected = accessible_state(0.8, 0.75, 0.2)
    collapse_only = accessible_state(0.6, 1.0, 0.4)
    np.testing.assert_allclose(pure_loss, lost_and_selected, atol=1e-14)
    np.testing.assert_allclose(pure_loss, collapse_only, atol=1e-14)
    print("Verified 27 gain-and-loss cases and three identical complete accessible states.")
    for recapture in (0, 0.5, 1):
        print(
            f"Upstream port recaptured {recapture:.0%}:"
            f" pure-loss log residual={0.4 * (1 - recapture):.3f},"
            f" mixed log residual={0.2 + 0.2 * (1 - recapture):.3f},"
            " selector-only log residual=0.400"
        )


def measured_series(page):
    panel = fitz.Rect(452, 495, 559, 563)
    axes = {}
    for path in page.get_drawings():
        if len(path["items"]) != 37 or not panel.contains(path["rect"]):
            continue
        points = [path["items"][0][1], *(line[2] for line in path["items"])]
        color = tuple(round(channel, 3) for channel in path["color"])
        label = {(0.220, 0.323, 0.643): "X", (0.931, 0.120, 0.141): "Y", (0.137, 0.122, 0.125): "Z"}[color]
        # Page coordinates of the 0 V, 0.1 V, z=0 and z=1 ticks.
        voltages = (np.array([p.x for p in points]) - 504.983) / 332.27
        expectation = (529.75696 - np.array([p.y for p in points])) / 31.16699
        axes[label] = (voltages, expectation)
    assert set(axes) == {"X", "Y", "Z"}
    v, x = axes["X"]
    np.testing.assert_allclose(v, axes["Y"][0])
    np.testing.assert_allclose(v, axes["Z"][0])
    assert len(v) == 38
    return v, x + 1j * axes["Y"][1], axes["Z"][1]


def fit_phase_scan(voltage, transverse):
    def evaluate(slope):
        design = np.column_stack((np.exp(-1j * slope * voltage), np.ones(len(voltage))))
        coefficients = np.linalg.lstsq(design, transverse, rcond=None)[0]
        rms = np.sqrt(np.mean(abs(design @ coefficients - transverse) ** 2))
        return rms, coefficients

    best = minimize_scalar(lambda slope: evaluate(slope)[0], bounds=(10, 40), method="bounded")
    if not best.success:
        raise ArithmeticError(best.message)
    rms, coefficients = evaluate(best.x)
    return abs(coefficients[0]), best.x, rms


def analyze_pdf(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        voltage, transverse, population = measured_series(doc[1])
    amplitude = 0
    for limit in (0.16, 0.11):
        choose = np.abs(voltage) <= limit
        amplitude, slope, rms = fit_phase_scan(voltage[choose], transverse[choose])
        print(
            f"Fig. 2d |V| <= {limit:.2f} V, {choose.sum()} measured vertices:"
            f" amplitude={amplitude:.6f}, slope={slope:.5f}/V, fit RMS={rms:.6f},"
            f" Z RMS={np.sqrt(np.mean(population[choose]**2)):.6f}"
        )
    strength, efficiency, bare_decay = 3.62, 0.49, 1.8 / 20
    log_overlap = strength / (8 * efficiency)
    expected_phase_corrected = np.exp(-bare_decay - log_overlap * (1 - efficiency))
    expected_raw = np.exp(-bare_decay - log_overlap)
    print(f"Published calibration predicts phase-corrected {expected_phase_corrected:.6f}, raw {expected_raw:.6f}.")
    print(f"Assigned wholly to an additional constant factor, the central residual is {1 - amplitude / expected_phase_corrected:.3%}.")
    np.testing.assert_allclose(amplitude, 0.532561, atol=2e-6)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("PDF differs from the published edition used for axis calibration")
    check_loss()
    analyze_pdf(pdf)


if __name__ == "__main__":
    main()
