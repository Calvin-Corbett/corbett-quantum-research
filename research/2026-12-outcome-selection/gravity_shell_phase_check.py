"""Replay the measured gravity phase and verify the shell comparison.

Usage: python gravity_shell_phase_check.py PATH_TO_OVERSTREET_PDF
PDF: https://par.nsf.gov/servlets/purl/10340035N
"""

import argparse
import math
from pathlib import Path

import fitz
import numpy as np


G = 6.67430e-11
HBAR = 1.054571817e-34
RUBIDIUM_MASS = 86.909180531 * 1.66053906892e-27


def read_measured_phase(pdf):
    with fitz.open(pdf) as document:
        drawings = document[1].get_drawings()
    dark = (0.1369954944, 0.1219958812, 0.1249866486)
    # Figure 2C, with axis ticks at x=0 and 0.1 m, and y=0 and -0.1 rad.
    x_zero, x_tenth = 346.6940002, 385.7139893
    y_zero, y_minus_tenth = 642.4639893, 669.5949707
    phase_scale = 0.1 / (y_minus_tenth - y_zero)
    points = []
    for drawing in drawings:
        box = drawing["rect"]
        if drawing["type"] != "fs" or not (235 < box.x0 < 385 and 627 < box.y0 < 698):
            continue
        if not np.allclose(drawing["fill"], dark) or len(drawing["items"]) != 8:
            continue
        x_center = (box.x0 + box.x1) / 2
        y_center = (box.y0 + box.y1) / 2
        caps = {round((d["rect"].y0 + d["rect"].y1) / 2, 3) for d in drawings
                if d["type"] in ("s", "f") and d["rect"].height < 0.6
                and 2.4 < d["rect"].width < 3.1
                and abs((d["rect"].x0 + d["rect"].x1) / 2 - x_center) < 0.02
                and abs(d["rect"].y0 - y_center) < 15}
        assert len(caps) == 2
        position = (x_center - x_zero) * 0.1 / (x_tenth - x_zero)
        phase = (y_zero - y_center) * phase_scale
        error = (max(caps) - min(caps)) * phase_scale / 2
        points.append((position, phase, error))
    points.sort()
    assert len(points) == 6
    selected = np.array(points[-2:])
    assert np.allclose(selected[:, 0], [0.04, 0.09], atol=0.004)
    assert np.allclose(selected[:, 1:], [[-0.125, 0.024], [-0.182, 0.028]], atol=0.001)
    for position, phase, error in selected:
        print(f"Fig. 2C, R_x={100 * position:.2f} cm: {1000 * phase:.1f} +/- {1000 * error:.1f} mrad")


def enclosed_uniform_layers(radii, masses, inner, outer):
    radius_cubed = np.clip(radii[:, None]**3, inner**3, outer**3)
    return (radius_cubed - inner**3) / (outer**3 - inner**3) @ masses


def check_radial_formula():
    # Random finite-thickness shell pairs in dimensionless units. Compare the
    # enclosed-mass integral with the independently integrated pair kernel.
    rng = np.random.default_rng(7841)
    for _ in range(100):
        edges = np.sort(rng.uniform(0.7, 2.6, size=4))
        inner = edges[::2]
        outer = edges[1::2]
        masses = np.array([1.0, -1.0])
        radii = np.unique(np.concatenate([np.linspace(lo, hi, 4001) for lo, hi in zip(edges[:-1], edges[1:])]))
        enclosed = enclosed_uniform_layers(radii, masses, inner, outer)
        norm = np.trapezoid(enclosed**2 / radii**2, radii)
        potential_integral = np.trapezoid(enclosed / radii**2, radii)
        potential_direct = np.sum(masses * 1.5 * (outer**2 - inner**2) / (outer**3 - inner**3))
        assert np.isclose(potential_integral, potential_direct, rtol=1e-5)
        # Check the norm again as int delta_m(r) int dm(s)/max(r,s).
        inside_mass = enclosed_uniform_layers(radii, masses, inner, outer)
        shell_term = np.zeros_like(radii)
        for mass, lo, hi in zip(masses, inner, outer):
            shell_term += mass * 1.5 * (hi**2 - np.clip(radii, lo, hi)**2) / (hi**3 - lo**3)
        potential = inside_mass / radii + shell_term
        direct_norm = 0.0
        for mass, lo, hi in zip(masses, inner, outer):
            local_bins = (radii >= lo) & (radii <= hi)
            direct_norm += np.trapezoid(mass * 3 * radii[local_bins]**2 * potential[local_bins]
                                        / (hi**3 - lo**3), radii[local_bins])
        assert np.isclose(norm, direct_norm, rtol=1e-5)
        assert norm >= potential_integral**2 / (1 / edges[0] - 1 / edges[-1]) - 1e-12


