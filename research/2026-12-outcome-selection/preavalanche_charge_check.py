"""Read the published delayed-gate plots and check the passive release model."""

import argparse
import hashlib
import io
import math
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from PIL import Image
import pymupdf


SOURCE = "https://arxiv.org/pdf/1208.4205v1"
SHA256 = "6674ec67429b4c9473fd3d3c0e380cbb96cd0a9ecaaab0b8c3e7cd92a40eca2c"


def read_pdf(path):
    if path is None:
        with urlopen(SOURCE, timeout=30) as response:
            data = response.read()
    else:
        data = path.read_bytes()
    if hashlib.sha256(data).hexdigest() != SHA256:
        raise ValueError("PDF does not match the calibrated version used for digitization")
    return pymupdf.open(stream=data, filetype="pdf")


def delay_points(page, fill_color):
    points = []
    for drawing in page.get_drawings():
        if drawing["type"] != "f" or drawing["fill"] != fill_color:
            continue
        if len(drawing["items"]) != 4:
            continue
        box = drawing["rect"]
        x, y = (box.x0 + box.x1) / 2, (box.y0 + box.y1) / 2
        if not (107 < x < 267.8 and 356.5 < y < 475.6):
            continue
        if 220 < x < 225 and 365 < y < 380:  # exclude the legend marker
            continue
        # Calibrate from the logarithmic major ticks in Fig. 5.
        delay_ns = 10 ** (1 + (x - 119.2656784) / 40.140891)
        counts_hz = 10 ** ((472.8440857 - y) / 28.7541885)
        points.append((delay_ns, counts_hz))
    return np.array(sorted(points))


def band_median(points, nominal_delay):
    low, high = nominal_delay * np.array([0.9, 1.1])
    return np.median(points[(points[:, 0] > low) & (points[:, 0] < high)], axis=0)


def effective_lifetime(first, last, baseline=0.0):
    first_t, first_rate = first
    last_t, last_rate = last
    return (last_t - first_t) / math.log((first_rate - baseline) / (last_rate - baseline))


def verify_temperature_scan(page):
    nominal_delays = np.array([100, 200, 400, 1000, 2000])
    warm_points = delay_points(page, (1.0, 0.0, 0.0))
    cold_points = delay_points(page, (0.0, 0.0, 0.0))
    warm = np.array([band_median(warm_points, t) for t in nominal_delays])
    cold = np.array([band_median(cold_points, t) for t in nominal_delays])
    np.testing.assert_allclose(warm[:, 1], [130.24, 30.84, 8.03, 1.53, 1.33], atol=0.03)
    np.testing.assert_allclose(cold[:, 1], [204.05, 113.02, 62.18, 26.40, 12.60], atol=0.03)
    early_max = effective_lifetime(cold[0], cold[1])
    # Any nonnegative constant residual must lie below the last measured rate.
    late_min = effective_lifetime(cold[2], cold[3], baseline=cold[4, 1])
    assert early_max < 170 and late_min > 465
    cold_hazard = cold.copy()
    cold_hazard[:, 1] = -np.log1p(-cold[:, 1] / 10_000)
    assert effective_lifetime(cold_hazard[0], cold_hazard[1]) < 170
    assert effective_lifetime(cold_hazard[2], cold_hazard[3], baseline=cold_hazard[4, 1]) > 465
    for nominal, w, c in zip(nominal_delays, warm, cold):
        print(f"{nominal:4d} ns: {w[1]:7.2f} Hz warm, {c[1]:7.2f} Hz cold")
    print(f"Cold effective lifetime: at most {early_max:.1f} ns early, at least {late_min:.1f} ns late")


def color_rate(rgb, delay, channel):
    # Fig. 4 is raster embedded in the PDF. Avoid the text and the gate inset.
    column = round(338 + (1683 - 338) * delay / 300)
    strip = rgb[515:960, column - 4:column + 5]
    signal = strip[:, :, channel]
    other = np.delete(strip, channel, axis=2)
    mask = (signal > 80) & np.all((signal[:, :, None] - other) > 50, axis=2)
    row = float(np.median(np.nonzero(mask)[0])) + 515
    return 10 ** ((744 - row) / 172.5)


def verify_power_scan(pdf):
    raster, = pdf[1].get_images()
    with Image.open(io.BytesIO(pdf.extract_image(raster[0])["image"])) as image:
        rgb = np.asarray(image.convert("RGB"), dtype=int)
    background_hz = 10 ** ((744 - 906.5) / 172.5)
    trials_hz = 10_000
    for delay, expected in ((70, [1.300e-6, 1.171e-6]), (120, [7.663e-7, 7.147e-7]),
                            (180, [4.678e-7, 5.445e-7]), (225, [3.816e-7, 4.086e-7])):
        rates = [color_rate(rgb, delay, channel) for channel in (2, 1)]
        hazards = [
            -math.log1p(-(rate - background_hz) / (trials_hz - background_hz)) / photons
            for rate, photons in zip(rates, (100, 1000))
        ]
        np.testing.assert_allclose(hazards, expected, rtol=0.02)
        print(f"{delay} ns: effective probabilities per photon {hazards[0]:.3g}, {hazards[1]:.3g}")


def verify_gate_relations():
    rates = np.array([0.027, 0.004, 0.0006])  # per ns, illustrative
    weights = np.array([0.001, 0.002, 0.001])

    def gate_mass(start, width):
        return np.sum(weights * np.exp(-rates * start) * (-np.expm1(-rates * width)))

    for start in (20, 50, 200, 2000):
        first, second = 20, 30
        assert math.isclose(
            gate_mass(start, first + second),
            gate_mass(start, first) + gate_mass(start + first, second),
        )
        before, mid, after = [gate_mass(start + step, first) for step in (0, 10, 20)]
        assert before > mid > after >= 0 and mid**2 <= before * after
        assert math.isclose(
            math.exp(-400 * (before + after)),
            math.exp(-400 * before) * math.exp(-400 * after),
        )
    # With at most one effective carrier the disjoint gates share a single release.
    first, second = 0.1, 0.08
    single_carrier_null = 1 - first - second
    independent_clock_null = (1 - first) * (1 - second)
    assert math.isclose(independent_clock_null - single_carrier_null, first * second)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path, nargs="?")
    args = parser.parse_args()
    with read_pdf(args.pdf) as pdf:
        verify_temperature_scan(pdf[2])
        verify_power_scan(pdf)
    verify_gate_relations()


if __name__ == "__main__":
    main()
