"""Algebraic audit of a monitored momentum-diffusion model.

Literature checked 2026-09-05 before these calculations:
Genoni et al. arXiv:1605.09168v2 (equations 3-4, discussion);
Li et al. arXiv:1508.00466v4 (controlled noise scaling);
Suzuki et al. arXiv:1911.02790 (nuisance parameters);
Jain et al. doi:10.1103/PhysRevLett.116.243601 (recoil heating).

These are verification calculations with hypothetical rates, not experiments,
data fits, a new collapse model, or a novelty claim. Requires NumPy and SciPy.
"""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog

P = Path(__file__).resolve().parent

def observed(e, c, eta, u=0., q=0., attenuation=1.):
    return np.array([e+c+u+q, attenuation*eta*(e+q)])

def jacobian(e, eta, q=0., attenuation=1., hidden=False):
    J=np.array([[1.,1.,0.],[attenuation*eta,0.,attenuation*(e+q)]])
    return np.c_[J,[1.,0.]] if hidden else J

def dissipator(x, r):
    xx=x@x
    return x@r@x-(xx@r+r@xx)/2

def innovation(x,r):
    return x@r+r@x-2*np.trace(x@r).real*r

def bounds(Tlo,Thi,Mlo,Mhi,etalo,etahi,Umax):
    assert 0<etalo<=etahi<=1 and 0<=Mlo<=Mhi and 0<=Tlo<=Thi and Umax>=0
    upper=Thi-Mlo/etahi
    if upper < 0: return None
    return [max(0.,Tlo-Mhi/etalo-Umax),upper]

