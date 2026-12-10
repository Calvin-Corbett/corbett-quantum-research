"""Check collective pointer writes and exact edge-count probabilities."""

import numpy as np
from scipy.integrate import quad


def coherent_gain(n, m):
    if n <= m:
        return n*n-n*(n*n-1)/(3*m)
    return m*n-(m*m-1)/3


def alternating_gain(n, m):
    return min(n/m, 1)


def correlation(n, m):
    cells = np.arange(n)
    return np.maximum(1-np.abs(cells[:, None]-cells[None, :])/m, 0)


def spatial_checks(rng):
    for _ in range(128):
        n, m = 2*rng.integers(1, 100, 2)
        matrix = correlation(n, m)
        directions = np.ones(n)
        alternating = (-1.0)**np.arange(n)
        assert np.isclose(directions @ matrix @ directions, coherent_gain(n, m))
        assert np.isclose(alternating @ matrix @ alternating, alternating_gain(n, m))
    print("128 collective and alternating Toeplitz geometry controls passed")


def exclusive_and_overlap(n, m, strength, staggered):
    sites = np.arange(n)
    limits = np.sort(np.r_[sites-m/2, sites+m/2])
    widths = np.diff(limits)
    midpoints = limits[:-1]+widths/2
    profiles = (np.abs(midpoints[:, None]-sites[None, :]) < m/2)/np.sqrt(m)
    pattern = (sites % 2) == 0 if staggered else np.ones(n, dtype=bool)
    left = profiles[:, pattern] @ strength[pattern]
    right = profiles[:, ~pattern] @ strength[~pattern]
    exclusive = np.dot(widths, left**2*(right == 0)+right**2*(left == 0))
    contrast = np.dot(widths, (left-right)**2)
    return exclusive, contrast


def count_checks(rng):
    for _ in range(96):
        n, m = 2*rng.integers(1, 64, 2)
        strengths = rng.uniform(.05, 1, n)
        e_uniform, u = exclusive_and_overlap(n, m, strengths, False)
        e_alternating, v = exclusive_and_overlap(n, m, strengths, True)
        alternate_strength = strengths*(-1.0)**np.arange(n)
        assert np.isclose(e_uniform, u)
        assert np.isclose(u, strengths @ correlation(n, m) @ strengths)
        assert np.isclose(v, alternate_strength @ correlation(n, m) @ alternate_strength)
        assert np.isclose(e_alternating, (strengths[0]**2+strengths[-1]**2)/m)
        assert e_alternating <= v+1e-13
        error_budget = rng.uniform(.0001, .1)
        mismatch = (1+rng.uniform(-error_budget, error_budget, n))*(-1.0)**np.arange(n)
        actual = mismatch @ correlation(n, m) @ mismatch
        sufficient = (np.sqrt(alternating_gain(n, m))
                      + error_budget*np.sqrt(coherent_gain(n, m)))**2
        assert actual <= sufficient+1e-12
    print("96 spatial profile, edge-count, and gain-mismatch controls passed")


def activation_checks(rng):
    for _ in range(72):
        n, m = 2*rng.integers(2, 15, 2)
        events = np.repeat(np.cumsum(rng.uniform(.05, .35, n//2)), 2)
        memory = rng.uniform(.015, .5)
        horizon = rng.uniform(events[0]+.01, events[-1]+.8)
        edges = sorted({0, horizon, *[t for t in events if t < horizon],
                        *[t+memory for t in events if t+memory < horizon]})
        g = correlation(n, m)
        for sign, gain in [(np.ones(n), coherent_gain),
                           ((-1.0)**np.arange(n), alternating_gain)]:
            def delayed_exponent(t):
                active = np.clip((t-events)/memory, 0, 1) * sign
                return active @ g @ active

            lower = sum(quad(delayed_exponent, a, b, epsabs=1e-12)[0]
                        for a, b in zip(edges, edges[1:]))
            limits = sorted({0, horizon, *[t for t in events if t < horizon]})
            upper = sum((b-a)*gain(np.count_nonzero(events < (a+b)/2), m)
                        for a, b in zip(limits, limits[1:]))
            assert 0 <= lower <= upper+1e-12

            # Delayed sharp-step limit evaluated by the same quadrature.
            step = sum(quad(lambda t: ((t > events)*sign) @ g @ ((t > events)*sign),
                            a, b, epsabs=1e-11)[0] for a, b in zip(limits, limits[1:]))
            assert np.isclose(step, upper, rtol=1e-12)
    print("72 causal-front and finite-memory controls passed")


def example():
    rate = 2*(.001/(80e-6))/np.cos(np.pi*4.97e9*20e-12)**2
    total_time = 1e-6
    pair_step = 200e-12
    m = 64
    stages = round(total_time/pair_step)
    uniform = rate*pair_step*sum(coherent_gain(2*j, m) for j in range(stages))
    staggered = rate*pair_step*sum(alternating_gain(2*j, m) for j in range(stages))
    edges = 2*rate*(total_time-pair_step)/m
    print(f"Uniform exponent {uniform:.8g}, exact probability {-np.expm1(-uniform):.8g}")
    print(f"Alternating exponent {staggered:.8g}, best exact probability "
          f"{-np.expm1(-staggered):.8g}")
    print(f"Alternating direct exact-count probability {-np.expm1(-edges):.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    spatial_checks(rng)
    count_checks(rng)
    activation_checks(rng)
    example()
