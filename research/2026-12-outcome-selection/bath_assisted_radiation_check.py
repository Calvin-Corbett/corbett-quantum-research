"""Verify the bath sideband, switching, and energy-bin selection calculations."""

from itertools import product

import numpy as np
from numpy.polynomial.legendre import leggauss


def check_thermal_bounds():
    cases = 0
    for x, beta, gamma, red_a, red_b in product(
        (0.2, 0.8, 1.3), (0.5, 1.8, 6.0), (0.0, 0.05, 0.7), (0.0, 0.4), (0.0, 2.0)
    ):
        q_hot = np.exp(-beta * x)
        q_cold = np.exp(-2 * beta * x)
        red = red_a + red_b + gamma
        blue = q_hot * red_a + q_cold * red_b + gamma
        lower = max(0, (blue - q_hot * red) / (1 - q_hot))
        assert lower <= gamma + 1e-13
        assert gamma <= blue + 1e-13
        for candidate in (lower, blue):
            assert red - candidate >= -1e-13
            assert blue - candidate >= -1e-13
            assert blue - candidate <= q_hot * (red - candidate) + 1e-13
        single_bath_blue = q_hot * (red_a + red_b) + gamma
        np.testing.assert_allclose((single_bath_blue - q_hot * red) / (1 - q_hot), gamma, atol=1e-13)
        cases += 1
    return cases


def check_band_normalization(nodes, weights):
    alpha = 0.25
    z = 1 / (1 + 2 * alpha)
    angle = (nodes + 1) * np.pi / 4
    density = (2 * alpha / np.pi) * np.sin(angle) / (
        1 + 4 * alpha**2 - 4 * alpha * np.cos(2 * angle)
    )
    integrated_blue_weight = z * np.dot(density, weights * np.pi * np.sin(angle) / 2)
    np.testing.assert_allclose(integrated_blue_weight, 1 / 9, rtol=1e-11)
    return 1


def unit_pulse_transform(frequency):
    return np.exp(0.5j * frequency) * np.sinc(frequency / (2 * np.pi))


def smooth_pulse_transform(frequency):
    return (
        0.5 * unit_pulse_transform(frequency)
        - 0.25 * unit_pulse_transform(frequency + 2 * np.pi)
        - 0.25 * unit_pulse_transform(frequency - 2 * np.pi)
    )


def check_switching(nodes, weights):
    bath_frequency = 4 * (nodes + 1)
    bath_weight = bath_frequency * np.exp(-bath_frequency) * weights * 4 / (2 * np.pi)
    pulse_curvature_norm = 4 * np.pi
    cases = 0
    for x, hold in product((0.2, 0.5, 1.0, 1.6), (1, 4, 8, 16, 32)):
        total_gain = x + bath_frequency
        blue = np.dot(bath_weight, abs(hold * smooth_pulse_transform(hold * total_gain)) ** 2)
        upper = (pulse_curvature_norm / hold) ** 2 * np.dot(bath_weight, total_gain**-4)
        assert 0 < blue <= upper
        if hold >= 16:
            red = np.dot(
                bath_weight,
                abs(hold * smooth_pulse_transform(hold * (bath_frequency - x))) ** 2,
            )
            assert blue < red
        cases += 1
    overlap = (nodes + 1) / 2
    for frequency in (0, 0.3, 2 * np.pi, 9.1, 31.7):
        direct = np.dot(
            weights / 2, np.sin(np.pi * overlap) ** 2 * np.exp(1j * frequency * overlap)
        )
        np.testing.assert_allclose(
            direct, smooth_pulse_transform(frequency), rtol=1e-11, atol=1e-13
        )
        cases += 1
    return cases


def check_early_selection():
    cases = 0
    for p, removed_coherence in product(np.linspace(0.01, 0.99, 23), np.linspace(0, 1, 19)):
        coherence = (1 - removed_coherence) * np.sqrt(p * (1 - p))
        minority = min(p, 1 - p)
        retained_minority = min(minority, coherence)
        retained_majority = (
            coherence**2 / retained_minority if retained_minority > 0 else 0
        )
        remainder = np.array([[retained_minority, coherence], [coherence, retained_majority]])
        selected = np.diag([minority, 1 - minority]) - np.diag(np.diag(remainder))
        assert np.linalg.eigvalsh(remainder)[0] >= -1e-13
        assert np.min(np.diag(selected)) >= -1e-13
        recovered_fraction = np.trace(remainder)
        assert recovered_fraction >= 2 * coherence - 1e-13
        expected = (
            minority + coherence**2 / minority if minority < coherence else 2 * coherence
        )
        np.testing.assert_allclose(recovered_fraction, expected, atol=1e-13)
        phase = 0.39
        analyzer = np.array([[0, np.exp(1j * phase)], [np.exp(-1j * phase), 0]])
        np.testing.assert_allclose(
            np.trace(remainder @ analyzer), 2 * coherence * np.cos(phase), atol=1e-13
        )
        cases += 1
    return cases


def main():
    nodes, weights = leggauss(512)
    cases = (
        check_thermal_bounds()
        + check_band_normalization(nodes, weights)
        + check_switching(nodes, weights)
        + check_early_selection()
    )
    print(f"{cases} cases passed (sidebands, smooth switching, and energy-bin coherence).")
    print("At g/J=0.5, the blue rate from sharp atom-only jumps is gamma/9.")


if __name__ == "__main__":
    main()
