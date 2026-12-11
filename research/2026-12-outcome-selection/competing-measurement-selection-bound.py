"""Fit a published detector correlator and verify bounds on a common hidden selection rate."""

import argparse
from pathlib import Path

import fitz
import numpy as np
from scipy.optimize import least_squares


def anticorrelator_points(path):
    with fitz.open(path) as document:
        page = document[3]
        image, = page.get_images()
        pixmap = fitz.Pixmap(document, image[0])
        rgb = np.frombuffer(pixmap.samples, dtype=np.uint8).reshape(pixmap.height, pixmap.width, 3)
    if rgb.shape != (916, 1920, 3):
        raise ValueError("Expected the native Fig. 3 image from the arXiv PDF")
    red, green, blue = np.moveaxis(rgb, 2, 0)
    curve = (blue > 150) & (red < 90) & (green < 110)
    samples = []
    for x in range(251, 1735):
        signal_rows = np.flatnonzero(curve[:, x])
        if signal_rows.size:
            # Native pixel positions of the tau=0 and 3 and signal=0 and 0.1 ticks.
            lag = (x - 249.5) * 3 / (1525 - 249.5)
            signal = (778.5 - np.median(signal_rows)) * 0.1 / (778.5 - 68.5)
            samples.append((lag, signal))
    return np.array(samples).T


def fit_rotation(path, dephasing, background_decay, angle):
    time, signal = anticorrelator_points(path)
    print(f"Read {len(time)} figure columns, which are not independent observations.")
    fixed_decay = dephasing + background_decay

    def prediction(omega, decay, lag):
        split = np.sqrt(complex((dephasing * np.cos(angle))**2 - omega**2))
        oscillation = lag if abs(split) < 1e-12 else (np.sinh(split * lag) / split).real
        return 2 * omega * np.sin(angle) * np.exp(-decay * lag) * oscillation

    for left, right in ((0.05, 3.45), (0.2, 3.45), (0.3, 3.0), (0.5, 2.8)):
        use = (time >= left) & (time <= right)
        lag, points = time[use], signal[use]
        fixed = least_squares(lambda q: prediction(q[0], fixed_decay, lag) - points, [0.075])
        floated = least_squares(lambda q: prediction(q[0], q[1], lag) - points, [0.075, fixed_decay])
        assert fixed.success and floated.success
        print(f"{left:.2f} to {right:.2f} us: "
              f"fixed {fixed.x[0] * 1000 / (2 * np.pi):.3f} kHz, "
              f"joint {floated.x[0] * 1000 / (2 * np.pi):.3f} kHz, "
              f"joint decay {floated.x[1]:.4f} /us")


def unobserved_budget(dephasing, background_decay, angle):
    z_det = np.array([0, 0, 1])
    phi_det = np.array([np.sin(angle), 0, np.cos(angle)])
    # These efficiencies and rates are reported calibration values. The
    # residual K is a compatibility budget and reserves all unobserved noise.
    efficiency_z, efficiency_phi = 0.49, 0.41
    output = dephasing * ((1 - efficiency_z) * np.outer(z_det, z_det)
                         + (1 - efficiency_phi) * np.outer(phi_det, phi_det))
    background_s = np.array([background_decay, 1 / 30, background_decay])
    background_k = np.diag(background_s.sum() / 2 - background_s)
    budget = output + background_k
    yy = budget[1, 1]
    print(f"One plane: total budget {np.trace(budget):.6f} /us and normal budget {yy:.6f} /us.")
    print(f"Three orthogonal planes with the same normal budget: {3 * yy:.6f} /us (design example).")
    print("Candidate rank-one caps with the full nominal residual budget:")
    for name, axis in (("first detector", z_det), ("second detector", phi_det), ("plane normal", [0, 1, 0])):
        ceiling = 1 / (axis @ np.linalg.solve(budget, axis))
        print(f"{name}: {ceiling:.6f} /us")


def verify_bounds():
    rng = np.random.default_rng(1224041)
    for _ in range(500):
        factors = rng.normal(size=(3, 3))
        common = factors @ factors.T
        full = np.eye(3) + common
        axis = rng.normal(size=3)
        axis /= np.linalg.norm(axis)
        cap = 1 / (axis @ np.linalg.solve(full, axis))
        assert np.linalg.eigvalsh(full - (cap - 1e-8) * np.outer(axis, axis)).min() >= -1e-10
        assert np.linalg.eigvalsh(full - (cap + 1e-8) * np.outer(axis, axis)).min() < 0

        # Each row is a physical probe in a setting with its own ordinary
        # background. Conditioning on a calibrated rotation yields a frame.
        frame = np.zeros((3, 3))
        aggregate = 0
        for _ in range(3):
            unitary, _ = np.linalg.qr(rng.normal(size=(3, 3)))
            assert np.allclose(unitary.T @ unitary, np.eye(3))
            normal = unitary[:, 0]
            ordinary = rng.uniform(0, 5) * (np.eye(3) - np.outer(normal, normal))
            frame += np.outer(normal, normal)
            aggregate += normal @ (common + ordinary) @ normal
        assert np.linalg.eigvalsh(frame).min() * np.trace(common) <= aggregate + 1e-10
    print("Verified rank-one caps and common-rate frame bounds in 500 synthetic calibrations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("atalaya_pdf", type=Path, help="Atalaya et al. arXiv:1702.08077 PDF")
    arguments = parser.parse_args()
    gamma = 1 / 1.3
    background = (1 / 60 + 1 / 30) / 2
    phi = np.pi / 2 + 0.036
    fit_rotation(arguments.atalaya_pdf, gamma, background, phi)
    unobserved_budget(gamma, background, phi)
    verify_bounds()
