#!/usr/bin/env python3
"""Checks for the normal-state / self-adjoint observable stability construction.

Run: python3 verify_event_stability.py
Dependencies: numpy, scipy. Output: event_stability_results.json.

These checks exercise finite matrices, Fourier constants, and failure controls.
They do not numerically prove the theorem for arbitrary von Neumann algebras;
that argument is supplied separately in event_structure_note.md.
"""

from __future__ import annotations

import json
import math
from pathlib import Path

import numpy as np
from scipy.integrate import quad
from scipy.linalg import block_diag


C0 = 12 * math.log(2) / math.pi
BOUND_CONSTANT = C0 + 4
RNG = np.random.default_rng(20260905)


def trace_norm(a):
    return float(np.linalg.svd(a, compute_uv=False).sum())


def op_norm(a):
    return float(np.linalg.norm(a, 2))


def cutoff(z):
    """Characteristic function of k_delta, with z = frequency/delta."""
    z = np.abs(np.asarray(z, dtype=float))
    out = np.zeros_like(z)
    inner = z <= 0.5
    outer = (z > 0.5) & (z < 1)
    out[inner] = 1 - 6*z[inner]**2 + 6*z[inner]**3
    out[outer] = 2*(1-z[outer])**3
    return out


def base_kernel(t):
    return 3/(2*math.pi) * np.sinc(t/math.pi)**4


def verify_fourier_kernel():
    # Integrate in bounded periods, retaining rigorous envelope tail bounds.
    endpoint = 256 * math.pi
    intervals = [(j*math.pi, (j+1)*math.pi) for j in range(256)]

    def integrate(f):
        return 2*sum(quad(f, a, b, epsabs=1e-12, epsrel=1e-12)[0]
                     for a, b in intervals)

    mass = integrate(base_kernel)
    moment = integrate(lambda t: t*base_kernel(t))
    mass_tail = 1/(math.pi*endpoint**3)
    moment_tail = 3/(2*math.pi*endpoint**2)
    exact_moment = 3*math.log(2)/math.pi
    assert abs(mass-1) <= mass_tail + 2e-11
    assert abs(moment-exact_moment) <= moment_tail + 2e-11
    checks = []
    for freq in [0.0, 0.5, 2.0, 3.5, 4.0, 5.0]:
        numerical = integrate(lambda t: math.cos(freq*t)*base_kernel(t))
        exact = float(cutoff(freq/4))
        assert abs(numerical-exact) <= mass_tail + 2e-10
        checks.append(dict(frequency=freq, numerical=numerical, exact=exact))
    return dict(normalization=mass, normalization_tail_bound=mass_tail,
                first_absolute_moment=moment, exact_first_moment=exact_moment,
                moment_tail_bound=moment_tail, fourier_checks=checks,
                scaled_first_moment_constant=C0)


def best_shift(eigenvalues, weights, width, collar):
    """Exact piecewise-constant minimization over shifts for a finite spectrum."""
    endpoints = np.concatenate(([0.0, width],
        np.mod(eigenvalues-collar/2, width),
        np.mod(eigenvalues+collar/2, width)))
    endpoints = np.unique(endpoints)
    best = None
    integral = 0.0
    for left, right in zip(endpoints[:-1], endpoints[1:]):
        if right <= left:
            continue
        shift = (left+right)/2
        position = np.mod(eigenvalues-shift, width)
        bad = (position < collar/2) | (position >= width-collar/2)
        mass = float(weights[bad].sum())
        integral += (right-left)*mass
        if best is None or mass < best[0]:
            best = (mass, shift, bad)
    assert best is not None
    assert abs(integral/width - collar/width) < 3e-9
    assert best[0] <= collar/width + 3e-9
    return best


