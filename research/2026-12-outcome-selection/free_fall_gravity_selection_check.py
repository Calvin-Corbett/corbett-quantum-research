"""Verify the free-fall contrast and Diósi–Penrose one-body budget."""

import argparse
from hashlib import sha256
from io import BytesIO
from math import erf, log, pi, sqrt
from pathlib import Path

import fitz
import numpy as np
from PIL import Image
from scipy.integrate import quad


PAPER_HASH = "510d94cb77da1e1e1f1538b1b6a51d78a0bcb6ee5ecae4fa857e1f51d64962b3"
RUBIDIUM_MASS = 86.909180531 * 1.66053906660e-27
NEWTON_CONSTANT = 6.67430e-11
HBAR = 1.054571817e-34
EARTH_ACCELERATION = 9.81
SMEARING_RADIUS = 4.5e-10


def check_figure(path):
    assert sha256(path.read_bytes()).hexdigest() == PAPER_HASH
    with fitz.open(path) as paper:
        images = paper[4].get_images()
        assert len(images) == 1
        figure = paper.extract_image(images[0][0])["image"]
    with Image.open(BytesIO(figure)) as plot:
        assert plot.size == (3011, 1690)
        red, green, blue = np.asarray(plot.convert("RGB"), dtype=np.int16).transpose(2, 0, 1)
    red_envelope = (red > 165) & (red - green > 95) & (red - blue > 95) & (green < 139)
    # Tick centers at 0.50 and 2.00 ms and at 90% and 10% population.
    early_tick, late_tick = 491, 2446
    population_scale = 0.8 / (1047 - 30)
    for duration, windows, expected in (
        (0.50, ((27, 55), (1028, 1046)), 0.794),
        (2.00, ((365, 398), (658, 697)), 0.227),
    ):
        column = round(early_tick + (late_tick - early_tick) * (duration - 0.50) / 1.50)
        rows = []
        for limit_a, limit_b in windows:
            selected, _ = np.where(red_envelope[limit_a:limit_b, column - 12:column + 13])
            assert selected.size > 5
            rows.append(limit_a + np.median(selected))
        visibility = (rows[1] - rows[0]) * population_scale
        np.testing.assert_allclose(visibility, expected, atol=0.003)
        print(f"Fig. 2A at {duration:.2f} ms: envelope separation {visibility:.3f}")


def check_phase_budget():
    def cubic_with_kicks(duration):
        half = duration / 2
        kick, delay = 80e-6, 71e-6
        prefactor = RUBIDIUM_MASS * EARTH_ACCELERATION**2 / (3 * HBAR)
        return prefactor * (half**3 + half**2 * kick + half * (kick**2 + kick * delay)
                            - delay * (kick + delay)**2)

    phase_interval = cubic_with_kicks(0.002) - cubic_with_kicks(0.0005)
    allowance = -log(0.2) / phase_interval
    np.testing.assert_allclose(phase_interval, 46.90, atol=0.02)
    np.testing.assert_allclose(allowance, 0.0343, atol=1e-4)
    print(f"Phase-clock comparison: {phase_interval:.2f} rad, hazard limit {allowance:.4f} per rad")


def relative_rate(separation_in_half_gaussian_units):
    z = separation_in_half_gaussian_units
    if abs(z) < 1e-3:
        return z*z / 3 - z**4 / 10
    return 1 - sqrt(pi) * erf(z) / (2 * z)


def check_collapse_budget():
    for z in (0.0001, 0.05, 0.7, 3):
        integral, _ = quad(
            lambda k: 2 / sqrt(pi) * np.exp(-k*k) * (1 - np.sinc(2 * z * k / pi)),
            0,
            12,
            epsabs=1e-14,
        )
        np.testing.assert_allclose(relative_rate(z), integral, atol=1e-13)

    maximum_rate = NEWTON_CONSTANT * RUBIDIUM_MASS**2 / (sqrt(pi) * HBAR * SMEARING_RADIUS)
    duration = 2e-3

    def along_path(fraction):
        time = duration * fraction
        separation = EARTH_ACCELERATION * time * (duration - time) / 2
        return relative_rate(separation / (2 * SMEARING_RADIUS))

    path_factor, _ = quad(along_path, 0, 1, epsrel=1e-10)
    saturated_budget = maximum_rate * duration
    np.testing.assert_allclose(maximum_rate, 1.653e-17, atol=1e-20, rtol=0)
    assert 0.998 < path_factor < 1
    print(f"DP saturation rate {maximum_rate:.3e} per s")
    print(f"2 ms damping budget {saturated_budget:.3e}, ballistic {saturated_budget * path_factor:.3e}")


def check_number_sectors():
    # Two arms of the interferometer and a third occupied spectator mode.
    phase_factors = np.exp(1j * np.array([0.1, 1.3, 3.5]))
    for total in (1, 2, 4, 8):
        occupations = [
            (left, right, total - left - right)
            for left in range(total + 1)
            for right in range(total + 1 - left)
        ]
        index = {counts: cursor for cursor, counts in enumerate(occupations)}
        mass = np.diag(np.asarray(occupations) @ phase_factors)
        one_body = np.zeros_like(mass)
        for initial, (left, right, rest) in enumerate(occupations):
            if right:
                final = index[left + 1, right - 1, rest]
                one_body[final, initial] = sqrt((left + 1) * right)
        first = mass @ one_body - one_body @ mass
        second = mass.conjugate().T @ first - first @ mass.conjugate().T
        np.testing.assert_allclose(second, abs(phase_factors[0] - phase_factors[1])**2 * one_body)
    print("Checked the double commutator in four occupied atom-number sectors")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dlr_pdf", type=Path)
    args = parser.parse_args()
    check_figure(args.dlr_pdf)
    check_phase_budget()
    check_collapse_budget()
    check_number_sectors()
