"""Independent source-filter/dephasing checks. NumPy only; no source notebook run.

All generated states and filters are mathematical examples. r0=.73 below is an
illustrative normalized coherence; the paper's raw visibility .73 is not itself
that normalized quantity without population/POVM calibration. The comparison
k=.9576943746715845 comes from the previously audited mean matrix. None of these
calculations is a fresh fitted statistical bound.
"""
from pathlib import Path
import json
import numpy as np

RNG=np.random.default_rng(20261212)


def qubit(p,r):
    x=r*np.sqrt(p*(1-p))
    return np.array([[p,x],[np.conj(x),1-p]],complex)


def sqrt_psd(a):
    w,v=np.linalg.eigh(a)
    return (v*np.sqrt(np.maximum(w,0)))@v.conj().T


def invsqrt(a):
    w,v=np.linalg.eigh(a)
    assert min(w)>0
    return (v/np.sqrt(w))@v.conj().T


def normalized_coherence(rho):
    return float(abs(rho[0,1])/np.sqrt(rho[0,0].real*rho[1,1].real))


def population_preserving_cap(r,A):
    return min(1.,(1+abs(r)-A)/A)


def efficiency_cap(r,R):
    return (R*(1+r)-(1-r))/(R*(1+r)+(1-r))


def general_cap(p,r,A,q):
    da=p-A*q; db=1-p-A*(1-q)
    if min(da,db)<-1e-12:
        return None
    u=A*np.sqrt(q*(1-q))
    v=np.sqrt(max(0,da*db))
    t=abs(r)*np.sqrt(p*(1-p))
    if t>u+v+1e-12:
        return None
    return min(1.,(t+v)/u)


def dephase(rho,c):
    d=rho.shape[0]//2
    out=rho.copy()
    out[:d,d:]*=1-c; out[d:,:d]*=1-c
    return out


