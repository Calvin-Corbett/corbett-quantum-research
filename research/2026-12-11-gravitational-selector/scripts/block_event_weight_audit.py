"""Exact-form SDP for arbitrary accepted path-diagonal event mixtures.

Computes a numerical primal/dual bracket on one supplied mean density matrix.
No posterior uncertainty, source acceptance, or drift model is fitted here.
"""
from pathlib import Path
import json
import numpy as np
import cvxpy as cp

BASE=Path(__file__).resolve().parents[1]


def encode(a):
    return {'real':a.real.tolist(),'imag':a.imag.tolist()}


def psd_projection(a):
    a=(a+a.conj().T)/2
    w,v=np.linalg.eigh(a)
    return (v*np.maximum(w,0))@v.conj().T


def invsqrt(a):
    w,v=np.linalg.eigh(a)
    return (v/np.sqrt(w))@v.conj().T


def primal(rho,solver,options):
    d0=cp.Variable((2,2),hermitian=True)
    d1=cp.Variable((2,2),hermitian=True)
    z=np.zeros((2,2))
    d=cp.bmat([[d0,z],[z,d1]])
    problem=cp.Problem(cp.Maximize(cp.real(cp.trace(d))),[d0>>0,d1>>0,rho-d>>0])
    value=problem.solve(solver=solver,**options)
    return float(value),d.value,problem.status


def dual(rho,solver,options):
    y=cp.Variable((4,4),hermitian=True)
    constraints=[y>>0,y[:2,:2]>>np.eye(2),y[2:,2:]>>np.eye(2)]
    problem=cp.Problem(cp.Minimize(cp.real(cp.trace(rho@y))),constraints)
    value=problem.solve(solver=solver,**options)
    return float(value),y.value,problem.status


def main():
    data=json.loads((BASE/'data/henke_mean_state.json').read_text())
    rho=np.asarray(data['rho_re'])+1j*np.asarray(data['rho_im'])
    assert abs(np.trace(rho)-1)<1e-12 and np.linalg.eigvalsh(rho).min()>0
    results={}
    settings={'CLARABEL':dict(tol_gap_abs=1e-11,tol_gap_rel=1e-11,tol_feas=1e-11,max_iter=500),
              'SCS':dict(eps=1e-9,max_iters=500000,acceleration_lookback=20)}
    for solver,options in settings.items():
        pv,d,pstatus=primal(rho,solver,options)
        dv,y,dstatus=dual(rho,solver,options)
        # Repair numerical primal to preserve both block structure and positivity.
        dp=np.zeros_like(d)
        dp[:2,:2]=psd_projection(d[:2,:2]);dp[2:,2:]=psd_projection(d[2:,2:])
        sr=invsqrt(rho)
        maximum=float(np.linalg.eigvalsh(sr@dp@sr).max())
        dp*= (1-1e-10)/max(1.,maximum)
        # Repair dual by PSD projection and common scaling to enforce both block lower bounds.
        yp=psd_projection(y)
        blockmin=min(1.,float(np.linalg.eigvalsh(yp[:2,:2]).min()),float(np.linalg.eigvalsh(yp[2:,2:]).min()))
        yp*= (1+1e-10)/blockmin
        lower=float(np.trace(dp).real);upper=float(np.trace(rho@yp).real)
        residual=rho-dp
        constraints={
            'primal_D_min_eigenvalue':float(np.linalg.eigvalsh(dp).min()),
            'primal_rho_minus_D_min_eigenvalue':float(np.linalg.eigvalsh(residual).min()),
            'dual_Y_min_eigenvalue':float(np.linalg.eigvalsh(yp).min()),
            'dual_LL_minus_I_min_eigenvalue':float(np.linalg.eigvalsh(yp[:2,:2]-np.eye(2)).min()),
            'dual_RR_minus_I_min_eigenvalue':float(np.linalg.eigvalsh(yp[2:,2:]-np.eye(2)).min())}
        assert min(constraints.values())>-1e-12
        assert upper-lower>=-1e-12 and upper-lower<1e-7
        results[solver]={'primal_solver_value':pv,'dual_solver_value':dv,
            'primal_status':pstatus,'dual_status':dstatus,
            'repaired_lower_bound':lower,'repaired_upper_bound':upper,'bracket_width':upper-lower,
            'constraint_minimum_eigenvalues':constraints,
            'path_diagonal_component':encode(dp),'coherent_remainder':encode(residual),
            'dual_witness':encode(yp)}
        print(solver,{k:v for k,v in results[solver].items() if k not in ('path_diagonal_component','coherent_remainder','dual_witness')},flush=True)
    crossnorm=float(np.linalg.svd(rho[:2,2:],compute_uv=False).sum())
    bestlower=max(r['repaired_lower_bound'] for r in results.values())
    bestupper=min(r['repaired_upper_bound'] for r in results.values())
    out={'interpretation':'Point matrix mixture optimization, not an experimental event-probability confidence interval',
         'definition':'max TrD subject0<=D<=rho, D block diagonal in electron path',
         'dual':'min Tr(rho Y) subjectY>=0, Y_LL>=I, Y_RR>=I',
         'software':{'numpy':np.__version__,'cvxpy':cp.__version__},
         'best_primal_dual_bracket':[bestlower,bestupper],
         'source_mean_uniform_independent_dephasing_cap':float(1-np.linalg.svd(invsqrt(rho[:2,:2])@rho[:2,2:]@invsqrt(rho[2:,2:]),compute_uv=False)[0]),
         'analytic_1_minus_2_cross_trace_norm_upper_bound':1-2*crossnorm,
         'results':results}
    outpath=BASE/'results/block_event_weight_results.json'
    outpath.write_text(json.dumps(out,indent=2)+'\n')
    print('Best bracket:',bestlower,bestupper,'analytic upper bound:',1-2*crossnorm)


if __name__=='__main__':
    main()
