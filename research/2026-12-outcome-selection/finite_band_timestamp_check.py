"""Verify currents, stored tags, and timing limits in the finite-band chain."""

from itertools import product
from math import factorial, sqrt

import numpy as np
from scipy.special import eval_jacobi, roots_jacobi, spherical_jn


def coefficients(last_site):
    sites = np.arange(last_site + 1, dtype=float)
    diag = 0.5 * (1 - 1 / ((2 * sites + 1) * (2 * sites + 3)))
    links = np.sqrt((sites[:-1] + 1) * (sites[:-1] + 2)) / (2 * (2 * sites[:-1] + 3))
    return diag, links


def exact_amplitudes(last_site, times):
    sites = np.arange(last_site + 2)
    times = np.asarray(times)
    bessel = spherical_jn(sites, times[..., None] / 2)
    phases = (-1j) ** sites[:-1] * np.exp(-0.5j * times[..., None])
    return np.sqrt(sites[:-1] + 1) * phases * (bessel[..., :-1] + 1j * bessel[..., 1:])


def current_formula(edges, times):
    times = np.asarray(times)
    orders = np.arange(1, edges + 1)
    return 2 * orders * (orders + 1) * spherical_jn(
        orders, times[..., None] / 2
    ) ** 2 / times[..., None]


def check_exact_currents():
    times = np.r_[np.geomspace(0.05, 1, 12), np.linspace(2, 130, 26)]
    nodes, weights = roots_jacobi(280, 1, 0)
    last_site = 18
    _, links = coefficients(last_site)
    rows = np.stack(
        [np.sqrt(n + 1) * eval_jacobi(n, 1, 0, nodes) for n in range(last_site + 1)]
    )
    for t in times:
        spectral_amplitude = rows @ (weights * np.exp(-0.5j * t * (nodes + 1))) / 2
        spectral_derivative = rows @ (
            -0.25j * (nodes + 1) * weights * np.exp(-0.5j * t * (nodes + 1))
        )
        np.testing.assert_allclose(spectral_amplitude, exact_amplitudes(last_site, t), atol=3e-13)
        direct = -2 * links * np.imag(spectral_amplitude[:-1].conj() * spectral_amplitude[1:])
        probability_derivative = 2 * np.real(spectral_amplitude.conj() * spectral_derivative)
        np.testing.assert_allclose(direct, current_formula(last_site, t), atol=3e-13)
        np.testing.assert_allclose(
            -np.cumsum(probability_derivative)[:-1], current_formula(last_site, t), atol=3e-13
        )
    return len(times)


def marked_graph(last_site, trigger):
    layers = [[None]]
    links = []
    for layer in range(last_site):
        children = []
        edges = []
        for parent, tag in enumerate(layers[-1]):
            if tag is not None:
                edges.append((parent, len(children), 1.0))
                children.append(tag)
                continue
            mark = trigger[layer]
            if mark < 1:
                edges.append((parent, len(children), sqrt(1 - mark)))
                children.append(None)
            if mark > 0:
                edges.append((parent, len(children), sqrt(mark)))
                children.append(layer)
        layers.append(children)
        links.append(edges)

    layer_size = [len(layer) for layer in layers]
    offsets = np.r_[0, np.cumsum(layer_size)]
    diagonal, hopping = coefficients(last_site)
    hamiltonian = np.diag(np.repeat(diagonal, layer_size))
    for n, edges in enumerate(links):
        for parent, child, amplitude in edges:
            u, v = offsets[n] + parent, offsets[n + 1] + child
            hamiltonian[v, u] = hamiltonian[u, v] = hopping[n] * amplitude
    return hamiltonian, [tag for layer in layers for tag in layer]


def evolve(hamiltonian, times):
    energy, basis = np.linalg.eigh(hamiltonian)
    states = (np.exp(-1j * np.outer(times, energy)) * basis[0]) @ basis.T
    return energy, states


def check_tag_record():
    trigger = (0.25, 1 / 3, 1)
    tag_probs = (0.25, 0.25, 0.5)
    times = np.array([0, 0.3, 0.8, 1.5, 3.1, 4.9, 7.3, 10.0])
    hamiltonian, tags = marked_graph(25, trigger)
    energies, states = evolve(hamiltonian, times)
    assert min(energies) > 0 and max(energies) < 1
    bessel = exact_amplitudes(2, times)
    successes = 1 - np.cumsum(abs(bessel) ** 2, axis=1)
    observed = abs(states) ** 2
    cases = 0
    for tag, channel_weight in product(range(3), (0.04, 0.31, 0.65)):
        mask = np.asarray([tag == item for item in tags])
        np.testing.assert_allclose(
            channel_weight * observed[:, mask].sum(axis=1),
            channel_weight * tag_probs[tag] * successes[:, tag],
            atol=3e-13,
        )
        cases += 1
    np.testing.assert_allclose(
        observed[:, [item is None for item in tags]].sum(axis=1),
        1 - successes @ np.array(tag_probs),
        atol=3e-13,
    )
    return cases + 2


def check_ballistic_clock():
    y_values = np.array([0.8, 1.02, 1.15, 1.4, 2, 3])
    limiting_cdf = np.sqrt(np.maximum(0, 1 - y_values**-2))
    for n in (1500, 2200, 3000):
        times = (2 * n + 3) * y_values
        numerical = 1 - (abs(exact_amplitudes(n, times)) ** 2).sum(axis=1)
        np.testing.assert_allclose(numerical, limiting_cdf, atol=0.012)
    coverage = 0.9
    width = 1 / sqrt(1 - coverage**2) - 1
    np.testing.assert_allclose(width, 1.294157338705618, atol=1e-13)
    return 3 * len(y_values) + 1


def check_finite_reverse_bound():
    cases = 0
    for last_site, deadline in ((15, 6), (20, 8), (25, 10), (33, 14)):
        diagonal, hopping = coefficients(last_site)
        hamiltonian = np.diag(diagonal) + np.diag(hopping, 1) + np.diag(hopping, -1)
        times = np.linspace(0, deadline, 130)
        _, states = evolve(hamiltonian, times)
        states = np.pad(states, ((0, 0), (0, 31)))
        ideal = exact_amplitudes(last_site + 31, times)
        divide = deadline / 2
        start = last_site + 1
        epsilon = 2 * divide**start / factorial(start) / (1 - divide / (start + 1))
        np.testing.assert_array_less(np.linalg.norm(states - ideal, axis=1), epsilon + 3e-13)
        finite_current = -2 * hopping * np.imag(
            states[:, :last_site].conj() * states[:, 1 : last_site + 1]
        )
        reverse = np.maximum(-finite_current, 0).sum(axis=1)
        assert max(reverse) <= epsilon + 3e-13
        if last_site == 25:
            assert deadline * epsilon < 9.1e-8
            print(f"L=25: probability of any reverse jump through x=10 is <= {deadline*epsilon:.4g}.")
        cases += len(times)
    return cases


def main():
    cases = (
        check_exact_currents()
        + check_tag_record()
        + check_ballistic_clock()
        + check_finite_reverse_bound()
    )
    print(f"{cases} cases passed (link currents, tag readout, clock limit, and finite retention).")


if __name__ == "__main__":
    main()
