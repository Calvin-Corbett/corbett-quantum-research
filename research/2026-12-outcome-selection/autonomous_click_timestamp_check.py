"""Check an autonomous detector that stores its internal clock count at the first click."""

import itertools

import numpy as np
from scipy.integrate import quad
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import betainc, betaln, gammaln
from scipy.stats import nbinom


def detector_matrix(clock_shape, click_shape, depth):
    """Use one input eigenbranch. The full detector takes a direct sum over labels."""
    total = clock_shape + click_shape
    # The second coordinate is -1 while pending, otherwise the frozen clock count.
    nodes = [(level, mark) for level in range(depth + 1) for mark in range(-1, level)]
    index = {node: i for i, node in enumerate(nodes)}
    edges = []
    for level, mark in nodes:
        if level == depth:
            continue
        if mark == -1:
            children = (
                (-1, (level + clock_shape) / (level + total)),
                (level, click_shape / (level + total)),
            )
        else:
            children = ((mark, 1.0),)
        scale = -np.sqrt((level + 1) * (level + total))
        for next_mark, probability in children:
            edges.append((index[level, mark], index[level + 1, next_mark],
                          scale * np.sqrt(probability)))
    parent, child, hop = map(np.asarray, zip(*edges))
    sites = np.arange(len(nodes))
    diagonal = 2 * np.array([level for level, _ in nodes]) + total
    matrix = coo_matrix(
        (np.r_[diagonal, hop, hop], (np.r_[sites, parent, child], np.r_[sites, child, parent])),
        shape=(len(sites), len(sites)),
    ).tocsr()
    return matrix, nodes, parent, child, hop


def mark_probability(mark, t, clock_shape, click_shape):
    a = mark + 1
    b = clock_shape + click_shape
    log_prefactor = (np.log(click_shape) + gammaln(clock_shape + mark)
                     - gammaln(clock_shape) - gammaln(mark + 1))
    return np.exp(log_prefactor + betaln(a, b)) * betainc(a, b, t**2 / (1 + t**2))


def check_matrix(clock_shape, click_shape, depth, times):
    matrix, nodes, parent, child, hop = detector_matrix(clock_shape, click_shape, depth)
    levels, marks = np.asarray(nodes).T
    initial = np.zeros(len(nodes))
    initial[0] = 1
    error = 0.0
    for t in times:
        state = expm_multiply(-1j * t * matrix, initial)
        probs = np.abs(state) ** 2
        assert np.isclose(probs.sum(), 1, rtol=0, atol=5e-13)
        observed_ticks = probs[marks == -1].sum()
        expected_ticks = (1 + t**2) ** (-click_shape)
        error = max(error, abs(observed_ticks - expected_ticks))
        for mark in range(16):
            exact = mark_probability(mark, t, clock_shape, click_shape)
            error = max(error, abs(probs[marks == mark].sum() - exact))
        current = 2 * np.imag(np.conj(state[child]) * hop * state[parent])
        intensity = 2 * t / (1 + t**2)
        pending = marks[parent] == -1
        first_click = pending & (marks[child] >= 0)
        birth_rate = levels[parent] + clock_shape + click_shape
        birth_rate[pending] = levels[parent[pending]] + clock_shape
        birth_rate[first_click] = click_shape
        predicted = probs[parent] * birth_rate * intensity
        assert current.min() > -2e-11
        error = max(error, float(np.abs(current - predicted).max()))
    return error


def binary_time_error(t1, t2, clock_shape):
    """Minimum equal-prior classification error from the frozen count."""
    x1, x2 = t1**2, t2**2
    p1, p2 = 1 / (1 + x1), 1 / (1 + x2)
    crossover = clock_shape * np.log(p1 / p2) / np.log((1 - p2) / (1 - p1))
    highest_early = int(np.floor(crossover))
    return (nbinom.sf(highest_early, clock_shape, p1)
            + nbinom.cdf(highest_early, clock_shape, p2)) / 2


def check_statistical_formulas():
    for clock, click, mark, t in itertools.product(
        (0.55, 2.0, 14.0, 110.0), (0.6, 1.2, 3.5), (0, 1, 5, 20), (0.1, 0.5, 1, 3),
    ):
        def integrand(s):
            density = 2 * click * s * (1 + s**2) ** (-click - 1)
            return density * nbinom.pmf(mark, clock, 1 / (1 + s**2))
        independent = quad(integrand, 0, t, epsabs=2e-13)[0]
        assert abs(independent - mark_probability(mark, t, clock, click)) < 2e-12
    for clock, t1, t2 in itertools.product((0.5, 6, 100), (0.08, 0.5, 1.0), (1.1, 2.0)):
        mark = np.arange(100000)
        p1 = nbinom.pmf(mark, clock, 1 / (1 + t1**2))
        p2 = nbinom.pmf(mark, clock, 1 / (1 + t2**2))
        affinity = np.cosh(np.arcsinh(t2) - np.arcsinh(t1)) ** (-clock)
        assert abs(np.sqrt(p1 * p2).sum() - affinity) < 2e-12
        assert abs(np.minimum(p1, p2).sum() / 2 - binary_time_error(t1, t2, clock)) < 2e-12


def main():
    clocks_and_clicks = ((0.6, 0.7), (1.3, 1.0), (3.2, 1.7), (6.8, 2.4))
    times = (0.05, 0.17, 0.32, 0.59, 0.8)
    errors = [check_matrix(clock, click, 100, times) for clock, click in clocks_and_clicks]
    assert max(errors) < 4e-11
    print("20 sparse Hamiltonian evolutions and their edge currents verified")
    print(f"Largest absolute error {max(errors):.4g}")
    check_statistical_formulas()
    print("192 independent quadratures and 18 two-time discrimination controls verified")
    for shape in (25, 100, 400, 1000):
        lo, hi = nbinom.ppf([0.16, 0.84], shape, 0.5)
        print(f"Clock shape {shape:4d}, central estimate interval at t=tau "
              f"[{np.sqrt(lo/shape):.6f}, {np.sqrt(hi/shape):.6f}] tau, "
              f"error for tau versus 1.1 tau {binary_time_error(1, 1.1, shape):.6f}")


if __name__ == "__main__":
    main()
