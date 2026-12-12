"""Reproduce the two-mass acceleration scale of two Poisson flash instruments."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.constants import G, hbar, m_p
from scipy.integrate import quad
from scipy.special import ndtr
from scipy.stats import norm


PDF_SHA256 = "50900c8a0dddc51ae62f11b64995f51bcfe42bda4a5b839fd29e8527d0e1cf06"


def calibrations(pdf):
    with fitz.open(stream=pdf, filetype="pdf") as document:
        geometry = document[2].get_text()
        noise = document[3].get_text()
    mass = re.search(r"M ¼ ð([\d.]+) \x02 [\d.]+Þ kg", geometry)
    side = re.search(r"size ð([\d.]+) \x02\s+[\d.]+Þ mm", geometry)
    separation = re.search(r"L ¼ ð([\d.]+) \x02\s+[\d.]+Þ mm", geometry)
    white = re.search(r"ð(1\.74) \x02 (0\.05)Þ fm", noise)
    if None in (mass, side, separation, white):
        raise ValueError("missing published instrument geometry or white-level fit")
    mass_kg = float(mass[1])
    side_m, separation_m = 1e-3 * float(side[1]), 1e-3 * float(separation[1])
    return mass_kg, side_m, separation_m, float(white[1]) * 1e-15, float(white[2]) * 1e-15


def rectangle_primitive(c, y, z):
    r = np.sqrt(c**2 + y**2 + z**2)
    return (y * np.arcsinh(z / np.hypot(y, c))
            + z * np.arcsinh(y / np.hypot(z, c))
            - c * np.arctan(y * z / (c * r)))


def square_integral(c, y, z):
    c = np.maximum(abs(c), 1e-150)
    return (rectangle_primitive(c, y + .5, z + .5) - rectangle_primitive(c, y - .5, z + .5)
            - rectangle_primitive(c, y + .5, z - .5) + rectangle_primitive(c, y - .5, z - .5))


def field_kernel(x, y, z):
    """Mean axial inverse-square impulse for a unit cube centered at zero."""
    return square_integral(x - .5, y, z) - square_integral(x + .5, y, z)


def feedback_geometry(order, separation_per_side):
    node, weight = leggauss(order)
    x, y, z = np.meshgrid(node / 2, node / 2, node / 2, indexing="ij", sparse=True)
    w = weight[:, None, None] * weight[None, :, None] * weight[None, None, :] / 8
    own = field_kernel(x, y, z)
    other = field_kernel(x - separation_per_side, y, z)
    difference = other - own
    return (float(np.sum(w * difference**2)), float(np.sum(w * own**2)),
            float(np.sum(w * other**2)), float(np.sum(w * other)), float(np.sum(w * difference**4)))


def check_feedback(separation_per_side):
    for x, y, z in ((.27, .2, -.1), (-.4, -.2, .18), (-separation_per_side, .1, .3)):
        def outer(u):
            def inner(v):
                axial = (y - u)**2 + (z - v)**2
                return 1 / np.sqrt((x - .5)**2 + axial) - 1 / np.sqrt((x + .5)**2 + axial)
            return quad(inner, -.5, .5, epsabs=1e-10)[0]
        numeric = quad(outer, -.5, .5, epsabs=1e-10)[0]
        np.testing.assert_allclose(field_kernel(x, y, z), numeric, atol=1e-11)
    mid = feedback_geometry(24, separation_per_side)
    fine = feedback_geometry(48, separation_per_side)
    np.testing.assert_allclose(mid, fine, rtol=3e-5)
    return fine


def gaussian_face_information():
    def integrand(s):
        return norm.pdf(s)**2 / ndtr(-s)
    return quad(integrand, -12, 12, epsabs=1e-11)[0]


def cube_face_integral(cube_to_smear):
    def integrand(s):
        return (norm.pdf(s) - norm.pdf(s + cube_to_smear))**2 / (ndtr(-s) - ndtr(-s - cube_to_smear))
    edge = min(cube_to_smear / 2, 12)
    return 2 * quad(integrand, -edge, 12, epsabs=1e-11)[0]


def allowed_rates(amplitude_A, phase_B, ceiling_psd):
    root = np.sqrt(ceiling_psd**2 - 4 * amplitude_A * phase_B)
    return 2 * phase_B / (ceiling_psd + root), (ceiling_psd + root) / (2 * amplitude_A)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    if hashlib.sha256(pdf).hexdigest() != PDF_SHA256:
        parser.error("use the linked Imperial College repository copy of the published PDF")
    mass, side, separation, asd, error = calibrations(pdf)
    print(f"Published: mass={mass:.3f} kg, side={side:.6f} m, separation={separation:.5f} m,"
          f" white ASD={asd * 1e15:.2f} +/- {error * 1e15:.2f} fm/s^2/sqrt(Hz).")
    both, own, remote, mean_remote, fourth = check_feedback(separation / side)
    beta_full = 4 * G**2 * m_p * mass * both / side**4
    beta_mutual = 4 * G**2 * m_p * mass * remote / side**4
    print(f"Cube integrals: both={both:.9f}, own={own:.9f}, remote={remote:.9g}, remote mean={mean_remote:.9f}.")
    print(f"Feedback PSD coefficients: full={beta_full:.8e}, omitting self kicks={beta_mutual:.8e}.")

    smear = 1e-7
    face = gaussian_face_information()
    exact_integral = cube_face_integral(side / smear)
    np.testing.assert_allclose(exact_integral, 2 * face, rtol=1e-12)
    alpha_summed = hbar**2 * exact_integral / (m_p * mass * side * smear)
    alpha_tagged = hbar**2 / (m_p * mass * smear**2)
    ceiling = (asd + 2 * error)**2
    print(f"Gaussian face integral C={face:.9f}; tagged/summed localization ratio={alpha_tagged / alpha_summed:.5f}.")
    for name, alpha in (("summed density", alpha_summed), ("origin tagged", alpha_tagged)):
        low, high = allowed_rates(alpha, beta_full, ceiling)
        minimum_rate = np.sqrt(beta_full / alpha)
        noise_floor = np.sqrt(2 * np.sqrt(alpha * beta_full))
        print(f"{name}: A={alpha:.8e}, rate interval=[{low:.8e}, {high:.8e}] 1/s,"
              f" floor={noise_floor:.8e} at gamma={minimum_rate:.8e} 1/s.")
        for bound in (low, high):
            np.testing.assert_allclose((alpha * bound + beta_full / bound) / ceiling, 1, rtol=1e-13)
        rate_at_lower = 2 * mass * low / m_p
        kurtosis = fourth / (rate_at_lower * both**2)
        print(f"  At lower rate: {rate_at_lower:.4e} flashes/s across the two masses;"
              f" ideal one-second impulse excess kurtosis={kurtosis:.4e}.")
    lower_no_self, _ = allowed_rates(alpha_summed, beta_mutual, ceiling)
    print(f"Using mutual kicks alone changes the lower rate to {lower_no_self:.8e} 1/s.")


if __name__ == "__main__":
    main()