def main():
    tests={}
    # Sharpness of the same-population tradeoff, for arbitrary path imbalance.
    worst=0.
    for _ in range(2000):
        p=RNG.uniform(.01,.99); r=RNG.uniform(0,.999); A=RNG.uniform(.001,1)
        pp=(1+r)/2; pm=1-pp
        eta_plus=min(1,A/pp)
        eta_minus=max(0,(A-pp)/pm)
        accepted=pp*eta_plus*qubit(p,1)+pm*eta_minus*qubit(p,-1)
        assert abs(np.trace(accepted).real-A)<1e-12
        cap=population_preserving_cap(r,A)
        worst=max(worst,abs(normalized_coherence(accepted)-cap))
        assert np.linalg.eigvalsh(qubit(p,r)-accepted).min()>-1e-12
    tests['same_population_saturating_cases']=2000
    tests['same_population_max_saturation_error']=worst

    # General population-changing environmental filter from a purification.
    worst=0.
    for _ in range(3000):
        p=RNG.uniform(.01,.99); r=RNG.uniform(0,.999)
        rho=qubit(p,r)
        z=RNG.normal(size=(2,2))+1j*RNG.normal(size=(2,2))
        u,_=np.linalg.qr(z)
        effect=(u*RNG.uniform(.001,.999,size=2))@u.conj().T
        sr=sqrt_psd(rho)
        sigma=sr@effect.T@sr
        A=float(np.trace(sigma).real); q=float(sigma[0,0].real/A)
        cap=general_cap(p,r,A,q)
        assert cap is not None
        worst=max(worst,normalized_coherence(sigma)-cap)
        assert normalized_coherence(sigma)<=cap+2e-12
    tests['general_quantum_sidefilters_checked']=3000
    tests['maximum_positive_bound_violation']=max(0.,worst)

    # General formula saturates whenever the requested populations are feasible.
    checked=0; worst=0.
    for _ in range(5000):
        p=RNG.uniform(.01,.99); r=RNG.uniform(0,.999)
        A=RNG.uniform(.001,.999); q=RNG.uniform(.01,.99)
        cap=general_cap(p,r,A,q)
        if cap is None: continue
        accepted=A*qubit(q,cap)
        worst=min(worst,float(np.linalg.eigvalsh(qubit(p,r)-accepted).min()))
        assert np.linalg.eigvalsh(accepted).min()>-2e-12
        assert np.linalg.eigvalsh(qubit(p,r)-accepted).min()>-2e-12
        checked+=1
    tests['general_feasible_saturating_cases']=checked
    tests['worst_complement_eigenvalue_roundoff']=worst

    # Retained phase tags: reduced-electron r but joint block norm one at A=1.
    r0=.73; pp=(1+r0)/2; pm=(1-r0)/2
    flag0=np.diag([1.,0.]);flag1=np.diag([0.,1.])
    joint=pp*np.kron(qubit(.5,1),flag0)+pm*np.kron(qubit(.5,-1),flag1)
    a=joint[:2,:2];b=joint[2:,2:];x=joint[:2,2:]
    joint_k=float(np.linalg.svd(invsqrt(a)@x@invsqrt(b),compute_uv=False)[0])
    reduced=np.array([[np.trace(a),np.trace(x)],[np.trace(x.conj().T),np.trace(b)]])
    tests['retained_phase_tag_counterexample']={
        'acceptance':1.,'reduced_electron_coherence':normalized_coherence(reduced),
        'joint_block_norm':joint_k,'joint_density_eigenvalues':np.linalg.eigvalsh(joint).tolist()}
    assert abs(joint_k-1)<1e-12 and abs(normalized_coherence(reduced)-r0)<1e-12

    # Independent dephasing commutes arbitrary block-diagonal trace-decreasing CP maps.
    max_error=0.;max_success_error=0.
    for _ in range(1000):
        d=3;n=2*d
        z=RNG.normal(size=(n,n))+1j*RNG.normal(size=(n,n))
        rho=z@z.conj().T;rho/=np.trace(rho)
        ks=[]
        for j in range(3):
            k=np.zeros((n,n),complex)
            k[:d,:d]=RNG.normal(size=(d,d))+1j*RNG.normal(size=(d,d))
            k[d:,d:]=RNG.normal(size=(d,d))+1j*RNG.normal(size=(d,d))
            ks.append(k)
        normalization=np.sqrt(np.linalg.norm(sum(k.conj().T@k for k in ks),2))
        ks=[k/normalization for k in ks]
        apply=lambda rr:sum(k@rr@k.conj().T for k in ks)
        c=RNG.uniform(0,1)
        lhs=apply(dephase(rho,c));rhs=dephase(apply(rho),c)
        max_error=max(max_error,float(np.max(abs(lhs-rhs))))
        max_success_error=max(max_success_error,float(abs(np.trace(lhs)-np.trace(apply(rho)))))
    tests['independent_dephasing_CP_commutation_cases']=1000
    tests['max_commutation_error']=max_error
    tests['max_success_probability_change']=max_success_error
    assert max_error<1e-12 and max_success_error<1e-12

    # Mode-dependent objective-event rates evade a source-average inference.
    accepted_mass=.001
    before=np.kron(qubit(.5,1),np.diag([accepted_mass,1-accepted_mass]))
    after=(accepted_mass*np.kron(qubit(.5,1),flag0)
           +(1-accepted_mass)*np.kron(qubit(.5,0),flag1))
    accept=np.kron(np.eye(2),flag0)
    selected=accept@after@accept
    selected_reduced=np.array([[np.trace(selected[:2,:2]),np.trace(selected[:2,2:])],
                               [np.trace(selected[2:,:2]),np.trace(selected[2:,2:])]])
    tests['mode_dependent_event_counterexample']={
        'global_event_fraction':1-accepted_mass,'acceptance':accepted_mass,
        'accepted_normalized_coherence':normalized_coherence(selected_reduced)}

    target=.9576943746715845
    examples={
        'r0':r0,'target_k':target,
        'r0_warning':'Illustrative normalized coherence; experimental raw visibility .73 requires population and POVM calibration',
        'conditional_reduced_coherence_A_max_for_target':(1+r0)/(1+target),
        'conditional_reduced_coherence_efficiency_ratio_min_for_target':
             (1-r0)*(1+target)/((1+r0)*(1-target)),
        'acceptance_table':[{'A':A,'maximum_reduced_coherence':population_preserving_cap(r0,A)}
                            for A in (.001,.5,.865,.883692583675232,.9,.95,1.)],
        'ratio_table':[{'ratio':R,'maximum_reduced_coherence':efficiency_cap(r0,R)}
                      for R in (1.,2.,5.,7.222115591162387,10.)]}
    out={'status':'Sharp mathematical filter bounds and counterexamples; not fitted physics',
         'tests':tests,'illustrative_numbers':examples}
    path=Path(__file__).resolve().parents[1]/'results/source_filtering_results.json'
    path.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))


if __name__=='__main__':
    main()
