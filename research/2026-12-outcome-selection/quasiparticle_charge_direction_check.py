"""Verify the route-record bounds and the Gaussian charge-meter prediction."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.stats import norm


def transition_rate(electron, hole, phase):
    amplitude = np.exp(0.5j * phase) * electron + np.exp(-0.5j * phase) * hole
    return np.vdot(amplitude, amplitude).real


def check_rate_bounds(visibility):
    # Orthogonal records on the exactly signalled fraction and the same
    # record on the remainder attain the maximum unambiguous rate.
    electron = np.sqrt([visibility / 2, (1 - visibility) / 2, 0])
    hole = np.sqrt([visibility / 2, 0, (1 - visibility) / 2])
    labelled = electron[1] ** 2 + hole[2] ** 2
    constructive = transition_rate(electron, hole, 0)
    destructive = transition_rate(electron, hole, np.pi)
    assert math.isclose(labelled, 1 - visibility)
    assert math.isclose(constructive, 1 + visibility)
    assert math.isclose(destructive, labelled)
    assert math.isclose(labelled / constructive, (1 - visibility) / (1 + visibility))

    # A different pure-state encoding saturates the minimum-error bound.
    electron = np.array([1, 0]) / math.sqrt(2)
    hole = np.array([visibility, math.sqrt(1 - visibility**2)]) / math.sqrt(2)
    difference = np.outer(electron, electron) - np.outer(hole, hole)
    guess = (1 + np.abs(np.linalg.eigvalsh(difference)).sum()) / 2
    expected = (1 + math.sqrt(1 - visibility**2)) / 2
    assert math.isclose(guess, expected)
    print(
        f"Visibility {visibility:.2f}: phase-averaged exact-record weight <= {100*labelled:.2f}%, "
        f"constructive fraction <= {100*labelled/constructive:.4f}%, "
        f"optimal guessing <= {100*guess:.3f}%."
    )


def check_meter():
    sigma = 1.0
    separation = 4 * sigma
    efficiency = 0.82
    phase = 0.63
    momentum = norm(scale=1 / (2 * sigma))
    overlap = math.exp(-separation**2 / (8 * sigma**2))
    remaining = overlap ** (1 - efficiency)
    captured_shift = separation * math.sqrt(efficiency)

    def joint_rate(momentum_bin):
        return momentum.pdf(momentum_bin) * (
            1 + remaining * math.cos(phase - captured_shift * momentum_bin)
        )

    phase_averaged_density_integral = quad(momentum.pdf, -np.inf, np.inf)[0]
    integrated = quad(joint_rate, -np.inf, np.inf)[0]
    assert math.isclose(phase_averaged_density_integral, 1)
    assert math.isclose(integrated, 1 + overlap * math.cos(phase), abs_tol=1e-11)
    assert math.isclose(norm.cdf(separation / (2 * sigma)), 0.977249868052)
    required_efficiency = 1 - math.log(0.95) / math.log(overlap)
    assert math.isclose(overlap ** (1 - required_efficiency), 0.95)
    print(
        f"At four position standard deviations: meter sign guess 97.725%, "
        f"raw phase factor {overlap:.6f}, efficiency for 95% recovery {required_efficiency:.6f}."
    )


if __name__ == "__main__":
    check_rate_bounds(0.99)
    check_meter()
