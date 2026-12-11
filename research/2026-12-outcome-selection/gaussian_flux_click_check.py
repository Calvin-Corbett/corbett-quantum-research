"""Check the Gaussian flux obstruction and replay published backflow markers.

Usage: python gaussian_flux_click_check.py PATH_TO_ARXIV_PDF
PDF: https://arxiv.org/pdf/2501.09952
"""

import argparse
import math
from pathlib import Path

import fitz
import mpmath as mp
import numpy as np


def read_optical_markers(pdf_path):
    with fitz.open(pdf_path) as document:
        panel = [
            drawing for drawing in document[2].get_drawings()
            if 325 < drawing["rect"].x0 < 430 and 145 < drawing["rect"].y0 < 222
        ]
    zero_y = 183.6555938720703
    per_unit_y = (206.2335205078125 - 191.18109130859375) / 2
    x_origin = 331.1304931640625
    per_radian_x = (421.75787353515625 - x_origin) / 6
    marker_groups = [
        ("mode -1", (0.160784, 0.615686, 0.560784), 2, 0),
        ("mode -3", (0.117647, 0.564706, 1.0), 2, 0),
        ("superposition", (0.917647, 0.513726, 0.474510), 8, 39),
    ]
    for label, color, marker_size, expected_positive in marker_groups:
        positions = [
            (drawing["rect"].tl + drawing["rect"].br) / 2 for drawing in panel
            if drawing["type"] == "fs" and len(drawing["items"]) == marker_size
            and np.allclose(drawing["fill"], color)
        ]
        angle = np.array([(point.x - x_origin) / per_radian_x for point in positions])
        flow = np.array([(zero_y - point.y) / per_unit_y for point in positions])
        assert len(flow) == 176
        positive = np.count_nonzero(flow > 0)
        assert positive == expected_positive
        peak = np.argmax(flow)
        print(f"Optical {label}: {positive}/{len(flow)} positive plotted markers; "
              f"maximum {flow[peak]:.4f} at angle {angle[peak]:.4f} rad")


def check_three_modes():
    velocities = np.array([0.75, 1.0, 1.25])
    frequencies = velocities**2
    gate = 0.33
    attenuation = np.exp(-0.5 * gate**2 * (frequencies[:, None] - frequencies)**2)
    arithmetic_flux = 0.5 * (velocities[:, None] + velocities) * attenuation
    geometric_flux = np.sqrt(velocities[:, None] * velocities) * attenuation
    eigvals, eigvecs = np.linalg.eigh(arithmetic_flux)
    pairs = [(0, 1), (0, 2), (1, 2)]
    pair_minima = [np.linalg.eigvalsh(arithmetic_flux[np.ix_(pair, pair)])[0] for pair in pairs]
    assert min(pair_minima) > 9e-5
    assert -0.001465 < eigvals[0] < -0.001464
    witness = eigvecs[:, 0] * np.sign(eigvecs[0, 0])
    assert np.linalg.eigvalsh(geometric_flux)[0] > 0
    positive_rate = witness @ geometric_flux @ witness
    assert 0.001764 < positive_rate < 0.001765

    # Two ensembles of the same density matrix give different averages if
    # the instantaneous negative rate is clipped on each prepared pure state.
    minimum, maximum = eigvecs[:, 0], eigvecs[:, -1]
    direct_basis = np.vstack((minimum, maximum))
    rotated_basis = np.vstack((minimum + maximum, minimum - maximum)) / math.sqrt(2)
    density = direct_basis.T @ direct_basis / 2
    assert np.allclose(density, rotated_basis.T @ rotated_basis / 2)
    direct_rate = np.einsum("ki,ij,kj->k", direct_basis, arithmetic_flux, direct_basis)
    rotated_rate = np.einsum("ki,ij,kj->k", rotated_basis, arithmetic_flux, rotated_basis)
    clipping_discrepancy = np.maximum(direct_rate, 0).mean() - np.maximum(rotated_rate, 0).mean()
    assert np.isclose(clipping_discrepancy, -eigvals[0] / 2)

    hbar = 1.054571817e-34
    strontium_mass = 87.9056125 * 1.66053906892e-27
    recoil = hbar * (2 * math.pi / 689e-9) / strontium_mass
    center_frequency = strontium_mass * (8 * recoil)**2 / (2 * hbar)
    print(f"Three modes: pair minima={np.array(pair_minima)}, full minimum={eigvals[0]:.9f}")
    print(f"Witness amplitudes={witness}; geometric velocity rate={positive_rate:.9f}")
    print(f"Clipped equal-mixture difference={clipping_discrepancy:.9f}; Sr gate={gate / center_frequency * 1e9:.3f} ns rms")


def check_high_order_witness(sigma_text, order):
    # Taylor-coefficient functionals obtained from forward finite differences
    # in a positive-frequency band, after the diagonal Gaussian rescaling.
    with mp.workdps(30 + 14 * (order + 1)):
        sigma = mp.mpf(sigma_text)
        step = mp.mpf("0.000001")
        grid = [i * step for i in range(order + 2)]
        kernel = mp.matrix([
            [(mp.sqrt(1 + t) + mp.sqrt(1 + s)) / 2 * mp.exp(sigma**2 * t * s) for s in grid]
            for t in grid
        ])
        weights = mp.matrix(2, len(grid))
        for row, derivative in enumerate((order, order + 1)):
            for k in range(derivative + 1):
                weights[row, k] = (-1)**(derivative - k) * mp.binomial(derivative, k) / (
                    step**derivative * mp.factorial(derivative)
                )
        minor = weights * kernel * weights.T
        diagonal = sigma**(2 * order) / mp.factorial(order)
        expected = mp.matrix([[1, mp.mpf("0.25")], [mp.mpf("0.25"), sigma**2 / (order + 1)]])
        normalized = minor / diagonal
        assert mp.norm(normalized - expected) < mp.mpf("0.002")
        assert mp.det(normalized) < 0
        print(f"Gaussian width {sigma_text}: {len(grid)} modes within {(len(grid) - 1) * 1e-6:g} "
              f"of center frequency; scaled determinant={mp.nstr(mp.det(normalized), 7)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("optical_pdf", type=Path)
    read_optical_markers(parser.parse_args().optical_pdf)
    check_three_modes()
    for width, order in (("0.33", 1), ("0.5", 4), ("1.25", 25)):
        check_high_order_witness(width, order)


if __name__ == "__main__":
    main()