def check_phase_and_record():
    mass, inner, outer = 10.0, 0.1, 0.2
    potential_step = G * mass * (1 / inner - 1 / outer)
    phase_rate = RUBIDIUM_MASS * potential_step / HBAR
    density_term = mass**2 * (1 / inner - 1 / outer)
    collapse_rate = G * density_term / (2 * HBAR)
    assert np.isclose(collapse_rate / phase_rate, mass / (2 * RUBIDIUM_MASS))
    hold = 0.25
    phase = phase_rate * hold
    acceleration_allowance = 0.1 * potential_step / 0.30
    print(f"Shell phase rate={phase_rate:.6f} rad/s; phase at 0.25 s={phase:.6f} rad")
    print(f"10% uniform-acceleration allowance={acceleration_allowance:.5g} m/s^2")
    print(f"DP rate={collapse_rate:.6g} /s; exponent per radian={collapse_rate / phase_rate:.6g}")

    # Equal and unequal mixtures of logged source phases. Phase correction
    # restores coherent paths. The same corrections preserve a projected mixture.
    generator = np.random.default_rng(838)
    for _ in range(500):
        probability = generator.uniform()
        phase = generator.uniform(-4 * math.pi, 4 * math.pi)
        initial = np.full((2, 2), 0.5, dtype=complex)
        diagonal = np.diag(initial.diagonal())
        update = np.diag([1, np.exp(1j * phase)])
        averaged = probability * initial + (1 - probability) * update @ initial @ update.conj().T
        assert np.isclose(2 * abs(averaged[0, 1]), abs(probability + (1 - probability) * np.exp(-1j * phase)))
        corrected = update.conj().T @ (update @ initial @ update.conj().T) @ update
        assert np.allclose(corrected, initial)
        assert np.allclose(update @ diagonal @ update.conj().T, diagonal)
        # Pure quantum shell control. Schmidt coefficients fix negativity.
        amplitudes = np.array([[1, 1], [1, np.exp(1j * phase)]]) / 2
        schmidt = np.linalg.svd(amplitudes, compute_uv=False)
        assert np.isclose(np.prod(schmidt), abs(math.sin(phase / 2)) / 2)


def check_correlated_dephasing():
    rng = np.random.default_rng(443)
    configurations = np.array([[0, 0], [0, 1], [1, 0], [1, 1]])
    differences = configurations[:, None] - configurations
    for _ in range(100):
        shell_norm, cross_magnitude, duration, phase = rng.uniform(0.1, 3, 4)
        cross = rng.choice([-1, 1]) * cross_magnitude
        atom_norm = cross**2 / shell_norm + rng.uniform(0, 2)
        kernel = np.array([[shell_norm, cross], [cross, atom_norm]])
        rates = np.einsum("ija,ab,ijb->ij", differences, kernel, differences)
        amplitudes = np.array([1, 1, 1, np.exp(1j * phase)]) / 2
        density = np.outer(amplitudes, amplitudes.conj()) * np.exp(-duration * rates)
        transposed = density.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
        negativity = np.maximum(0, -np.linalg.eigvalsh(transposed)).sum()
        minimum = max(0, shell_norm - 2 * abs(cross))
        assert negativity <= math.exp(-minimum * duration) / math.sqrt(2) + 1e-12


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source_pdf", type=Path)
    read_measured_phase(parser.parse_args().source_pdf)
    check_radial_formula()
    check_phase_and_record()
    check_correlated_dephasing()
    print("Verified 100 radial mass profiles, 500 phase-record examples and 100 correlated dephasing cases.")


if __name__ == "__main__":
    main()
