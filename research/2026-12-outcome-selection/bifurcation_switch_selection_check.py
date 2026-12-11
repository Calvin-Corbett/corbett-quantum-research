"""Verify two-pulse switching and the bound on an early path declaration."""

from math import log, pi, sqrt

import numpy as np
from scipy.optimize import minimize_scalar


X = np.array([[0, 1], [1, 0]])
H = np.array([[1, 1], [1, -1]]) / sqrt(2)
BALANCED = np.ones((2, 2)) / 2


def apply_no_switch(state, s0, s1, coherence):
    return np.array([[s0, coherence], [coherence.conjugate(), s1]]) * state


def recorded_fraction_ceiling(s0, s1, magnitude):
    smaller = min(s0, s1)
    survival = (s0 + s1) / 2
    if magnitude <= smaller:
        return survival - magnitude
    return survival - (smaller + magnitude**2 / smaller) / 2


def check_history_witness(rng):
    count = 90
    for _ in range(count):
        s0, s1 = rng.uniform(0.01, 0.99, size=2)
        magnitude = sqrt(s0 * s1) * rng.uniform()
        coherence = magnitude * np.exp(1j * rng.uniform(-pi, pi))
        first = apply_no_switch(BALANCED, s0, s1, coherence)
        effect = np.diag([s0, s1])
        identity = np.trace(effect @ first).real
        swap = np.trace(effect @ X @ first @ X).real
        np.testing.assert_allclose(identity - swap, (s0 - s1)**2 / 2, atol=5e-16)
        np.testing.assert_allclose(swap, s0 * s1, atol=5e-16)
        values = []
        for phase in (-np.angle(coherence), pi - np.angle(coherence)):
            phase_gate = np.diag([1, np.exp(-1j * phase)])
            rotation = H @ phase_gate
            values.append(np.trace(effect @ rotation @ first @ rotation.conj().T).real)
        amplitude = abs(values[0] - values[1])
        np.testing.assert_allclose(amplitude, abs(s0 - s1) * magnitude, atol=5e-16)
        assert amplitude**2 <= 2 * swap * (identity - swap) + 5e-16
    return count


def check_mark_bounds(rng):
    count = 84
    for _ in range(count):
        s0, s1 = sorted(rng.uniform(0.01, 0.99, size=2))
        magnitude = sqrt(s0 * s1) * rng.uniform(0.01, 0.98)
        # First diagonal element x may range between c^2/s1 and s0.
        numerical = minimize_scalar(
            lambda x: (x + magnitude**2 / x) / 2,
            bounds=(magnitude**2 / s1, s0),
            method="bounded",
            options={"xatol": 1e-13},
        )
        residual = (s0 + s1) / 2 - recorded_fraction_ceiling(s0, s1, magnitude)
        np.testing.assert_allclose(numerical.fun, residual, rtol=5e-8, atol=1e-12)
        x = min(magnitude, s0)
        y = magnitude**2 / x
        assert x <= s0 + 1e-14 and y <= s1 + 1e-14
        np.testing.assert_allclose(np.linalg.det([[x, magnitude], [magnitude, y]]), 0, atol=1e-15)
    return count


def check_optima(rng):
    count = 64
    for _ in range(count):
        s0, s1 = rng.uniform(0.01, 0.99, size=2)
        mean = (s0 + s1) / 2
        joint = (s0**2 + s1**2) / 2
        q = (sqrt(1 + 4 * (mean + joint)) - 1) / 2
        discrepancy = q - mean
        np.testing.assert_allclose(discrepancy, joint - q**2, atol=5e-16)
        numeric = minimize_scalar(
            lambda candidate: max(abs(candidate - mean), abs(candidate**2 - joint)),
            bounds=(0, 1),
            method="bounded",
            options={"xatol": 1e-14},
        )
        assert numeric.fun >= discrepancy - 1e-14
        np.testing.assert_allclose(numeric.x, q, atol=2e-7)

        slow, fast = sorted(rng.uniform(0.05, 4, size=2))
        a, b = (3 * slow + fast) / 2, (slow + 3 * fast) / 2
        time = log(b / a) / (b - a)
        predicted = np.exp(-a * time) - np.exp(-b * time)
        numeric = minimize_scalar(
            lambda t: np.exp(-b * t) - np.exp(-a * t),
            bounds=(0, time * 5),
            method="bounded",
        )
        np.testing.assert_allclose(-numeric.fun, predicted, atol=1e-10)
    return count


def report_calibration():
    quick_contrast = 0.83
    print(f"83% switching contrast: predicted identity-swap gap {quick_contrast**2 / 2:.4f}")
    print(f"83% switching contrast: scalar mismatch at least {quick_contrast**2 / 12:.4f}")
    s0, s1 = 0.98, 0.065
    print(f"Shelved endpoint example: ideal phase excursion {(s0 - s1) * sqrt(s0 * s1):.4f}")
    midpoint_scalar_barrier = np.exp(-sqrt(log(s0) * log(s1)))
    midpoint_mixture = (s0 + s1) / 2
    print(f"Shelved endpoint example: one-barrier midpoint error {midpoint_scalar_barrier - midpoint_mixture:.4f}")
    optimum = 2 / (3 * sqrt(3))
    print(f"Best ideal identical-pulse phase excursion: {optimum:.4f}")


def main():
    rng = np.random.default_rng(506)
    total = check_history_witness(rng) + check_mark_bounds(rng) + check_optima(rng)
    print(f"{total} checks passed (two-pulse histories, mark bounds, and optimum pulses).")
    report_calibration()


if __name__ == "__main__":
    main()
