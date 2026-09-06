"""Check candidate bounds for imperfect survival of a pure system state.

All logarithms are natural. This is numerical stress testing, not a proof or
an independent review. The accompanying note supplies the mathematical proof.
Run: python3 record-survival/verify_record_survival.py
"""

from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, minimize


RNG = np.random.default_rng(20260905)
PAULI = np.array([
    [[0, 1], [1, 0]],
    [[0, -1j], [1j, 0]],
    [[1, 0], [0, -1]],
], dtype=complex)
I2 = np.eye(2, dtype=complex)


def herm(a):
    return (a + a.conj().T) / 2


def opnorm(a):
    return float(np.linalg.norm(a, 2))


def entropy(rho):
    e = np.linalg.eigvalsh(herm(rho))
    assert e.min() > -2e-9
    e = np.clip(e, 0, 1)
    e = e[e > 1e-15]
    return float(-np.dot(e, np.log(e)))


def h(p):
    if p <= 0 or p >= 1:
        return 0.0
    return float(-p * np.log(p) - (1-p) * np.log1p(-p))


def inv_h(s):
    if s <= 0:
        return 0.0
    assert s < np.log(2)
    return float(brentq(lambda p: h(p)-s, 0, .5, xtol=1e-14))


def partial_g(a, m, d):
    return np.trace(a.reshape(m, d, m, d), axis1=1, axis2=3)


def apply_channel(w, sigma, m, d):
    return herm(partial_g(w @ sigma @ w.conj().T, m, d))


def random_unitary(n):
    a = RNG.normal(size=(n, n)) + 1j*RNG.normal(size=(n, n))
    q, r = np.linalg.qr(a)
    phase = np.diag(r).copy()
    phase /= np.abs(phase)
    return q * phase.conj()


def random_state(n, pure=False):
    a = RNG.normal(size=(n, 1 if pure else n))
    a = a + 1j*RNG.normal(size=a.shape)
    rho = a @ a.conj().T
    return rho / np.trace(rho)


def projector_error(w, phi, m, d):
    p = np.outer(phi, phi.conj())
    r = np.kron(p, np.eye(d))
    q = w @ w.conj().T
    error = opnorm(q-r)
    leakage = np.linalg.eigvalsh(herm(w.conj().T @ (np.eye(m*d)-r) @ w))[-1]
    assert abs(error**2 - leakage) < 3e-9
    return error, r


def entropy_certificate(w, m):
    """Optimize over *all* qubit inputs; also compute a dual upper bound.

    A finite random sample never certifies the all-environment hypothesis.
    For tau > 0, lambda_max(Lambda^*(-log tau)) bounds every output entropy.
    Thus optimizer accuracy is not silently treated as proof of a maximum.
    """
    d = 2
    base = apply_channel(w, I2/2, m, d)
    linear = np.array([apply_channel(w, p/2, m, d) for p in PAULI])

    def objective(r):
        tau = herm(base + np.einsum('i,ijk->jk', r, linear))
        ev, vec = np.linalg.eigh(tau)
        if ev.min() < -1e-8:
            return 1e6, np.zeros(3)
        ev = np.maximum(ev, 1e-15)
        log_tau = (vec*np.log(ev)) @ vec.conj().T
        value = float(np.dot(ev, np.log(ev)))
        gradient = np.array([np.trace(a @ log_tau).real for a in linear])
        return value, gradient

    candidates = []
    for start in [np.zeros(3), np.array([0., 0., .7]), np.array([.4, -.3, 0.])]:
        result = minimize(objective, start, jac=True, method='SLSQP',
                          constraints=[{'type': 'ineq',
                                        'fun': lambda r: 1-np.dot(r, r),
                                        'jac': lambda r: -2*r}],
                          options={'ftol': 1e-13, 'maxiter': 600})
        r = result.x / max(1.0, np.linalg.norm(result.x))
        candidates.append((objective(r)[0], r, bool(result.success)))
    _, r, success = min(candidates, key=lambda x: x[0])
    tau = herm(base + np.einsum('i,ijk->jk', r, linear))
    # An entropy optimum can have eigenvalues too small for a stable logarithm.
    # A full-support output still supplies a valid dual upper bound; using it
    # trades some tightness for a numerically meaningful certificate.
    tau = herm((1-1e-4)*tau + 1e-4*base)
    ev, vec = np.linalg.eigh(tau)
    assert ev.min() > 1e-14, 'Need support-restricted logarithm for this case.'
    minus_log_tau = (vec*(-np.log(ev))) @ vec.conj().T
    dual = herm(w.conj().T @ np.kron(minus_log_tau, I2) @ w)
    upper = float(np.linalg.eigvalsh(dual)[-1]) + 2e-10
    lower = entropy(tau)
    assert upper >= lower - 1e-10
    assert upper < np.log(2)
    phi = vec[:, -1]
    err, _ = projector_error(w, phi, m, d)
    assert err**2 <= inv_h(upper) + 2e-9
    return phi, err, lower, upper, success


