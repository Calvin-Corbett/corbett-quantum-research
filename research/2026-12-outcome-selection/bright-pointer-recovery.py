"""Read two bright optical entanglement tests and verify a vacuum-reference diagnostic."""

import argparse
from pathlib import Path

import fitz
import numpy as np


def centre(rectangle):
    return (rectangle.x0 + rectangle.x1) / 2, (rectangle.y0 + rectangle.y1) / 2


def read_bruno(pdf):
    counts = {(1.0, 0.0, 0.0): [], (1.0, 0.0, 1.0): [], (0.0, 0.0, 1.0): []}
    fringes = []
    with fitz.open(pdf) as document:
        for path in document[6].get_drawings():
            box = path["rect"]
            if path["type"] != "f" or len(path["items"]) != 4 or not 1.45 < box.width < 2.0:
                continue
            x, y = centre(box)
            colour = path["fill"]
            if colour == (1.0, 0.0, 0.0) and 69 < y < 160:
                photons = 600 * (x - 121.685) / (250.143 - 121.685)
                visibility = 1 - 0.4 * (y - 69.002) / (160.731 - 69.002)
                fringes.append((photons, visibility))
            elif colour in counts and 202.682 < y < 294.411 and abs(x - 136.216) > 0.02:
                photons = 600 * (x - 116.588) / (228.659 - 116.588)
                scaled_y = (294.411 - y) / (294.411 - 202.682)
                value = 0.00025 * scaled_y if colour == (0.0, 0.0, 1.0) else 0.012 + 0.016 * scaled_y
                counts[colour].append((photons, value))
    series = np.array([sorted(fringes), *[sorted(points) for points in counts.values()]])
    if series.shape != (4, 11, 2):
        raise ValueError("Expected four eleven-setting series in Bruno et al., Fig. 4")
    np.testing.assert_allclose(series[:, :, 0] - series[0, :, 0], 0, atol=0.2)
    photons = series[0, :, 0]
    visibility, p10, p01, p11 = series[:, :, 1]
    interference = visibility * (p10 + p01)
    vacuum_upper = 1 - p10 - p01 - p11
    concurrence_witness = interference - 2 * np.sqrt(vacuum_upper * p11)
    print("Bruno: photons    visibility    p10        p01        p11        2|x|        C witness")
    for row in zip(photons, visibility, p10, p01, p11, interference, concurrence_witness):
        print(" ".join(f"{value:10.6f}" for value in row))
    slope10 = np.polyfit(photons, p10, 1)[0]
    slope11 = np.polyfit(photons, p11, 1)[0]
    predicted_ratio = (p01[0] - 3 * p11[0]) / (vacuum_upper[0] - 3 * p10[0])
    print(f"Observed coincidence/single-count slope ratio {slope11 / slope10:.5f}. "
          f"First-order residual-displacement prediction {predicted_ratio:.5f}.")


def read_lvovsky(pdf):
    points = []
    with fitz.open(pdf) as document:
        for path in document[6].get_drawings():
            x, y = centre(path["rect"])
            if path["type"] == "f" and len(path["items"]) > 900 and 322 < x < 464 and 110 < y < 195:
                transmission = (x - 327.522) / (455.334 - 327.522)
                concurrence = 0.5 * (189.9185 - y) / (189.9185 - 114.1645)
                points.append((transmission, concurrence))
    if len(points) != 4:
        raise ValueError("Expected four attenuation markers in Lvovsky et al., Fig. 3b")
    points.sort()
    print("Lvovsky: transmission, recovered concurrence")
    for transmission, concurrence in points:
        print(f"{transmission:.4f} {concurrence:.4f}")
    no_added_attenuation = points[-1][1]
    print(f"Cap on separable contribution with no projection normalization credit: "
          f"{1 - 0.988 * no_added_attenuation:.4f}.")


def check_reference_calibration():
    rng = np.random.default_rng(6600515)
    for _ in range(500):
        weights = rng.dirichlet(np.ones(24))
        beta = rng.uniform(5, 300)
        theta = rng.normal(0, 0.7 / beta, len(weights))
        phase = np.exp(1j * theta)
        z = beta * (phase - 1)
        intensity = abs(z) ** 2
        p0 = weights @ np.exp(-intensity)
        p1 = weights @ (intensity * np.exp(-intensity))
        p2 = weights @ (intensity**2 * np.exp(-intensity) / 2)

        q00, q01, q10, q11 = rng.dirichlet(np.ones(4))
        coherence = np.sqrt(q01 * q10) * rng.uniform()
        source = np.diag([q00, q01, q10, q11])
        source[2, 1] = source[1, 2] = coherence
        for rotate_photon in (False, True):
            recovered = np.zeros((4, 4), dtype=complex)
            quantum_phase = phase if rotate_photon else np.ones_like(phase)
            for w, zz, angle, u in zip(weights, z, quantum_phase, intensity):
                reduced_displacement = np.exp(-u / 2) * np.array([[1, -zz.conjugate() * angle],
                                                                   [zz, (1 - u) * angle]])
                local = np.kron(np.eye(2), reduced_displacement)
                recovered += w * local @ source @ local.conj().T
            retained_one = p0 - 2 * p1 + 2 * p2
            diagonal = [q00 * p0 + q01 * p1, q00 * p1 + q01 * retained_one,
                        q10 * p0 + q11 * p1, q10 * p1 + q11 * retained_one]
            np.testing.assert_allclose(recovered.diagonal(), diagonal, atol=1e-12)
            predicted = p0 - p1
            if rotate_photon:
                predicted -= (p1 - 2 * p2) / (2 * beta**2)
            np.testing.assert_allclose(recovered[2, 1].real, coherence * predicted, atol=1e-12)
    print("500 synthetic phase distributions checked both with and without photon rotation.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bruno_pdf", type=Path, help="Bruno et al. arXiv:1212.3710 PDF")
    parser.add_argument("lvovsky_pdf", type=Path, help="Lvovsky et al. arXiv:1212.3713 PDF")
    arguments = parser.parse_args()
    read_bruno(arguments.bruno_pdf)
    read_lvovsky(arguments.lvovsky_pdf)
    check_reference_calibration()
