"""Independent finite-dimensional checks for the emission-selector audit.

All examples are mathematical checks, not experimental simulations.  If present,
the separately retrieved Henke et al. Figure 4a MAT file is analyzed read-only.
"""
import json
from pathlib import Path

import numpy as np
from scipy.io import loadmat
from scipy.optimize import minimize_scalar

ROOT = Path(__file__).resolve().parents[1]
RNG = np.random.default_rng(482391)


def invsqrt(a):
    w, v = np.linalg.eigh((a + a.conj().T) / 2)
    good = w > 1e-12
    return (v[:, good] / np.sqrt(w[good])) @ v[:, good].conj().T


def block_s(rho):
    n = rho.shape[0] // 2
    a, x, b = rho[:n, :n], rho[:n, n:], rho[n:, n:]
    return float(np.linalg.svd(invsqrt(a) @ x @ invsqrt(b), compute_uv=False)[0])


def undo(rho, survival):
    n = rho.shape[0] // 2
    result = rho.copy()
    result[:n, n:] /= survival
    result[n:, :n] /= survival
    return result


def random_rho(n, rank=None):
    rank = n if rank is None else rank
    z = RNG.normal(size=(n, rank)) + 1j * RNG.normal(size=(n, rank))
    r = z @ z.conj().T
    return r / np.trace(r)


def branch_event_max(s, p):
    pmax = max(p, 1 - p)
    pmin = min(p, 1 - p)
    if s <= np.sqrt(pmin / pmax):
        return 1 - 2 * s * np.sqrt(p * (1 - p))
    return pmax * (1 - s * s)


def main():
    result = {}
    # Direct Schur-multiplier spectrum vs independent scalar criterion.
    for _ in range(5000):
        a, b = RNG.uniform(-1.2, 1.2, 2)
        c = np.array([[1, a, a], [a, 1, b], [a, b, 1]])
        predicted = -1 <= b <= 1 and 2 * a * a <= 1 + b
        assert predicted == (np.linalg.eigvalsh(c).min() >= 0)
    result['unphysical_no_emission_coherence_eigenvalues'] = np.linalg.eigvalsh(
        [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    ).tolist()
    # Explicit Kraus update versus the echo formula, including unequal branches.
    echo_error = 0.0
    for _ in range(2000):
        q, c, p = RNG.random(3)
        phases = np.exp(2j * np.pi * RNG.random(3))
        psi = np.sqrt([1 - q, q * p, q * (1 - p)]) * phases
        rho = np.outer(psi, psi.conj())
        kraus = [np.diag([1, np.sqrt(1-c), np.sqrt(1-c)]),
                 np.diag([0, np.sqrt(c), 0]),
                 np.diag([0, 0, np.sqrt(c)])]
        output = sum(k @ rho @ k.conj().T for k in kraus)
        numerical = float(np.vdot(psi, output @ psi).real)
        formula = (1 - q + q * np.sqrt(1-c))**2 + c*q*q*(p*p+(1-p)**2)
        echo_error = max(echo_error, abs(numerical - formula))
        assert abs(sum(np.trace(k @ rho @ k.conj().T) for k in kraus[1:]).real-c*q) < 1e-12
    result['echo_max_abs_error_2000_cases'] = echo_error
    # Sharp boundary: direct deconvolution eigenvalues on either side of s.
    min_boundary = 0.0
    for _ in range(1000):
        rho = random_rho(4, 6)
        s = block_s(rho)
        at_boundary = np.linalg.eigvalsh(undo(rho, s)).min()
        min_boundary = min(min_boundary, float(at_boundary))
        assert abs(at_boundary) < 1e-10
        assert np.linalg.eigvalsh(undo(rho, s * .99)).min() < 0
        assert np.linalg.eigvalsh(undo(rho, (1+s)/2)).min() > -1e-11
    result['block_boundary_min_eigenvalue_1000_cases'] = min_boundary
    # Independent scalar minimization for nonuniform exclusive jump rates.
    branch_error = 0.0
    for _ in range(1000):
        s, p = RNG.uniform(.01, .99, 2)
        fun = lambda u: p*u + (1-p)*s*s/u
        opt = minimize_scalar(fun, bounds=(s*s, 1), method='bounded', options={'xatol': 1e-14})
        numerical = 1 - min(opt.fun, fun(s*s), fun(1))
        branch_error = max(branch_error, abs(numerical-branch_event_max(s,p)))
    result['branch_rate_optimization_max_abs_error'] = branch_error
    # Product-Kraus Bell instrument bound by direct Bell amplitudes.
    zero, one = np.eye(2)
    bell = np.array([(np.kron(zero, zero)+np.kron(one, one))/np.sqrt(2),
                     (np.kron(zero, zero)-np.kron(one, one))/np.sqrt(2),
                     (np.kron(zero, one)+np.kron(one, zero))/np.sqrt(2),
                     (np.kron(zero, one)-np.kron(one, zero))/np.sqrt(2)])
    max_parity = 0.0
    for _ in range(10000):
        a, b = RNG.normal(size=(2,2,2)) + 1j*RNG.normal(size=(2,2,2))
        k = np.kron(a, b)
        weights = np.einsum('ij,ij->i', (bell @ k.T).conj(), bell @ k.T).real
        t = weights.sum()/4
        f = sum(abs(np.vdot(v,k@v))**2 for v in bell)/4
        success = max(weights[:2].sum(), weights[2:].sum())/4
        max_parity = max(max_parity, (f+success)/t)
        assert f+success <= 1.5*t+1e-12
    result['max_product_kraus_S_plus_F_10000_cases'] = max_parity
    # Reproduce a real published mean state, with deterministic sensitivity probes.
    source = ROOT/'data/henke_mean_state.json'
    if source.exists():
        data = json.loads(source.read_text())
        rho = np.array(data['rho_re'])+1j*np.array(data['rho_im'])
        s = block_s(rho)
        p = float(np.trace(rho[:2,:2]).real)
        spectral = np.linalg.eigvalsh(rho)
        source_result = {
            's':s,'uniform_cmax':1-s,'branch_dependent_event_max':branch_event_max(s,p),
            'rho_spectrum':spectral.tolist(),
            'A_spectrum':np.linalg.eigvalsh(rho[:2,:2]).tolist(),
            'B_spectrum':np.linalg.eigvalsh(rho[2:,2:]).tolist(),
            'A_condition':float(np.linalg.cond(rho[:2,:2])),
            'B_condition':float(np.linalg.cond(rho[2:,2:])),
            'A_population':p,
            'depolarization_sensitivity':[],
            'deconvolution_min_eigenvalues':[]
        }
        for eps in [0,.001,.005,.01,.02,.05,.1]:
            candidate=(1-eps)*rho+eps*np.eye(4)/4
            source_result['depolarization_sensitivity'].append({
                'depolarizing_fraction':eps,
                'trace_distance':float(np.abs(np.linalg.eigvalsh(candidate-rho)).sum()/2),
                'uniform_cmax':1-block_s(candidate)})
        for c in [0,.04,1-s,.05,.1,.27]:
            source_result['deconvolution_min_eigenvalues'].append({
                'attempted_c':c,'min_eigenvalue':float(np.linalg.eigvalsh(undo(rho,1-c)).min())})
        result['published_mean_state_not_confidence_limit']=source_result
    output=ROOT/'results/independent/adversarial_emission_results.json'
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
