"""Replay ion counts and verify the bandwidth limits of an absorbing boundary.

Usage: python absorber_click_law_check.py PATH_TO_ARXIV_PDF
PDF: https://arxiv.org/pdf/1212.4824
"""

import argparse
import math
from pathlib import Path

import fitz
import numpy as np


def read_ion_inset(drawings, x_zero, x_500, y_ticks, color, marker_segments):
    (y_low, count_low), (y_high, count_high) = y_ticks
    scale = (count_high - count_low) / (y_low - y_high)
    results = {}
    for drawing in drawings:
        if drawing["fill"] != color or len(drawing["items"]) != marker_segments:
            continue
        box = drawing["rect"]
        x = (box.x0 + box.x1) / 2
        y = (box.y0 + box.y1) / 2
        if x_zero < x < x_500 + 1 and 65 < y < 147:
            position = 500 * (x - x_zero) / (x_500 - x_zero)
            current = 50 * round(position / 50)
            assert abs(current - position) < 1
            assert current not in results
            results[current] = count_low + scale * (y_low - y)
    assert sorted(results) == list(range(50, 501, 50))
    return results, scale


def read_error_span(drawings, x, color):
    bars = [
        drawing["rect"] for drawing in drawings
        if drawing["color"] == color and len(drawing["items"]) == 1
        and abs(drawing["rect"].x0 - x) < 0.01 and drawing["rect"].width < 0.002
        and drawing["rect"].height > 0.4
    ]
    assert len(bars) == 2
    return max(bar.y1 for bar in bars) - min(bar.y0 for bar in bars)


def check_ion_record(pdf_path):
    with fitz.open(pdf_path) as document:
        drawings = document[3].get_drawings()
    early, early_scale = read_ion_inset(
        drawings, 140.36826, 186.19745, ((146.54999, 0), (66.40918, 9)), (0, 1, 1), 4
    )
    late, late_scale = read_ion_inset(
        drawings, 210.37189, 256.20209, ((112.24817, 236), (67.02820, 315)), (0, 1, 0), 2
    )
    early_counts = np.array([early[200], early[500]])
    late_counts = np.array([late[200], late[500]])
    early_error = [early_scale * read_error_span(drawings, x, (0, 0, 1)) / 2
                   for x in (158.70934, 186.19745)]
    late_color = (0.0, 0.5019530057907104, 0.0)
    late_error = [late_scale * read_error_span(drawings, x, late_color) / 2
                  for x in (228.71298, 256.20209)]
    count_ratio_early = early_counts[1] / early_counts[0]
    count_ratio_late = late_counts[1] / late_counts[0]
    assert 2.25 < count_ratio_early < 2.27
    assert 0.91 < count_ratio_late < 0.93
    print(f"Barontini et al. [200, 500] nA: early={early_counts} +/- {np.array(early_error)} ions")
    print(f"Late={late_counts} +/- {np.array(late_error)} ions (plotted bar half-spans)")
    print(f"Count ratios 500/200: early={count_ratio_early:.5f}, late={count_ratio_late:.5f}")
    print(f"Weighted density ratios: early={0.4 * count_ratio_early:.5f}, late={0.4 * count_ratio_late:.5f}")


def absorption(momentum, real_part, imaginary_part):
    return 4 * momentum * imaginary_part / (real_part**2 + (momentum + imaginary_part)**2)


def verify_boundary():
    generator = np.random.default_rng(753)
    momenta, real_parts, imaginary_parts = np.exp(generator.uniform(-3, 3, size=(3, 400)))
    boundary = real_parts + 1j * imaginary_parts
    reflection = (1j * momenta - boundary) / (1j * momenta + boundary)
    assert np.allclose(absorption(momenta, real_parts, imaginary_parts), 1 - abs(reflection)**2)
    assert np.allclose(absorption(momenta, real_parts, imaginary_parts),
                       imaginary_parts / momenta * abs(1 + reflection)**2)
    band = np.exp(np.linspace(-4, 4, 2001))
    optimum = absorption(band, 0, 1)
    for real_part, imaginary_part in zip(real_parts, imaginary_parts):
        current = absorption(band, real_part, imaginary_part)
        assert current.min() <= optimum.min()
        assert current.min() / current.max() <= optimum.min() / optimum.max()

    for ratio in (2.0, 4.0, 100.0):
        center = math.sqrt(ratio)
        minimum = absorption(1.0, 0.0, center)
        assert np.isclose(minimum, absorption(ratio, 0.0, center))
        expected_bias = (1 - math.sqrt(minimum)) / (1 + math.sqrt(minimum))
        high_arm_weight = math.sqrt(minimum) / (1 + math.sqrt(minimum))
        recorded_weight = high_arm_weight / (high_arm_weight + (1 - high_arm_weight) * minimum)
        assert np.isclose(recorded_weight - high_arm_weight, expected_bias)
        weights = generator.dirichlet(np.ones(5), size=1000)
        efficiency = generator.uniform(minimum, 1.0, size=weights.shape)
        conditional = weights * efficiency
        conditional /= conditional.sum(axis=1, keepdims=True)
        assert np.all(abs(conditional - weights).sum(axis=1) / 2 <= expected_bias)
        print(f"Band ratio {ratio:g}: minimax efficiency={minimum:.6f}, sharp Born-weight bias={expected_bias:.6f}")


