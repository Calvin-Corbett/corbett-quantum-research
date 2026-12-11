"""Verify the bright cat threshold, loss erasure, and phase-localization bound."""

from math import exp, pi, sqrt

import numpy as np
from scipy.integrate import quad
from scipy.linalg import sqrtm
from scipy.stats import poisson


def alternating_tail(photons, threshold):
    beta_integral = quad(
        lambda x: exp(-x + (threshold - 1) * np.log1p(-x / photons)),
        0,
        min(photons, 44),
        epsabs=1e-12,
    )[0]
    return (
        (-1)**threshold * poisson.pmf(threshold, photons)
        * threshold / photons * beta_integral
    )


def check_thresholds(rng):
    count = 80
    for _ in range(count):
        photons = rng.uniform(2, 48)
        threshold = int(np.ceil(photons)) + rng.integers(0, 6)
        cutoff = int(poisson.ppf(1 - 1e-14, photons)) + 1
        number = np.arange(threshold, cutoff + 1)
        positive = np.sqrt(poisson.pmf(number, photons))
        negative = positive * (-1) ** number
        tail = poisson.sf(threshold - 1, photons)
        signed = alternating_tail(photons, threshold)
        np.testing.assert_allclose(positive @ positive, tail, atol=1.1e-14)
        np.testing.assert_allclose(positive @ negative, signed, atol=1.1e-14)
        assert abs(signed) <= poisson.pmf(threshold, photons)
        # Filter transforms the two accepted pointer states into orthogonal tags.
        gram = np.array([[tail, signed], [signed, tail]])
        success = min(np.linalg.eigvalsh(gram))
        np.testing.assert_allclose(success, tail - abs(signed), atol=1e-15)
        filtered = sqrtm(np.eye(2) * success) @ np.linalg.inv(sqrtm(gram))
        assert np.linalg.norm(filtered, ord=2) <= 1 + 1e-13
    return count


def check_loss_eraser(rng):
    count = 72
    for _ in range(count):
        photons = rng.uniform(1, 14)
        receiver, collection = rng.uniform(0.1, 0.95, size=2)
        loss = (1 - receiver) * photons
        monitored, missed = collection * loss, (1 - collection) * loss
        k = np.arange(75)
        probability = poisson.pmf(k, monitored)
        uncorrected_overlap = np.exp(-2 * missed) * (probability @ ((-1) ** k))
        corrected_overlap = np.exp(-2 * missed) * np.sum(probability)
        np.testing.assert_allclose(uncorrected_overlap, np.exp(-2 * loss), atol=1e-14)
        np.testing.assert_allclose(corrected_overlap, np.exp(-2 * missed), atol=1e-14)
        fidelity = (1 + corrected_overlap) / 2
        assert 0.5 <= fidelity <= 1 + 1e-14
    return count


def check_parity_bounds(rng):
    count = 65
    for _ in range(count):
        fault = rng.uniform(0, 0.5)
        # Pair two spatial sectors with a parity operator that exchanges them.
        transform = np.array([[0, 1], [1, 0]])
        vector = np.array([sqrt(1 - fault), sqrt(fault) * np.exp(1j * rng.uniform(-pi, pi))])
        parity = np.vdot(vector, transform @ vector).real
        ceiling = 2 * sqrt(fault * (1 - fault))
        assert abs(parity) <= ceiling + 5e-16
        committed = rng.uniform()
        mixed_parity = 1 - committed + committed * parity
        assert committed <= (1 - mixed_parity) / (1 - ceiling) + 5e-14
    return count


def check_bright_limit():
    values = [100, 400, 1600, 6400, 25600, 102400]
    scaled = []
    for photons in values:
        tail = poisson.sf(photons - 1, photons)
        ratio = alternating_tail(photons, photons) / tail
        contrast_deficit = ratio**2 / (1 + sqrt(1 - ratio**2))
        scaled.append(4 * pi * photons * contrast_deficit)
    assert np.all(np.diff(scaled) > 0)
    np.testing.assert_allclose(scaled[-1], 1, rtol=0.002)
    return len(values)


def main():
    rng = np.random.default_rng(584)
    count = check_thresholds(rng) + check_loss_eraser(rng) + check_parity_bounds(rng) + check_bright_limit()
    print(f"{count} checks passed (thresholds, loss erasure, parity, and bright limit).")
    number = 100
    tail = poisson.sf(number - 1, number)
    signed = alternating_tail(number, number)
    print(f"N=100: bright probability {tail:.5f}")
    print(f"N=100: joint Bell recovery probability {tail - abs(signed):.5f}")
    print(f"N=100: conditional concurrence {sqrt(1 - (signed / tail)**2):.6f}")
    measured_parity = 0.42
    ceiling = (1 - measured_parity) / (1 - exp(-2 * 2.4))
    print(f"Published parity, with matched coherent phase states: mark fraction <= {ceiling:.4f}")


if __name__ == "__main__":
    main()