def sharp_isometry(d, theta):
    """Restriction of a full unitary rotating |0,0> and |1,1>."""
    u = np.eye(2*d, dtype=complex)
    i, j = 0, d+1
    c, s = np.cos(theta), np.sin(theta)
    u[i, i] = u[j, j] = c
    u[j, i], u[i, j] = s, -s
    assert opnorm(u.conj().T @ u - np.eye(2*d)) < 1e-12
    return u[:, :d]


def main():
    result = {'status': 'candidate_argument_numerically_checked',
              'seed': 20260905, 'logarithm': 'natural',
              'independent_review': False, 'priority_established': False}
    sharp = []
    max_sharp_error = 0.0
    for d in [2, 3, 8, 32]:
        for theta in [.01, .1, .35, .7]:
            w = sharp_isometry(d, theta)
            q = np.sin(theta)**2
            exact_s = h(q)
            err, _ = projector_error(w, np.array([1., 0.]), 2, d)
            max_sharp_error = max(max_sharp_error, abs(err**2-inv_h(exact_s)))
            assert abs(err**2-q) < 2e-12
            # |0><0| attains the maximal entropy, proved in the note.
            sigma = np.zeros((d, d), complex)
            sigma[0, 0] = 1
            assert abs(entropy(apply_channel(w, sigma, 2, d))-exact_s) < 2e-12
            for _ in range(10):
                for pure in [True, False]:
                    sigma = random_state(d, pure)
                    assert entropy(apply_channel(w, sigma, 2, d)) <= exact_s+2e-10
            # The maximally mixed witness has an unavoidable dimension factor.
            tau_bar = apply_channel(w, np.eye(d)/d, 2, d)
            eta_bar = 1-np.linalg.eigvalsh(tau_bar)[-1]
            assert abs(err**2-d*eta_bar) < 1e-11
            sharp.append({'environment_dimension': d, 'theta': theta,
                          'maximum_output_entropy_nats': exact_s,
                          'squared_optimal_projection_error': err**2,
                          'mixed_witness_entropy_nats': entropy(tau_bar)})
    result['sharp_family'] = sharp
    result['max_sharp_bound_residual'] = max_sharp_error

    general = []
    for m in [2, 3, 4]:
        for perturbation in [.03, .15, .4]:
            for trial in range(3):
                d = 2
                a = RNG.normal(size=(m*d, m*d)) + 1j*RNG.normal(size=(m*d, m*d))
                generator = herm(a)
                generator /= opnorm(generator)
                u = expm(-1j*perturbation*generator)
                u = np.kron(random_unitary(m), random_unitary(d)) @ u
                w = u[:, :d] @ random_unitary(d)
                phi, err, low, upper, success = entropy_certificate(w, m)
                eta = inv_h(upper)
                _, r = projector_error(w, phi, m, d)
                qproj = w @ w.conj().T
                for _ in range(12):
                    sigma = random_state(d)
                    tau = apply_channel(w, sigma, m, d)
                    assert entropy(tau) <= upper+2e-9
                    assert 1-np.vdot(phi, tau@phi).real <= eta+2e-9
                    # Direct causal-commutator check, with complex contractions.
                    n = RNG.normal(size=(d, d)) + 1j*RNG.normal(size=(d, d))
                    n /= opnorm(n)
                    ng = np.kron(np.eye(m), n)
                    assert opnorm(qproj@ng-ng@qproj) <= 2*err+2e-9
                # Polar decomposition supplies one environment unitary for all
                # inputs, including inputs entangled with a reference.
                block = np.einsum('i,ijk->jk', phi.conj(), w.reshape(m, d, d))
                left, singular, vh = np.linalg.svd(block)
                vg = left @ vh
                w0 = np.kron(phi[:, None], vg)
                cross = herm(w0.conj().T @ w)
                assert opnorm(w0.conj().T@w-cross) < 1e-9
                assert np.linalg.eigvalsh(cross)[0] >= np.sqrt(1-eta)-2e-9
                ref_state = random_state(d*3, pure=True)
                a1 = np.kron(w, np.eye(3))
                a0 = np.kron(w0, np.eye(3))
                diff = herm(a1@ref_state@a1.conj().T-a0@ref_state@a0.conj().T)
                trace_error = float(np.abs(np.linalg.eigvalsh(diff)).sum())
                assert trace_error <= 2*np.sqrt(eta)+2e-9
                general.append({'system_dimension': m, 'environment_dimension': d,
                                'perturbation': perturbation, 'trial': trial,
                                'entropy_lower': low, 'entropy_dual_upper': upper,
                                'optimization_gap': upper-low,
                                'optimizer_success': success,
                                'projection_error': err, 'bound': float(np.sqrt(eta)),
                                'reference_trace_error': trace_error})
    result['general_channels'] = general

    # Failure of dimension-independent control from the maximally mixed witness.
    mixed_failure = []
    for d in [4, 16, 256, 1000000]:
        mixed_failure.append({'environment_dimension': d,
                              'mixed_witness_entropy_bits': h(1/d)/np.log(2),
                              'mixed_witness_weight_outside_0': 1/d,
                              'optimal_projection_error': 1.0,
                              'all_environment_entropy_bits': 1.0})
    w = sharp_isometry(8, np.pi/2)
    sigma = np.zeros((8, 8), complex)
    sigma[0, 0] = 1
    assert np.allclose(apply_channel(w, sigma, 2, 8), np.diag([0., 1.]))
    for _ in range(12):
        phi = random_unitary(2)[:, 0]
        assert abs(projector_error(w, phi, 2, 8)[0]-1) < 1e-12
    result['mixed_witness_counterexample'] = mixed_failure

    # Pure environment inputs alone are insufficient: SWAP transfers the input.
    swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0],
                     [0, 1, 0, 0], [0, 0, 0, 1]], complex)
    w = swap[:, :2]
    for _ in range(24):
        sigma = random_state(2, pure=True)
        assert entropy(apply_channel(w, sigma, 2, 2)) < 2e-12
    assert abs(entropy(apply_channel(w, I2/2, 2, 2))-np.log(2)) < 1e-12
    assert abs(projector_error(w, np.array([1., 0.]), 2, 2)[0]-1) < 1e-12
    result['pure_only_counterexample'] = {'unitary': 'SWAP',
        'pure_environment_output_entropy': 0.0,
        'mixed_environment_output_entropy_bits': 1.0,
        'optimal_projection_error': 1.0}

    # A rank-one identity operation survives perfectly but produces no record.
    ident = np.eye(4, dtype=complex)
    wi = ident[:, :2]
    assert entropy(apply_channel(wi, I2/2, 2, 2)) < 1e-12
    assert projector_error(wi, np.array([1., 0.]), 2, 2)[0] < 1e-12
    result['survival_is_not_record_creation'] = {
        'unitary': 'identity', 'survival_error': 0.0,
        'environment_output_depends_on_system_input': False,
        'single_outcome_selected_by_this_argument': False}

    result['summary'] = {
        'sharp_cases': len(sharp), 'generic_cases': len(general),
        'all_assertions_passed': True,
        'largest_optimization_gap': max(x['optimization_gap'] for x in general),
        'maximum_projection_bound_excess': max(x['projection_error']-x['bound'] for x in general)}
    target = Path(__file__).with_name('record_survival_results.json')
    target.write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps(result['summary'], indent=2))
    print('Counterexamples:', json.dumps(mixed_failure[-1]))


if __name__ == '__main__':
    main()
