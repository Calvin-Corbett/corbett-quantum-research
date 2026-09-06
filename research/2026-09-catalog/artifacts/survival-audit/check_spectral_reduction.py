"""Targeted audit checks; numerical evidence, not independent or formal review."""
import json
from pathlib import Path
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(6052026)

def projector(v):
    return np.outer(v, v.conj())

def run_case(n, k):
    base = np.eye(n, dtype=complex)[:, 0]
    states = []
    for j in range(k):
        v = base + 0.17*(rng.normal(size=n)+1j*rng.normal(size=n))
        v /= np.linalg.norm(v)
        a = rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
        mixed = a@a.conj().T
        mixed /= np.trace(mixed)
        states.append(0.9*projector(v)+0.1*mixed)
    states = np.array(states)
    def value_grad(weights):
        vals, vecs = np.linalg.eigh(np.einsum('k,kij->ij',weights,states))
        v = vecs[:,-1]
        return float(vals[-1]), np.einsum('i,kij,j->k',v.conj(),states,v).real.copy()
    out = minimize(lambda w: value_grad(w),np.ones(k)/k,jac=True,
                   method='SLSQP',bounds=[(0,1)]*k,
                   constraints={'type':'eq','fun':lambda w: w.sum()-1,
                                'jac':lambda w: np.ones(k)},
                   options={'ftol':1e-13,'maxiter':1000})
    # Normalize feasibility, then calculate an upper bound and a pure-witness
    # lower bound on the true optimum; do not trust the success flag alone.
    weights = np.maximum(out.x,0)
    weights /= weights.sum()
    upper, overlaps = value_grad(weights)
    lower = float(min(overlaps))
    gap = upper-lower
    assert lower > 0.5
    assert -1e-10 <= gap <= 2e-6, (n,k,gap,out.success,out.message,weights)
    return {'dimension':n,'vertices':k,'optimizer_success':bool(out.success),
            'lower_bound':lower,'upper_bound':upper,'gap':gap}

cases = [run_case(n,k) for n in [2,3,5,8] for k in [3,7,12]]
# Near the entropy threshold, two pure states have an exact bisector solution.
threshold = []
for overlap in [0.5,0.1,0.001,0.00001]:
    u = np.array([1.0,0.0])
    v = np.array([overlap,np.sqrt(1-overlap**2)])
    rho = (projector(u)+projector(v))/2
    phi = (u+v)/np.linalg.norm(u+v)
    mu = (1+overlap)/2
    achieved = min(abs(phi@u)**2,abs(phi@v)**2)
    assert abs(achieved-mu)<1e-12
    assert abs(np.linalg.eigvalsh(rho)[-1]-mu)<1e-12
    threshold.append({'overlap':overlap,'mu':mu,'pure_witness_value':float(achieved)})
# Unequal environment ranks: zero output entropy but projection distance one.
w = np.eye(6,dtype=complex)[:,:2]  # input S=3,F=2; output T=2,G=3
q = w@w.conj().T
r = np.diag([1,1,1,0,0,0])
rank_distance = float(np.linalg.norm(q-r,2))
assert rank_distance == 1
result = {'status':'all targeted checks passed','convex_set_cases':cases,
          'near_threshold_cases':threshold,
          'largest_gap':max(c['gap'] for c in cases),
          'negative_controls':{
              'unequal_environment_ranks':{'entropy':0,'projection_distance':rank_distance},
              'nonconvex_two_orthogonal_states':{'maximum_entropy':0,'best_common_overlap':0.5,
                  'method':'analytic: min(p,1-p) <= 1/2'},
              'full_qubit_state_space_at_threshold':{'minimum_largest_eigenvalue':0.5,
                  'best_pure_worst_overlap':0,
                  'method':'analytic: choose the state orthogonal to each proposed pure witness'}}}
Path(__file__).with_name('spectral_audit_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({'status':result['status'],'convex_set_cases':len(cases),
                  'near_threshold_cases':len(threshold),'largest_gap':result['largest_gap'],
                  'all_optimizers_successful':all(c['optimizer_success'] for c in cases)},indent=2))