def construct(x, rho, name):
    eigenvalues, u = np.linalg.eigh(x)
    r = u.conj().T @ rho @ u
    epsilon = trace_norm(x@rho-rho@x)
    assert 0 < epsilon < 1, (name, epsilon)
    width = epsilon**0.25
    collar = epsilon**0.75
    factors = cutoff((eigenvalues[:, None]-eigenvalues[None, :])/collar)
    smoothed = r*factors
    weights = np.real(np.diag(r))
    q, shift, bad = best_shift(eigenvalues, weights, width, collar)
    labels = np.floor((eigenvalues-shift)/width).astype(int)
    rounded = np.clip(shift+(labels+0.5)*width, -1, 1)
    same_bin = labels[:, None] == labels[None, :]
    corrected = smoothed*same_bin  # Full pinching; NO postselection.
    p = np.diag((~bad).astype(float))
    good_state = p@smoothed@p

    # The Fourier cutoff removes every coherence between separated good cores.
    good_cross = (~bad)[:, None] & (~bad)[None, :] & (~same_bin)
    assert np.max(np.abs(smoothed[good_cross]), initial=0) < 3e-10
    assert trace_norm(good_state-good_state*same_bin) < 3e-9

    smooth_error = trace_norm(smoothed-r)
    pinch_error = trace_norm(corrected-smoothed)
    state_error = trace_norm(corrected-r)
    observable_error = float(np.max(np.abs(rounded-eigenvalues)))
    assert smooth_error <= C0*epsilon/collar + 3e-9
    assert trace_norm(smoothed-good_state) <= 2*math.sqrt(max(q, 0)) + 3e-9
    assert pinch_error <= 4*math.sqrt(max(q, 0)) + 3e-9
    assert state_error <= C0*epsilon/collar + 4*math.sqrt(max(q, 0)) + 3e-9
    assert state_error <= BOUND_CONSTANT*epsilon**0.25 + 3e-9
    assert observable_error <= width/2 + 3e-10
    assert np.linalg.eigvalsh(smoothed).min() > -3e-10
    assert np.linalg.eigvalsh(corrected).min() > -3e-10
    assert abs(np.trace(corrected)-1) < 3e-10
    # Preserves the full distribution of X in finite dimension, not just bins.
    assert np.max(np.abs(np.diag(corrected)-np.diag(r))) < 3e-10
    assert np.linalg.eigvalsh(factors).min() > -3e-9

    # Check in the original basis independently of the construction's basis.
    xprime = (u*rounded)@u.conj().T
    rhoprime = u@corrected@u.conj().T
    residual = trace_norm(xprime@rhoprime-rhoprime@xprime)
    assert residual < 3e-9
    assert abs(trace_norm(rhoprime-rho)-state_error) < 3e-9
    return dict(name=name, dimension=len(x), epsilon=epsilon,
                bin_width=width, spectral_collar=collar, shift=shift,
                collar_mass=q, collar_mass_bound=collar/width,
                smoothing_error=smooth_error, pinching_error=pinch_error,
                state_error=state_error,
                state_error_bound=min(2.0, BOUND_CONSTANT*epsilon**0.25),
                observable_error=observable_error,
                observable_error_bound=width/2, commutator_residual=residual,
                normalization=float(np.trace(corrected).real))


def random_unitary(d):
    q, r = np.linalg.qr(RNG.normal(size=(d, d))+1j*RNG.normal(size=(d, d)))
    phases = np.diag(r)
    return q*(phases/np.abs(phases))


def finite_cases():
    cases = []
    for d in [2, 3, 8, 16, 32, 64]:
        for eta in [1e-6, 1e-3, 0.03, 0.2]:
            for repeat in range(2):
                a = RNG.normal(size=(d, d))+1j*RNG.normal(size=(d, d))
                dense = a@a.conj().T
                dense /= np.trace(dense)
                diagonal = np.diag(np.diag(dense))
                rho = (1-eta)*diagonal+eta*dense
                spectrum = np.sort(RNG.uniform(-1, 1, d))
                u = random_unitary(d)
                x = (u*spectrum)@u.conj().T
                rho = u@rho@u.conj().T
                cases.append(construct(x, rho, f'random_{d}_{eta}_{repeat}'))

    # Near-degenerate coherent pure states: small commutator with large coherence.
    plus = np.ones((2, 2))/2
    for gap in [1e-4, 1e-8, 1e-12]:
        cases.append(construct(np.diag([-gap/2, gap/2]), plus,
                               f'near_degenerate_{gap}'))

    # Dense spectrum with short-range coherence: exercises nonzero collar weight.
    d = 128
    r = (np.eye(d)+0.4*np.eye(d, k=1)+0.4*np.eye(d, k=-1))/d
    cases.append(construct(np.diag(np.linspace(-1, 1, d)), r, 'dense_spectrum'))

    # Finite direct-sum algebra. Construction remains in its original blocks.
    x = block_diag(np.diag([-0.8, -0.799, -0.2]), np.diag([0.1, 0.102]))
    rho = block_diag(0.6*(0.9*np.eye(3)/3+0.1*np.ones((3, 3))/3),
                     0.4*(0.9*np.eye(2)/2+0.1*np.ones((2, 2))/2))
    cases.append(construct(x, rho, 'direct_sum_algebra'))
    return cases


