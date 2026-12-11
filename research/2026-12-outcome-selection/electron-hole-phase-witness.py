"""Digitize the electrical-current phase witness and verify two charge-sector bounds."""

import argparse
from pathlib import Path

import numpy as np


def coherent_mass(hole_population, coherence):
    smaller = min(hole_population, 1 - hole_population)
    if coherence <= smaller:
        return 2 * coherence
    if coherence**2 > hole_population * (1 - hole_population) + 1e-12:
        raise ValueError("Coherence and hole population are incompatible")
    return smaller + coherence**2 / smaller


def digitize(path):
    import fitz

    with fitz.open(path) as document:
        page = next(page for page in document if "T=100 mK" in page.get_text())
        marks = {
            "electron": (1.0, 0.063, 0.063),
            "hole": (0.063, 1.0, 0.063),
            "electron-hole": (0.063, 0.063, 1.0),
        }
        drawings = page.get_drawings()
        grid = sorted(d["rect"].y0 for d in drawings if d["type"] == "s"
                      and 244 < d["rect"].x0 < 245 and 131 < d["rect"].width < 132
                      and d["rect"].height == 0 and 340 < d["rect"].y0 < 453)
        assert len(grid) == 8 and np.allclose(np.diff(grid), np.mean(np.diff(grid)), atol=0.02)
        zero = grid[-1]
        scale = (grid[-1] - grid[-7]) / 0.3
        for temperature, xmin, xmax in ((60, 244, 377), (100, 385, 518)):
            values = {}
            for label, color in marks.items():
                markers = [d["rect"] for d in drawings if d["type"] == "fs"
                           and d["color"] is not None and np.allclose(color, d["color"], atol=0.002)
                           and len(d["items"]) == 4 and all(item[0] == "c" for item in d["items"])
                           and xmin < d["rect"].x0 < xmax and 349 < d["rect"].y0 < 449]
                if len(markers) != 5:
                    raise ValueError(f"Expected five {label} markers at {temperature} mK")
                values[label] = np.array([
                    (zero - (r.y0 + r.y1) / 2) / scale for r in sorted(markers, key=lambda r: r.x0)
                ])
            hole = values["hole"][2]
            coherence = values["electron-hole"]
            print(f"{temperature} mK: n_e={values['electron'][2]:.5f}, n_h={hole:.5f}, "
                  f"|g_eh|={np.around(coherence, 5).tolist()}")
            for label, terms in (("central", coherence[2:3]), ("two largest", coherence[1:3]),
                                 ("all five", coherence)):
                norm = np.linalg.norm(terms)
                print(f"  {label}: norm={norm:.5f}, coherent mass >= {coherent_mass(hole, norm):.5f}")


def verify():
    rng = np.random.default_rng(1239)
    spin_x = np.array([[0, 1], [1, 0]])
    spin_y = np.array([[0, -1j], [1j, 0]])
    code_x = np.array([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    readout = np.kron(spin_x + 1j * spin_y, code_x)
    for _ in range(128):
        hole = rng.uniform(0.002, 0.998)
        coherence = rng.uniform(0, np.sqrt(hole * (1 - hole)))
        a = min(1 - hole, max(coherence, coherence**2 / hole))
        b = coherence**2 / a
        phase = rng.uniform(-np.pi, np.pi)
        amplitude = coherence * np.exp(1j * phase)
        residual = np.array([[a, amplitude], [amplitude.conjugate(), b]])
        declared = np.diag([1 - hole - a, hole - b])
        assert np.linalg.eigvalsh(residual).min() >= -1e-12
        assert np.linalg.eigvalsh(declared).min() >= -1e-12
        assert np.isclose(residual.trace(), coherent_mass(hole, coherence))
        assert np.isclose((residual + declared).trace(), 1)

        branch = rng.normal(size=2) + 1j * rng.normal(size=2)
        branch /= np.linalg.norm(branch)
        amplitudes = np.array([1, 0, 0, 0, *branch]) / np.sqrt(2)
        angle = rng.uniform(0.05, 1.5)
        outcomes = []
        for phi in (phase, phase + np.pi):
            rotation = np.eye(3, dtype=complex)
            rotation[1:, 1:] = np.array([
                [np.cos(angle), -1j * np.exp(-1j * phi) * np.sin(angle)],
                [-1j * np.exp(1j * phi) * np.sin(angle), np.cos(angle)],
            ])
            result = np.kron(np.eye(2), rotation) @ amplitudes
            outcomes.append(result.conj() @ readout @ result)
        transferred = 1j * np.exp(1j * phase) * (outcomes[0] - outcomes[1]) / (2 * np.sin(angle))
        assert np.isclose(transferred, branch[1])
    print("Verified 128 tight population constraints and 128 phase-reversed charge decoders")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?")
    args = parser.parse_args()
    verify()
    if args.pdf:
        digitize(args.pdf)


if __name__ == "__main__":
    main()
