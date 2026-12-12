"""Recover the measured two-port readout traces and check the coherence budget."""

import argparse
from collections import defaultdict
import hashlib
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import least_squares


PDF_SHA256 = "3044c902fe022e38e730ad7c0ddf84dc5f544eb4a4754c957bef31c526fb0ef1"


def check_passive_mixing():
    rng = np.random.default_rng(4183)
    for _ in range(100):
        fields = rng.normal(size=(12, 2)) + 1j * rng.normal(size=(12, 2))
        gram = fields.conj().T @ fields / 2
        total = np.trace(gram).real
        phase = rng.uniform(-np.pi, np.pi)
        mixing = np.array([[1, 1], [np.exp(1j * phase), -np.exp(1j * phase)]]) / np.sqrt(2)
        mixed = fields @ mixing
        weights = np.sum(abs(mixed) ** 2, axis=0) / 2
        np.testing.assert_allclose(weights.sum(), total)
        np.testing.assert_allclose(weights[0], total / 2 + (np.exp(1j * phase) * gram[0, 1]).real)
        optimal_balanced = total / 2 + abs(gram[0, 1])
        assert weights[0] <= optimal_balanced + 1e-12
        assert optimal_balanced <= np.linalg.eigvalsh(gram)[-1] + 1e-12
        other_loss = 0.37
        raw_log_loss = other_loss + total
        joint_log_loss = other_loss
        np.testing.assert_allclose(2 * other_loss + weights.sum(), raw_log_loss + joint_log_loss)
    print("Checked 100 complex two-port waveforms and complementary recovery budgets.")


def extract_spectral_curves(page):
    plot = fitz.Rect(348, 120, 540, 213)
    colors = {(1., 0., 0.): "T", (0., 0., 1.): "R", (0., 0., 0.): "T+R"}
    curves = {}
    for path in page.get_drawings():
        if len(path["items"]) != 92 or not plot.contains(path["rect"]):
            continue
        vertices = [path["items"][0][1], *(line[2] for line in path["items"])]
        x = np.array([point.x for point in vertices])
        y = np.array([point.y for point in vertices])
        freq = 7.975 + 0.002 * (x - 433.377) / 42.211
        distance = (212.092 - y) / 18.1834
        curves[colors[path["color"]]] = (freq, distance)
    assert set(curves) == {"T", "R", "T+R"}
    freq, transmission = curves["T"]
    np.testing.assert_allclose(freq, curves["R"][0])
    np.testing.assert_allclose(freq, curves["T+R"][0])
    return freq, transmission, curves["R"][1], curves["T+R"][1]


def fit_phase_inset(page):
    # The five measured points have vertical error bars. Use their midpoints.
    bars = defaultdict(list)
    for path in page.get_drawings():
        box = path["rect"]
        if (
            len(path["items"]) == 1
            and path["color"] == (0., 0., 0.)
            and box.width < 1e-5
            and 473.1 < box.x0 < 533
            and 120.606 < box.y0 < box.y1 < 144.631
        ):
            bars[round(box.x0, 4)].extend((box.y0, box.y1))
    assert len(bars) == 5
    phases, gains, reported_scales = [], [], []
    for x, bounds in sorted(bars.items()):
        low, high = min(bounds), max(bounds)
        phases.append((x - 503.295) / 9.62475)
        gains.append((144.631 - (high + low) / 2) / 16.0167)
        reported_scales.append((high - low) / 32.0334)
    phases, gains, reported_scales = map(np.asarray, (phases, gains, reported_scales))

    def residual(parameters):
        amplitude, offset = parameters
        return (amplitude * np.cos((phases - offset) / 2) - gains) / reported_scales

    fit = least_squares(residual, [1.4, 0])
    if not fit.success:
        raise ArithmeticError(fit.message)
    return fit.x


def analyze(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as doc:
        frequency, transmission, reflection, combined = extract_spectral_curves(doc[2])
        phase_fit = fit_phase_inset(doc[2])
    peak = int(np.argmax(combined))
    t, r, bright = transmission[peak], reflection[peak], combined[peak]
    fitted_power_share = bright**2 / (t**2 + r**2)
    peak_enhancement = 2 * bright / (transmission.max() + reflection.max())
    qi, qc, fr_mhz = 10502, 5704, 7975.6  # Sample Q2 in Table S1.
    external_share = qi / (qi + qc)
    loaded_linewidth_mhz = fr_mhz * (1 / qi + 1 / qc)
    combined_after_taps = external_share * fitted_power_share / 2
    joint_with_direct_taps = external_share * (1 + fitted_power_share) / 2
    print(
        f"Fig. 3: {len(frequency)} vector vertices per curve; maximum combined spacing at "
        f"{frequency[peak]:.6f} GHz; T={t:.6f}, R={r:.6f}, T+R={bright:.6f}"
    )
    print(f"  gain using each path's own maximum={peak_enhancement:.6f}")
    print(f"  same-frequency calibrated share of hybrid input difference power in bright output={fitted_power_share:.6f}")
    print(f"  weighted five-device phase inset fit: cosine amplitude={phase_fit[0]:.6f}, offset={phase_fit[1]:.6f} rad")
    print(
        f"Q2: linewidth={loaded_linewidth_mhz:.6f} MHz, internal record-power share={1-external_share:.6f},"
        f" cavity energy lifetime={1000 / (2 * np.pi * loaded_linewidth_mhz):.3f} ns"
    )
    print(
        f"Ideal collection with Fig. 2a taps: bright-only total share={combined_after_taps:.6f};"
        f" bright and both direct taps={joint_with_direct_taps:.6f}."
    )
    np.testing.assert_allclose(
        [peak_enhancement, fitted_power_share, phase_fit[0]],
        [1.390992, 0.986728, 1.397531],
        atol=2e-5,
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("PDF differs from the arXiv edition used to calibrate the plotted axes")
    check_passive_mixing()
    analyze(pdf)


if __name__ == "__main__":
    main()
