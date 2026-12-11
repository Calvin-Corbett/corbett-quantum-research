"""Read measured thermal echo rates and test a bounded work-balance diagnostic."""

import argparse
from pathlib import Path

import numpy as np
from scipy.special import expit


def rate_markers(path):
    import fitz

    with fitz.open(path) as doc:
        page = doc[5]
        drawing = page.get_drawings()
        inset = fitz.Rect(193, 59, 287, 114)
        circles = [d for d in drawing if d["type"] == "fs" and len(d["items"]) == 8
                   and inset.contains(d["rect"]) and 2 < d["rect"].width < 2.3
                   and all(item[0] == "c" for item in d["items"])]
        if len(circles) != 6:
            raise ValueError("Expected six experimental rate markers")
        y_scale = (99.610 - 81.476) / np.log(2)
        def to_rate(y):
            return 0.1 * np.exp((81.476 - y) / y_scale)

        for marker in sorted(circles, key=lambda d: d["rect"].x0):
            rect = marker["rect"]
            x = (rect.x0 + rect.x1) / 2
            y = (rect.y0 + rect.y1) / 2
            error, = [d["rect"] for d in drawing
                      if d["type"] == "s" and d["color"] == marker["color"]
                      and len(d["items"]) == 1 and d["items"][0][0] == "l"
                      and abs(d["rect"].x0 - x) < 0.01 and d["rect"].width < 0.001
                      and inset.contains(d["rect"])]
            print(f"1/kFa={(x - 242.950) / 38.5825:+.4f}, gamma*tauF={to_rate(y):.5f}, "
                  f"plotted endpoints [{to_rate(error.y1):.5f}, {to_rate(error.y0):.5f}]")


def cauchy_density(x, scale):
    return scale / (np.pi * (x**2 + scale**2))


def cauchy_integral(low, high, scale):
    return (np.arctan(high / scale) - np.arctan(low / scale)) / np.pi


def tail_residual_bound(low, high, bandwidth, beta, scale, leakage=0):
    """Bound a signed, logistic-reweighted Crooks residual over a finite interval."""
    if low <= bandwidth or high <= low:
        raise ValueError("The test interval must be above the calibrated work band")
    if scale <= 0 or beta < 0 or not 0 <= leakage <= 1:
        raise ValueError("Use positive width, nonnegative inverse temperature and a probability of leakage")
    tilt = expit(beta * low)
    minimum_reflected = (1 - leakage) * cauchy_integral(low + bandwidth, high + bandwidth, scale)
    maximum_forward = (1 - leakage) * cauchy_integral(low - bandwidth, high - bandwidth, scale)
    maximum_forward += leakage * (high - low) * cauchy_density(0, scale)
    return tilt * minimum_reflected - (1 - tilt) * maximum_forward


def verify():
    rng = np.random.default_rng(3156)
    for _ in range(128):
        beta = rng.uniform(0.3, 6)
        bandwidth = rng.uniform(0.5, 1.8)
        y = np.linspace(-bandwidth, bandwidth, 301)
        reflected = rng.dirichlet(np.ones(len(y)))
        # Shift the work values so that the exact forward normalization is one.
        y -= np.log(np.dot(reflected, np.exp(beta * y))) / beta
        bandwidth = np.max(abs(y))
        forward = reflected * np.exp(beta * y)
        assert np.isclose(forward.sum(), 1)
        scale = rng.uniform(0.015, 0.2)
        low, high = bandwidth + 0.4, bandwidth + 2.5
        x = np.linspace(low, high, 801)
        broadening = cauchy_density(x[:, None] - y[None, :], scale)
        p_curve = broadening @ forward
        q_curve = broadening @ reflected
        weighted_difference = expit(beta * x) * q_curve - expit(-beta * x) * p_curve
        measured = np.trapezoid(weighted_difference, x)
        assert measured >= tail_residual_bound(low, high, bandwidth, beta, scale) - 1e-7
        leakage = rng.uniform(0, 0.01)
        p_leaked = (1 - leakage) * p_curve + leakage * cauchy_density(x - (low + high) / 2, scale)
        q_leaked = (1 - leakage) * q_curve + leakage * cauchy_density(x + high, scale)
        observed = np.trapezoid(expit(beta * x) * q_leaked - expit(-beta * x) * p_leaked, x)
        assert observed >= tail_residual_bound(low, high, bandwidth, beta, scale, leakage) - 1e-7
        exponent = -0.5 * ((x[:, None] - y[None, :]) / scale)**2
        shifted = -0.5 * ((x[:, None] + beta * scale**2 - y[None, :]) / scale)**2
        gaussian_forward = np.exp(exponent) @ forward
        gaussian_reverse = np.exp(beta * x + 0.5 * beta**2 * scale**2) * (np.exp(shifted) @ reflected)
        assert np.allclose(gaussian_forward, gaussian_reverse, atol=1e-12, rtol=1e-9)
    print("Verified 128 finite-band tail bounds and Gaussian-shift controls")
    for leakage in (0, 0.001):
        bound = tail_residual_bound(1.4, 3.0, 1, 5, 0.04, leakage)
        print(f"Illustration with leakage={leakage:g}: bounded tail residual >= {bound:.7f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", nargs="?", type=Path)
    args = parser.parse_args()
    verify()
    if args.pdf:
        rate_markers(args.pdf)


if __name__ == "__main__":
    main()
