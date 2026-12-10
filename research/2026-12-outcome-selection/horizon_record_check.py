"""Verify the finite Rindler horizon discrimination example.

Requires NumPy and SciPy. Run with python horizon_record_check.py.
"""
import math
from statistics import NormalDist

import numpy as np
from scipy.integrate import quad


def kernel_budget(cut, held_open):
    """Return -log(fidelity) divided by A^2/(pi*hbar)."""
    left_sign = 1 if held_open else -1
    segments = ((0.0, 0.5, left_sign), (0.5, 1.0, 1))
    singular_part = 1.5 if held_open else math.log(2.0)
    baseline = math.log(4.0 * (cut + 0.5))

    def smooth_part(x, y):
        scaled_sum = (math.sqrt(cut + x) + math.sqrt(cut + y)) / (
            2.0 * math.sqrt(cut + 0.5)
        )
        return 2.0 * math.log(scaled_sum)

    total = singular_part + (baseline if held_open else 0.0)
    for start, stop, sign in segments:
        for other_start, other_stop, other_sign in segments:
            integral = quad(
                lambda x: quad(
                    lambda y: smooth_part(x, y),
                    other_start, other_stop, epsabs=2e-10,
                )[0],
                start, stop, epsabs=2e-10,
            )[0]
            total += sign * other_sign * integral
    return total


def fourier_budget(cut, held_open):
    """Compute the same budget from the independent modular spectrum."""
    top = cut + 1.0
    mid_log = math.log1p(-0.5 / top)
    low_log = math.log(cut / top) if cut else None

    def integrand(frequency):
        exponent = 1.0 + 1j * frequency
        mid = np.expm1(exponent * mid_log)
        low = np.expm1(exponent * low_log) if cut else -1.0
        difference = -low if held_open else low - 2.0 * mid
        spectral_weight = math.tanh(math.pi * frequency) / frequency
        return top**2 * abs(difference / exponent)**2 * spectral_weight

    # The denominator gives a k^-3 tail for fixed cut. For large cuts,
    # include windows on both sides of the inverse logarithmic pulse width.
    width_scale = max(1.0, 1.0 / abs(mid_log))
    windows = [0.0, 1.0, 10.0]
    windows += [10.0 + width_scale * multiplier for multiplier in (1, 10, 100, 1000)]
    # Bound omitted spectral weight using |difference| <= 4 and k^-3.
    tail_bound = 8.0 * top**2 / windows[-1]**2
    value = sum(
        quad(integrand, start, stop, epsabs=3e-8, limit=800)[0]
        for start, stop in zip(windows, windows[1:])
    )
    return value, tail_bound


def main():
    eta = 0.2
    print("cut     entropy    open budget   closed budget  open error  closed error")
    for cut in (0.0, 0.01, 0.1, 1.0, 3.0, 10.0, 100.0, 10_000.0):
        budgets = []
        for held_open in (True, False):
            exact = kernel_budget(cut, held_open)
            spectral, tail_bound = fourier_budget(cut, held_open)
            assert exact > 0.0
            assert abs(exact - spectral) <= tail_bound + 3e-7
            budgets.append(eta * exact)
        entropy = 2.0 * math.pi**2 * eta * (cut + 0.5)
        errors = [NormalDist().cdf(-math.sqrt(budget)) for budget in budgets]
        print(
            f"{cut:7g} {entropy:10.5g} {budgets[0]:13.8f} {budgets[1]:13.8f}"
            f" {errors[0]:11.8f} {errors[1]:12.8f}"
        )

    late_cut = 1e8
    assert abs(kernel_budget(late_cut, True) - math.log(4 * late_cut) - 1.5) < 1e-7
    assert abs(kernel_budget(late_cut, False) - math.log(2)) < 1e-10
    print("16 frequency-domain comparisons and two late-cut limits passed.")


if __name__ == "__main__":
    main()