def failure_controls():
    plus = np.ones((2, 2))/2
    gap = 1e-10
    x = np.diag([-gap/2, gap/2])
    naive = np.diag(np.diag(plus))
    assert trace_norm(x@plus-plus@x) < 2e-10
    assert abs(trace_norm(naive-plus)-1) < 1e-12

    # A sharp cutoff in frequency need not be a positive map.
    spectrum = np.array([-0.75, 0, 0.75])
    invalid_kernel = (np.abs(spectrum[:, None]-spectrum[None, :]) < 1).astype(float)
    invalid_state = invalid_kernel/3
    minimum = float(np.linalg.eigvalsh(invalid_state).min())
    assert minimum < -0.1

    # Omitting full pinching leaves cross-bin coherence near a boundary.
    width, collar = 0.2, 0.01
    spectral = np.array([-collar/8, collar/8])
    smoothed = plus*cutoff((spectral[:, None]-spectral[None, :])/collar)
    rounded = np.diag([-width/2, width/2])
    no_pinching = trace_norm(rounded@smoothed-smoothed@rounded)
    assert no_pinching > 0.1

    # Ordinary matrix operator norm cannot replace the predual/trace norm input.
    rho = np.kron(plus, np.eye(128)/128)
    observable = np.kron(np.diag([-1., 1.]), np.eye(128))
    comm = observable@rho-rho@observable
    small_op = op_norm(comm)
    large_predual = trace_norm(comm)
    assert small_op < 0.01 and abs(large_predual-2) < 1e-10

    # Centralizer membership is insufficient for an actual unique event.
    z = np.diag([1., -1.])
    pauli_x = np.array([[0., 1.], [1., 0.]])
    maximally_mixed = np.eye(2)/2
    assert trace_norm(z@maximally_mixed-maximally_mixed@z) == 0
    assert op_norm(z@pauli_x-pauli_x@z) == 2
    return dict(fixed_boundary_error=trace_norm(naive-plus),
                fixed_boundary_input_commutator=trace_norm(x@plus-plus@x),
                nonpositive_sharp_frequency_cutoff_min_eigenvalue=minimum,
                omitted_pinching_commutator=no_pinching,
                diluted_commutator_operator_norm=small_op,
                diluted_commutator_predual_norm=large_predual,
                compatible_but_unselected_probabilities=[0.5, 0.5],
                centralizer_is_not_its_center=True)


def main():
    kernel = verify_fourier_kernel()
    cases = finite_cases()
    controls = failure_controls()
    results = dict(status='ALL ASSERTIONS PASSED', seed=20260905,
                   theorem_scope='bounded self-adjoint observable; normal state; arbitrary von Neumann algebra',
                   numerical_scope='finite matrices and Fourier integration only',
                   state_bound_constant=BOUND_CONSTANT, case_count=len(cases),
                   kernel=kernel, cases=cases, negative_controls=controls,
                   max_commutator_residual=max(c['commutator_residual'] for c in cases),
                   nonzero_collar_cases=sum(c['collar_mass'] > 1e-12 for c in cases))
    path = Path(__file__).with_name('event_stability_results.json')
    path.write_text(json.dumps(results, indent=2)+'\n')
    print(json.dumps({k: results[k] for k in ['status', 'case_count',
        'state_bound_constant', 'max_commutator_residual', 'nonzero_collar_cases']}, indent=2))
    print(json.dumps(dict(near_degenerate=[c for c in cases if c['name'].startswith('near_degenerate')],
                          dense_spectrum=[c for c in cases if c['name']=='dense_spectrum'],
                          negative_controls=controls), indent=2))


if __name__ == '__main__':
    main()