def verify_randomized_boundary():
    log_momentum = np.linspace(-45, 45, 25001)
    momenta = np.exp(log_momentum)
    assert np.isclose(np.trapezoid(absorption(momenta, 0, 1), log_momentum), 4)
    beta = 0.25
    assert np.trapezoid(absorption(momenta, math.sqrt(1 - beta**2), beta), log_momentum) < 4

    log_settings = np.linspace(-4, 4, 20001)
    for log_incident in (-4, -2, 0, 3, 4):
        numeric = np.trapezoid(absorption(math.exp(log_incident), 0, np.exp(log_settings)), log_settings) / 8
        analytic = (math.tanh((log_incident + 4) / 2) - math.tanh((log_incident - 4) / 2)) / 4
        assert np.isclose(numeric, analytic)
    print(f"Randomized band log width 8: edge={math.tanh(4) / 4:.6f}, center={math.tanh(2) / 2:.6f}")


def verify_layer_clock():
    # Use units hbar = m = 1 and uniform angular-frequency bins for a Fourier
    # transform of the entire arrival-time distribution.
    num_bins = 8192
    frequency_spacing = 0.001
    time_spacing = 2 * math.pi / (num_bins * frequency_spacing)
    frequencies = np.arange(num_bins) * frequency_spacing
    inside = (frequencies >= 0.5**2 / 2) & (frequencies <= 2**2 / 2)
    momentum = np.sqrt(2 * frequencies[inside])
    amplitude = np.sin(math.pi * (momentum - 0.5) / 1.5)**2
    amplitude /= math.sqrt(frequency_spacing * np.sum(abs(amplitude)**2 / momentum))
    boundary = 0.2 + 1j

    def temporal_density(field):
        integrand = np.zeros(num_bins, dtype=complex)
        integrand[inside] = amplitude * field / momentum
        return abs(np.fft.fft(integrand) * frequency_spacing / math.sqrt(2 * math.pi))**2

    robin = temporal_density(2j * momentum / (1j * momentum + boundary))
    total_robin = robin.sum() * time_spacing
    expected = frequency_spacing * np.sum(abs(amplitude)**2 / momentum * absorption(momentum, 0.2, 1))
    assert np.isclose(total_robin, expected)

    depths = np.linspace(0, 1, 21)
    errors = []
    for width in (0.08, 0.04, 0.02, 0.01):
        q = np.sqrt(momentum**2 + boundary / width)
        layer_impedance = q * np.tan(q * width)
        reflection = (1j * momentum - layer_impedance) / (1j * momentum + layer_impedance)
        surface = 1 + reflection
        samples = [temporal_density(surface * np.cos(q * width * (1 - z)) / np.cos(q * width))
                   for z in depths]
        layer = np.trapezoid(samples, depths, axis=0)
        error = np.sum(abs(layer - robin)) * time_spacing
        errors.append(error)
        absorbed = frequency_spacing * np.sum(abs(amplitude)**2 / momentum * (1 - abs(reflection)**2))
        assert np.isclose(layer.sum() * time_spacing, absorbed, atol=2e-5)
        print(f"Layer width {width:.2f}: integrated click-time difference={error:.6g}")
    assert np.allclose(np.array(errors[:-1]) / errors[1:], 2, atol=0.2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ion_count_pdf", type=Path)
    check_ion_record(parser.parse_args().ion_count_pdf)
    verify_boundary()
    verify_randomized_boundary()
    verify_layer_clock()
    print("Verified one-port norm balance, conditional odds bounds and the logarithmic bandwidth integral.")


if __name__ == "__main__":
    main()
