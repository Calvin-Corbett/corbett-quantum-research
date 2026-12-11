"""Verify the finite stopped-clock detector and its unread collapse echo."""

import itertools

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import beta, betainc, comb


def model(detection_channels, clock_channels):
    """Construct the active graph for one chosen eigenvalue of the source."""
    total = detection_channels + clock_channels
    nodes = []
    for level in range(total + 1):
        if level <= clock_channels:
            nodes.append((level, -1))
        nodes.extend((level, mark) for mark in range(min(level, clock_channels + 1)))
    index = {node: pos for pos, node in enumerate(nodes)}
    hamiltonian = np.eye(len(nodes)) * total / 2
    transitions = []
    for level, mark in nodes:
        if level == total:
            continue
        parent = index[level, mark]
        scale = -np.sqrt((level + 1) * (total - level)) / 2
        if mark < 0:
            children = [(level, detection_channels / (total - level))]
            if level < clock_channels:
                children.append((-1, (clock_channels - level) / (total - level)))
        else:
            children = [(mark, 1.0)]
        for next_mark, weight in children:
            child = index[level + 1, next_mark]
            hop = scale * np.sqrt(weight)
            hamiltonian[parent, child] = hamiltonian[child, parent] = hop
            transitions.append((parent, child, weight))
    return hamiltonian, np.array(nodes), np.array(transitions)


def bin_probability(detectors, clocks, m, click_cdf_parameter):
    orders = m + 1, detectors + clocks - m
    return (detectors * comb(clocks, m) * beta(*orders)
            * betainc(*orders, click_cdf_parameter))


def verify_graph(detectors, clocks, times):
    matrix, nodes, edges = model(detectors, clocks)
    total = detectors + clocks
    levels, marks = nodes.T
    phase = (-1.0) ** levels
    roots = np.eye(len(nodes))[:, 0]
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    assert eigenvalues[0] > -1e-12 and eigenvalues[-1] < total + 1e-12
    root_weights = np.abs(eigenvectors[0])**2
    energy_weights = np.array([
        root_weights[np.isclose(eigenvalues, energy, atol=1e-11, rtol=0)].sum()
        for energy in range(total + 1)
    ])
    assert np.allclose(energy_weights, comb(total, np.arange(total+1)) / 2**total,
                       atol=1e-12)
    assert np.allclose(phase[:, None] * matrix * phase[None, :],
                       total * np.eye(len(nodes)) - matrix, atol=1e-13)
    parent, child = edges[:, :2].astype(int).T
    hop = matrix[child, parent]
    largest = 0.0
    for t in times:
        forward = expm(-1j * t * matrix)
        final = forward @ roots
        p = np.sin(t / 2)**2
        actual = np.abs(final)**2
        assert np.allclose(actual[marks < 0].sum(), (1-p)**detectors, atol=1e-12)
        for m in range(clocks + 1):
            expected = bin_probability(detectors, clocks, m, p)
            largest = max(largest, abs(actual[marks == m].sum() - expected))
        internal_flux = 2 * np.imag(final[child].conj() * hop * final[parent])
        expected_flux = (np.tan(t / 2) * (total - levels[parent])
                         * edges[:, 2] * actual[parent])
        largest = max(largest, float(np.max(np.abs(internal_flux - expected_flux))))
        assert internal_flux.min() > -1e-12
        for reverse_fraction in (0.2, 0.54, 0.88):
            reversed_state = expm(-1j * t * reverse_fraction * matrix) @ (phase * final)
            reverse_flux = 2 * np.imag(
                reversed_state[child].conj() * hop * reversed_state[parent]
            )
            assert reverse_flux.max() < 1e-12
        echoed = phase * (forward @ (phase * final))
        assert np.allclose(echoed, np.exp(-1j * t * total) * roots, atol=1e-12)
    for m in range(clocks + 1):
        newborn = int(np.flatnonzero((levels == m + 1) & (marks == m))[0])
        dt = 2e-5
        popped_back = np.abs(expm(-1j * dt * matrix)[marks < 0, newborn])**2
        expected = detectors * (m+1) / 4
        assert abs(popped_back.sum() / dt**2 - expected) < 1e-7
    return largest


def simulate_echo(detectors, clocks, p_cut, runs, rng):
    # Independent token-flip times have uniform sin^2(t/2) coordinates.
    click_p = rng.random((runs, detectors)).min(axis=1)
    counts = (rng.random((runs, clocks)) < click_p[:, None]).sum(axis=1)
    clicked = click_p <= p_cut
    j = rng.random(runs) < 0.5
    # Output diagnostic Bell test on a fresh analyzer after the graph resets to ready.
    phase_coin = rng.random(runs) < 0.5
    # Calibrate the full sharp law and a count-dependent sharp law.
    full = (clicked & phase_coin).mean()
    fractions = np.linspace(.2,.9,clocks + 1)
    selected = clicked & (rng.random(runs) < fractions[counts])
    partial = (selected & phase_coin).mean()
    expected = .5 * sum(
        fraction * bin_probability(detectors, clocks, m, p_cut)
        for m, fraction in enumerate(fractions)
    )
    unchanged_labels = sum((j&clicked))/runs
    assert abs(unchanged_labels-(1-(1-p_cut)**detectors)/2) < .0045
    assert abs(full-(1-(1-p_cut)**detectors)/2) < .0045
    assert abs(partial-expected) < .0045
    return (1-full, 1-partial, 1-expected)


def main():
    shape = ((1, 0), (1, 1), (1, 4), (2, 3), (3, 6), (4, 8))
    times = (0.11, 0.44, 1.05, np.pi/2, 2.36, 2.92)
    maximum = max(verify_graph(detectors, clocks, times) for detectors, clocks in shape)
    assert maximum < 2e-11
    print(f"{len(shape)*len(times)} graph, current and echo checks; maximum error {maximum:.4g}")
    for detectors, clocks, p in itertools.product((1, 2, 4), (0, 2, 6), (0.2, 0.5, 0.8)):
        for m in range(clocks+1):
            def integrand(z):
                return (detectors * comb(clocks, m) * z**m
                        * (1-z)**(detectors+clocks-m-1))
            exact = quad(integrand, 0, p, epsabs=1e-13)[0]
            assert abs(exact - bin_probability(detectors, clocks, m, p)) < 2e-12
    print("99 independent timestamp integrations verified")
    for detectors, clocks in shape:
        for input_p in (.16, .42, .82):
            efficiencies = (.2 + .7 / (clocks + 1)) * np.arange(1, clocks + 2) / (clocks + 1)
            def timing_loss(hold):
                return sum(
                    effect * bin_probability(detectors, clocks, m, hold)
                    for m, effect in enumerate(efficiencies)
                )
            step = 1e-5
            numeric = (timing_loss(input_p + step) - timing_loss(input_p - step)) / (2*step)
            rate = detectors * (1-input_p)**(detectors-1)
            analytic = rate * sum(
                effect * comb(clocks, m) * input_p**m * (1-input_p)**(clocks-m)
                for m, effect in enumerate(efficiencies)
            )
            assert abs(numeric - analytic) < 2e-8
    print("18 count-dependent echo derivative checks verified")
    rng = np.random.default_rng(20261210)
    for detectors, clocks, p in ((1, 1, .5), (1, 4, .5), (3, 6, .5)):
        print("A, B, p:", (detectors, clocks, p), "echo fidelities:",
              simulate_echo(detectors, clocks, p, 200000, rng))


if __name__ == "__main__":
    main()
