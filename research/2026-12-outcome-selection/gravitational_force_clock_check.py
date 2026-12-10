"""Check gravitational force correlations and a source-echo bound."""

import itertools

import numpy as np


def pulse_fill(switch, start, end):
    return np.clip((end-switch)/(end-start), 0, 1)


def step_checks(rng):
    for _ in range(100):
        switch = rng.uniform(0, 4, size=60)
        weights = rng.dirichlet(np.ones(60))
        sign = rng.choice([-1, 1], size=60)
        times = np.sort(rng.uniform(0, 4, size=4))
        phase = rng.uniform(.05, np.pi/2)
        values = sign[:, None]*(switch[:, None] <= times)
        second = values.T @ (weights[:, None]*values)
        assert np.allclose(second, np.minimum.outer(second.diagonal(), second.diagonal()))
        assert np.isclose(weights @ np.prod(values, axis=1), second[0, 0])
        mapped = np.sin(phase*values)/np.sin(phase)
        assert np.allclose(mapped, values)

        edges = np.sort(rng.uniform(0, 4, size=4))
        early = pulse_fill(switch, *edges[:2])
        late = pulse_fill(switch, *edges[2:])
        q_start = weights @ (switch <= edges[0])
        q_end = weights @ (switch <= edges[1])
        early_response = np.sin(phase*early)/np.sin(phase)
        late_response = np.sin(phase*late)/np.sin(phase)
        cross = weights @ (early_response*late_response)
        assert np.isclose(cross, weights @ early_response)
        assert q_start-1e-14 <= cross <= q_end+1e-14
        difference = weights @ (early_response**2 * (1-early_response**2))
        assert -1e-14 <= difference <= (q_end-q_start)/4+1e-14
    print("100 force-step, finite-phase and finite-window controls passed")


def posterior_tree(likelihoods, prior, outcome_bits):
    likelihoods = np.array(likelihoods)
    records = np.array(outcome_bits)
    positive = np.prod(np.where(records, likelihoods[:, 0], 1-likelihoods[:, 0]), axis=1)
    negative = np.prod(np.where(records, likelihoods[:, 1], 1-likelihoods[:, 1]), axis=1)
    weights = prior*positive+(1-prior)*negative
    return weights, (prior*positive-(1-prior)*negative)/weights


def posterior_checks(rng):
    records = list(itertools.product((0, 1), repeat=6))
    for _ in range(84):
        likelihoods = rng.uniform(.03, .97, size=(6, 2))
        weights, _ = posterior_tree(likelihoods, .5, records)
        histories = np.column_stack(
            [posterior_tree(likelihoods[:j], .5, [x[:j] for x in records])[1]
             for j in range(1, 7)])
        second = histories.T @ (weights[:, None]*histories)
        assert np.allclose(second, np.minimum.outer(second.diagonal(), second.diagonal()))
        quarter = weights @ histories[:, -1]**4
        q = second[-1, -1]
        assert q*q-1e-13 <= quarter < q
        echo = weights @ np.sqrt(1-histories[:, -1]**2)
        assert 1-q <= echo <= np.sqrt(1-q)+1e-13
    print("84 exact Bayes-tree, force-moment and reference-coherence controls passed")


def gaussian_ramsey(covariance, angles):
    signs = np.array(list(itertools.product((-1, 1), repeat=len(angles))))
    directions = signs*angles
    factors = np.prod(signs, axis=1)
    quadratic = np.einsum("ni,ij,nj->n", directions, covariance, directions)
    return (1j**(-len(angles))*np.mean(factors * np.exp(-quadratic/2))).real


def quantum_and_gaussian_checks(rng):
    y = np.array([[0, -1j], [1j, 0]])
    plus = np.array([1, 1])/np.sqrt(2)
    source_ref = np.eye(2).ravel()/np.sqrt(2)
    for _ in range(64):
        angles = rng.uniform(.04, 1.3, 4)
        variances = np.sort(rng.uniform(.01, 1, 4))
        cov = np.minimum.outer(variances, variances)
        a, b = angles[:2]
        expected_pair = np.exp(-(a*a*variances[0]+b*b*variances[1])/2)*np.sinh(
            a*b*variances[0])
        assert np.isclose(gaussian_ramsey(cov[:2, :2], angles[:2]), expected_pair)

        identical = np.full((4, 4), variances[0])
        angle = angles[0]
        damp = angle*angle*variances[0]
        expected_four = (3-4*np.exp(-2*damp)+np.exp(-8*damp))/8
        assert np.isclose(gaussian_ramsey(identical, np.full(4, angle)), expected_four)

        # Coherent gravitational force controlled by a stationary source label.
        state = source_ref
        for _ in range(2):
            state = np.kron(state, plus)
        spin = np.tile(np.repeat([1, -1], 4), 2)
        first = np.tile(np.repeat([1, -1], 2), 4)
        second = np.tile([1, -1], 8)
        unitary = np.exp(-.5j*spin*(a*first+b*second))
        output = unitary*state
        measured = np.vdot(output, np.kron(np.eye(4), np.kron(y, y)) @ output)
        assert np.isclose(measured, np.sin(a)*np.sin(b))
        assert np.isclose(np.linalg.norm(unitary.conj()*output-state), 0, atol=1e-14)
    print("64 finite-angle Gaussian and coherent-force reversal controls passed")


def example():
    angle = np.pi/4
    coverage = np.array([.1, .15, .25, .4])
    gaussian = gaussian_ramsey(np.minimum.outer(coverage, coverage), np.full(4, angle))
    print(f"Four-probe raw contrast: single switch {np.sin(angle)**4*coverage[0]:.7g}, "
          f"matched Gaussian {gaussian:.7g}")
    probability, duration = .75, 1e-6
    acceleration_scale = 6.67430e-11*92.1e-6/(2.4e-3)**2
    resolved = acceleration_scale/2
    cs_mass, arm_gap = 2.2069465e-25, 100e-6
    angle_estimate = cs_mass*arm_gap*resolved*duration/1.054571817e-34
    print(f"Illustrative acceleration half-contrast {resolved:.7g} m/s^2")
    print(f"At q={probability:g}, classical sharp-record echo visibility <= {1-probability:g}")
    print(f"Ideal Cs phase over 1 us at that acceleration: {angle_estimate:.7g} rad")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    step_checks(rng)
    posterior_checks(rng)
    quantum_and_gaussian_checks(rng)
    example()
