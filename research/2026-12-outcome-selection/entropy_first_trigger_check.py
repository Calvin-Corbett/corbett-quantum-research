"""Verify entropy, first-hit probabilities and optimal recrossing bounds."""

from math import exp, log, log1p, sqrt

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
from scipy.special import rel_entr


def reverse_ratio(affinity):
    return 1 / np.expm1(affinity)


def verify_instantaneous():
    rng = np.random.default_rng(10204)
    for _ in range(160):
        weights = rng.dirichlet(np.ones(rng.integers(2, 9)))
        reverse = np.exp(rng.uniform(-5, 5, len(weights)))
        mean = weights @ reverse
        entropy = weights @ np.log1p(1 / reverse)
        forward_mark = weights * (1 + reverse) / (1 + mean)
        reverse_mark = weights * reverse / mean
        irreversibility_gap = entropy - log1p(1 / mean)
        relative_entropies = ((1 + mean) * rel_entr(forward_mark, reverse_mark).sum()
                              + mean * rel_entr(reverse_mark, forward_mark).sum())
        assert np.isclose(irreversibility_gap, relative_entropies, atol=1e-13)
        assert mean >= reverse_ratio(entropy) - 1e-14
        mark_error = np.abs(forward_mark - weights).sum() / 2
        assert mark_error <= mean * sqrt(max(0, irreversibility_gap)/(2*(1+2*mean))) + 1e-13
        assert np.abs((1 + mean)*forward_mark - mean*reverse_mark - weights).sum() < 1e-12
    print("160 instantaneous entropy and first-mark bounds passed")


def optimal_ratio(r, multiplier):
    return 2 * multiplier * r / (sqrt(1 + 4*multiplier*r) + 1)


def cap_ratio(r, limit):
    return limit * (1 - r) / r


def optimized(terminal, budget, rate_cap=None):
    def allowed(r, multiplier):
        target = optimal_ratio(r, multiplier)
        return target if rate_cap is None else min(cap_ratio(r, rate_cap), target)

    def entropy_for(multiplier):
        return quad(lambda r: log1p(1 / allowed(r, multiplier)),
                    terminal, 1, epsabs=3e-10)[0]

    minimum_entropy = 0.
    if rate_cap is not None:
        minimum_entropy = quad(lambda r: log1p(1 / cap_ratio(r, rate_cap)),
                               terminal, 1, epsabs=2e-12)[0]
    assert budget > minimum_entropy
    multiplier = brentq(lambda m: entropy_for(m) - budget, 1e-12, 1e10, xtol=1e-13)
    hazard_cost = quad(lambda r: allowed(r, multiplier)/r,
                       terminal, 1, epsabs=3e-10)[0]
    return hazard_cost, multiplier, minimum_entropy


def verify_finite_budget():
    checks = 0
    for terminal in (0.25, 0.5, 0.8):
        for cap in (None, 0.8, 3, 10):
            minimum = 0 if cap is None else quad(
                lambda r: log1p(1 / cap_ratio(r, cap)), terminal, 1)[0]
            for spare_per_hit in (0.3, 1.0, 1.8):
                budget = minimum + (1-terminal)*spare_per_hit
                optimum, m, _ = optimized(terminal, budget, cap)
                if cap is None:
                    u0, u1 = sqrt(1 + 4*m*terminal), sqrt(1 + 4*m)
                    closed_form = u1-log1p(u1) - (u0-log1p(u0))
                    assert np.isclose(optimum, closed_form, atol=1e-10)

                # Two nonoptimal allocations satisfy the same entropy and cap.
                def entropy_floor(r):
                    return 0 if cap is None else log1p(1 / cap_ratio(r, cap))

                for slope in (-0.5, 0, 0.5):
                    mid = (1+terminal)/2
                    def alternative(r):
                        return entropy_floor(r) + spare_per_hit * (
                            1 + slope*(r-mid)/(1-terminal))
                    assert abs(quad(alternative, terminal, 1)[0]-budget) < 1e-9
                    actual = quad(lambda r: reverse_ratio(alternative(r)) / r,
                                  terminal, 1)[0]
                    assert actual >= optimum - 1e-9
                    checks += 1
    print(f"{checks} finite entropy budget and rate-cap controls passed")


def verify_first_hits():
    for terminal in (0.1, 0.25, 0.5, 0.8):
        for returns in ((1, 1), (1, 1/3), (1/3, 1), (2, 0.2)):
            w = np.array([0.5, 0.5])
            timescale = -log(terminal)
            c = np.array(returns)
            average = w @ c
            no_event = lambda t: exp(-t - average*(np.expm1(t)-t))
            first = np.array([quad(lambda t: no_event(t)*(1 + rate*np.expm1(t))/2,
                                   0, timescale)[0] for rate in c])
            assert np.isclose(first.sum(), 1 - no_event(timescale))

            def master(t, y):
                ready, *marked = y
                forward = w * (1+c*np.expm1(t))*ready
                reverse = c*np.array(marked)
                return np.r_[-sum(forward-reverse), forward-reverse]

            marginal = solve_ivp(master, (0, timescale), [1, 0, 0],
                                 atol=1e-12, rtol=1e-12, t_eval=[timescale]).y[:, -1]
            assert np.allclose(marginal, np.r_[terminal, w*(1-terminal)])
            assert terminal >= no_event(timescale)
            if terminal == 0.5 and returns == (1, 1/3):
                print(f"finite-rate example: first A={first[0]/first.sum():.8f}, "
                      f"ready but previously triggered={terminal-no_event(timescale):.8f}")
    print("16 exact first-hit and occupation comparisons passed")
    budget = 0.65
    best, _, floor = optimized(0.5, budget, 3)
    print(f"r_final=0.5, budget={budget}, return cap=3: minimum budget={floor:.8f}, "
          f"ready-cohort echo cap={exp(-best):.8f}")


def verify_common_bath_bias():
    checks = 0
    for weight in (0.1, 0.3, 0.51, 0.7, 0.9):
        for rate_ratio in (1, 2, 10):
            for ready in (0.6, 0.7, 0.8, 0.95):
                w = np.array([weight, 1-weight])
                p = w*(1-ready)
                current = w*ready
                reverse_rate = current/(rate_ratio*ready - p)
                forward_rate = rate_ratio*reverse_rate
                assert np.allclose(ready*forward_rate - p*reverse_rate, current)
                first_mark = forward_rate/forward_rate.sum()
                assert (first_mark[0]-w[0])*(w[0]-0.5) > 0
                checks += 1
    print(f"{checks} fixed-bath affinity bias cases passed")


if __name__ == "__main__":
    verify_instantaneous()
    verify_finite_budget()
    verify_first_hits()
    verify_common_bath_bias()
