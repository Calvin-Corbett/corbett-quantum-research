"""Check the published electronic eraser traces and a phase-sensitive witness."""

import argparse
import hashlib
import io
import math
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from PIL import Image
import pymupdf


SOURCE = "https://arxiv.org/pdf/1309.2007v2"
SHA256 = "df2ba5bef460a16481af62212190de9503ca6508dcf208a4382fc193d618f95c"


def read_pdf(path):
    if path is None:
        with urlopen(SOURCE, timeout=30) as response:
            payload = response.read()
    else:
        payload = path.read_bytes()
    if hashlib.sha256(payload).hexdigest() != SHA256:
        raise ValueError("PDF does not match the source used to calibrate the plot")
    return pymupdf.open(stream=payload, filetype="pdf")


def verify_figure(pdf):
    # The third image strip on page 15 contains the curves in Fig. 4c and 4d.
    image_object = pdf[14].get_images()[2][0]
    assert image_object == 138
    with Image.open(io.BytesIO(pdf.extract_image(image_object)["image"])) as source:
        rgb = np.asarray(source.convert("RGB"), dtype=int)
    samples = []
    for x in range(425, 1101):
        if 437 <= x <= 444 or 473 <= x <= 479:  # omit the marked field lines
            continue
        visibility = np.flatnonzero(np.all(rgb[8:222, x, :] < 55, axis=-1))
        color = rgb[253:460, x, :]
        knowledge = np.flatnonzero((color[:, 0] - color[:, 1] > 90) & (color[:, 0] - color[:, 2] > 90))
        if len(visibility) == 0 or len(knowledge) == 0:
            continue
        field = (x - 341.5) / (1104.5 - 341.5) * 800
        curve_c = (224 - (np.median(visibility) + 8)) / 228 * 0.1
        curve_d = 0.1 + (466.5 - (np.median(knowledge) + 253)) / (466.5 - 283.3) * 0.2
        samples.append((field, curve_c, curve_d))
    samples = np.array(samples)
    for field, expected in ((103, [0.0833, 0.1791]), (140, [0.02555, 0.2523])):
        band = samples[np.abs(samples[:, 0] - field) < 8]
        visibility, knowledge = np.median(band[:, 1:], axis=0)
        np.testing.assert_allclose([visibility, knowledge], expected, atol=0.0015)
        print(f"Fig. 4 near {field} uT: cross-correlation visibility {visibility:.4f}, proxy K {knowledge:.4f}")


def verify_plane_ambiguity():
    x = np.array([[0, 1], [1, 0]])
    y = np.array([[0, -1j], [1j, 0]])
    z = np.diag([1, -1])
    identity = np.eye(2)
    plus = np.array([1, 1]) / math.sqrt(2)
    minus = np.array([1, -1]) / math.sqrt(2)
    both_plus, both_minus = np.kron(plus, plus), np.kron(minus, minus)

    for gamma in (0.0, math.pi / 12, math.pi / 6, math.pi):
        a, b = math.cos(gamma / 4), math.sin(gamma / 4)
        pure = a * both_plus + 1j * b * both_minus
        mixed = a**2 * np.outer(both_plus, both_plus) + b**2 * np.outer(both_minus, both_minus)
        for angle_s in np.linspace(0.0, 2 * math.pi, 8):
            for angle_d in np.linspace(0.0, 2 * math.pi, 7):
                observable_s = math.cos(angle_s) * x + math.sin(angle_s) * y
                observable_d = math.cos(angle_d) * x + math.sin(angle_d) * y
                for s in (-1, 1):
                    for d in (-1, 1):
                        effect = np.kron(identity + s * observable_s, identity + d * observable_d) / 4
                        np.testing.assert_allclose(np.vdot(pure, effect @ pure), np.trace(effect @ mixed), atol=1e-12)
        witness = np.kron(x, x) - np.kron(z, y)
        d = math.sin(gamma / 2)
        assert np.isclose(np.vdot(pure, witness @ pure), 1 + d)
        assert np.isclose(np.trace(witness @ mixed), 1)

        for v in (0.66, 0.88, 0.95, 1.0):
            pure_density = np.outer(pure, pure.conj())
            dephased = np.zeros((4, 4), dtype=complex)
            for outer in (identity, z):
                for inner in (identity, z):
                    weight = (1 + v if outer is identity else 1 - v) * (1 + v if inner is identity else 1 - v)
                    rotation = np.kron(outer, inner)
                    dephased += weight * (rotation @ pure_density @ rotation) / 4
            partial_transpose = dephased.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
            lowest = np.linalg.eigvalsh(partial_transpose)[0]
            assert (lowest < -1e-12) == (v > math.sqrt(1 + d**2) - d + 1e-12)
        print(f"Phase {gamma:.4f} rad: ideal witness {1+d:.4f}, equal-visibility raw threshold {1/math.sqrt(1+d):.4f}")


def verify_pairing():
    # Two devices can give identical integrated counts although the second
    # reports the matched partner one cycle late. The cyclic boundary here is exact.
    system = np.tile([1, 1, 0, 0], 13)
    coincident = system.copy()
    delayed = np.roll(system, 1)
    assert coincident.sum() == delayed.sum()
    covariance = lambda a, b: np.mean(a * b) - np.mean(a) * np.mean(b)
    assert covariance(system, coincident) == 0.25
    assert covariance(system, delayed) == 0
    assert covariance(system, np.roll(delayed, -1)) == 0.25


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?")
    args = parser.parse_args()
    with read_pdf(args.pdf) as pdf:
        verify_figure(pdf)
    verify_plane_ambiguity()
    verify_pairing()
    print("Verified the in-plane ambiguity, the added measurement and the count-pairing control.")


if __name__ == "__main__":
    main()