def main():
    # Deterministic grid, not a Monte Carlo physical simulation.
    worst_coeff=0.; n_models=0
    for e in [.03,.3,1.,4.]:
        for c in [0.,.02,.2,2.]:
            for eta in [.05,.4,1.]:
                for u in [0.,.1]:
                    # Collapse can be absorbed into an uncalibrated monitored
                    # environmental channel without changing T or M.
                    en, etan = e+c, eta*e/(e+c)
                    for a in [0.,.1,.5,1.]:
                        err=np.max(abs(observed(e,c,eta,u,attenuation=a)-
                                       observed(en,0.,etan,u,attenuation=a)))
                        worst_coeff=max(worst_coeff,float(err))
                        assert err<1e-12
                    J=np.vstack([jacobian(e,eta,attenuation=a) for a in [.1,.5,1.]])
                    assert np.linalg.matrix_rank(J)==2
                    null=np.array([1.,-1.,-eta/e])
                    assert np.max(abs(J@null))<1e-12
                    Jq=np.vstack([jacobian(e,eta,q=q) for q in [0.,.5]])
                    assert np.linalg.matrix_rank(Jq)==3
                    Ju=np.vstack([jacobian(e,eta,q=q,hidden=True) for q in [0.,.5]])
                    assert np.linalg.matrix_rank(Ju)==3
                    assert np.max(abs(Ju@np.array([0.,1.,0.,-1.])))<1e-12
                    n_models+=1
    # Independent matrix-level check of stochastic-master-equation coefficients.
    # Finite oscillator truncation is only a check of the operator identity,
    # not a convergence approximation used to infer physical feasibility.
    rng=np.random.default_rng(20260905)
    a=np.diag(np.sqrt(np.arange(1,8)),1)
    x=(a+a.T)/np.sqrt(2)
    H=np.diag(np.arange(8)+.5)
    max_drift=max_diff=max_record=0.
    for _ in range(100):
        z=rng.normal(size=(8,8))+1j*rng.normal(size=(8,8))
        r=z@z.conj().T;r/=np.trace(r)
        e,c,eta=1.,.2,.4
        en,etan=e+c,eta*e/(e+c)
        # Construct channel contributions separately to catch coefficient errors.
        drift1=-1j*(H@r-r@H)+e*dissipator(x,r)+c*dissipator(x,r)
        drift2=-1j*(H@r-r@H)+en*dissipator(x,r)
        diff1=np.sqrt(eta*e)*innovation(x,r)
        diff2=np.sqrt(etan*en)*innovation(x,r)
        rec1=2*np.sqrt(eta*e)*np.trace(x@r).real
        rec2=2*np.sqrt(etan*en)*np.trace(x@r).real
        max_drift=max(max_drift,float(np.max(abs(drift1-drift2))))
        max_diff=max(max_diff,float(np.max(abs(diff1-diff2))))
        max_record=max(max_record,float(abs(rec1-rec2)))
    assert max(max_drift,max_diff,max_record)<1e-12
    # Hypothetical two-setting intervention, all rates in common arbitrary units.
    e,c,eta,q=1.,.2,.4,.5
    y0=observed(e,c,eta);y1=observed(e,c,eta,q=q)
    eta_fit=(y1[1]-y0[1])/q
    e_fit=y0[1]/eta_fit
    residual=y0[0]-e_fit
    assert np.allclose([eta_fit,e_fit,residual],[eta,e,c])
    null_eta=eta*e/(e+c)
    null1=observed(e+c,0.,null_eta,q=q)
    assert abs(y1[1]-null1[1])>0.03
    # Allowing efficiency drift restores a zero-collapse explanation.
    drifting_eta0=y0[1]/y0[0]
    drifting_eta1=y1[1]/y1[0]
    assert np.allclose(observed(e+c,0.,drifting_eta1,q=q),y1)
    # Even perfectly known eta cannot separate an unrestricted hidden channel u.
    assert np.allclose(observed(e,c,eta,q=q),observed(e,0.,eta,u=c,q=q))
    interval=bounds(1.18,1.22,.39,.41,.38,.42,.05)
    wide=bounds(1.18,1.22,.39,.41,.35,.45,.05)
    # Verify interval extrema via a separately formulated linear program.
    # eta*M relation becomes Mlo/etahi <= e <= Mhi/etalo for existence
    # of independently box-bounded eta and M. Variables are e,c,u.
    A=[[1,1,1],[-1,-1,-1]];b=[1.22,-1.18]
    bd=[(.39/.42,.41/.38),(0,None),(0,.05)]
    lo=linprog([0,1,0],A_ub=A,b_ub=b,bounds=bd,method='highs')
    hi=linprog([0,-1,0],A_ub=A,b_ub=b,bounds=bd,method='highs')
    assert lo.success and hi.success
    assert np.allclose(interval,[lo.fun,-hi.fun])
    out=dict(status='Algebraic audit; hypothetical numerical inputs only',
        model_grid_cases=n_models, matrix_states=100,
        max_observed_coefficient_error=worst_coeff,
        max_matrix_drift_error=max_drift,max_matrix_diffusion_error=max_diff,
        max_record_drift_error=max_record,
        ranks=dict(unknown_efficiency=2,attenuation_scan=2,
                   calibrated_same_channel_injection=3,injection_with_hidden_channel=3),
        parameter_counts=dict(without_hidden_channel=3,with_hidden_channel=4),
        example=dict(true_parameters=dict(e=e,c=c,eta=eta),
            baseline_T_M=y0.tolist(),injected_T_M=y1.tolist(),injection_q=q,
            baseline_equivalent_null=dict(e=e+c,c=0.,eta=null_eta),
            same_null_after_injection_T_M=null1.tolist(),
            inferred_eta=eta_fit,inferred_environment=e_fit,inferred_unmonitored_residual=residual,
            null_efficiencies_if_drift_allowed=[drifting_eta0,drifting_eta1],
            relative_drift_percent=100*(drifting_eta1/drifting_eta0-1)),
        interval_example=dict(T=[1.18,1.22],M=[.39,.41],eta=[.38,.42],
            independently_bounded_hidden_noise_max=.05,collapse_interval=interval,
            lp_verified=True,interval_if_eta_between_035_045=wide,
            eta_lower_must_exceed_for_positive_bound=.41/(1.18-.05)),
        checks_passed=True,
        limitations=['Same Markovian diffusion operator and known common dynamics',
            'Full detector gain/time calibration needed to estimate T and M',
            'Noise injection must share the monitored channel and efficiency',
            'Efficiency and unmodulated background must remain stable',
            'Hidden unmonitored diffusion can always mimic collapse in this model',
            'Positive residual identifies model discrepancy, not its unique cause',
            'No derivation of outcome selection and no novelty established'])
    (P/'calibration_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))

if __name__=='__main__':main()
