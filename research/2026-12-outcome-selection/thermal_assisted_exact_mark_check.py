"""Check the two-mode exact receiver by a full finite semidefinite optimization."""

import cvxpy as cp
import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr


def overlap_pair(overlap):
    first, second = np.sqrt([(1 + overlap) / 2, (1 - overlap) / 2])
    return np.array([first, second]), np.array([first, -second])


def proxy_yield(marker_overlap, auxiliary_overlap):
    r, s = marker_overlap, auxiliary_overlap
    if s <= 2 * r / (1 + r**2):
        return (1 - r**2) * (1 + np.sqrt(1 - s**2)) / 2
    return 1 - r * s


def unrestricted_proxy(marker_overlap, auxiliary_overlap):
    effects = [cp.Variable((2, 2), symmetric=True) for _ in range(2)]
    thermal_kets = overlap_pair(auxiliary_overlap)
    marker_kets = overlap_pair(marker_overlap)
    # Take the actual orthogonal complements of the wrong marker kets.
    reject_wrong = [np.array([-ket[1], ket[0]]) for ket in marker_kets[::-1]]
    total = sum(cp.kron(effect, np.outer(ket, ket))
                for effect, ket in zip(effects, reject_wrong))
    success = sum(cp.trace(effect @ np.outer(ket, ket))
                  for effect, ket in zip(effects, thermal_kets))
    problem = cp.Problem(cp.Maximize((1 - marker_overlap**2) * success / 2),
                         [effects[0] >> 0, effects[1] >> 0, np.eye(4) - total >> 0])
    optimum = problem.solve(solver="CLARABEL")
    assert problem.status == cp.OPTIMAL
    assert all(np.linalg.eigvalsh(effect.value)[0] > -2e-8 for effect in effects)
    assert np.linalg.eigvalsh(np.eye(4) - total.value)[0] > -2e-8
    return optimum


def check_proxy():
    rng = np.random.default_rng(20261215)
    cases = [tuple(pair) for pair in rng.uniform(.03, .97, size=(30, 2))]
    for r in (.12, .4, .7, .87):
        cutoff = 2 * r / (1 + r**2)
        cases.extend((r, s) for s in (cutoff * .9, cutoff, (1 + cutoff) / 2))
    errors = [abs(unrestricted_proxy(r, s) - proxy_yield(r, s)) for r, s in cases]
    assert max(errors) < 2e-7
    print(f"Checked {len(cases)} full effect optimizations; maximum difference {max(errors):.2e}.")


def receiver_values(n, energy, returned):
    gain = returned * n / (1 + (1 - returned) * n)
    occupation = (1 - returned) * n
    r = np.exp(-energy * gain)
    s = np.exp(-energy * (1 + gain))
    proxy = proxy_yield(r, s)
    tolerance = (1 - r**2) * occupation / (1 + occupation)
    ratio = np.sqrt(energy * (1 + gain) / (occupation + .5))
    homodyne = (1 - r**2) * ndtr(ratio)
    return r, s, proxy, tolerance, homodyne, ratio


def check_thermal_and_echo():
    n, energy = .5, .25
    r, _, proxy, tolerance, homodyne, ratio = receiver_values(n, energy, .8)
    direct, _ = quad(lambda x: np.exp(-x*x/2) / np.sqrt(2 * np.pi), -ratio, np.inf)
    np.testing.assert_allclose(homodyne, (1 - r**2) * direct, atol=1e-13)
    thermally_populated_weight = sum(.1**k / 1.1**(k + 1) for k in range(1, 25))
    np.testing.assert_allclose(tolerance, (1 - r**2) * thermally_populated_weight, atol=1e-13)
    recovery_factor = np.exp(-energy / (2 * n + 1))
    print(f"80% capture: vacuum-only {1-r:.8f}, homodyne-assisted {homodyne:.8f}, "
          f"arbitrary receiver upper bound {proxy+tolerance:.8f}.")
    partial_limit = proxy_yield(np.exp(-energy * n), np.exp(-energy * (1 + n)))
    full = 1 - np.exp(-energy * (2 * n + 1))
    for f in (.99, .9999, .999999):
        _, _, proxy, tolerance, _, _ = receiver_values(n, energy, f)
        assert abs(proxy - partial_limit) < .4 * (1 - f)
        assert tolerance < .4 * (1 - f)
    assert partial_limit < full
    print(f"One-sided optimum {partial_limit:.8f}; complete capture {full:.8f}.")
    print(f"Ordinary echo {(1+recovery_factor)/2:.8f}; event upper bounds "
          f"{(1+recovery_factor*(1-homodyne))/2:.8f}, "
          f"{(1+recovery_factor*(1-partial_limit))/2:.8f}, "
          f"{(1+recovery_factor*(1-full))/2:.8f}.")


if __name__ == "__main__":
    check_proxy()
    check_thermal_and_echo()
