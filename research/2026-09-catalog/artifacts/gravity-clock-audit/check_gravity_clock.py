"""Conditional gravity clock and compensated fair-collapse audit.

No physical validation. Run with Python, NumPy and SciPy.
"""
import json
from pathlib import Path
import numpy as np
from scipy.integrate import quad
from scipy.special import erf
from scipy.constants import G, hbar

RNG = np.random.default_rng(20260906)


def coherence_factor(p):
    a = np.minimum(p, 1-p)
    return np.sqrt(np.maximum(0., (1-2*a)/(2*(1-a))))


def rate(p, gamma=1.):
    return gamma/(1-coherence_factor(p))


def jump(psi, projector, sign):
    b1 = projector@psi
    b0 = psi-b1
    n0, n1 = np.vdot(b0,b0).real, np.vdot(b1,b1).real
    if min(n0,n1)<1e-28:
        return psi.copy()
    p = n1/(n0+n1)
    target = np.clip(p+sign*min(p,1-p),0.,1.)
    return np.sqrt((1-target)/n0)*b0+np.sqrt(target/n1)*b1


def rho(psi):
    return np.outer(psi,psi.conj())


def check_generator():
    worst = 0.
    for dim in [2,4,8,16]:
        for _ in range(40):
            q,_ = np.linalg.qr(RNG.normal(size=(dim,dim))+1j*RNG.normal(size=(dim,dim)))
            p1 = q[:,:dim//2]@q[:,:dim//2].conj().T
            p0 = np.eye(dim)-p1
            psi = RNG.normal(size=dim)+1j*RNG.normal(size=dim)
            psi /= np.linalg.norm(psi)
            state = rho(psi)
            p = float(np.vdot(psi,p1@psi).real)
            jump_average = sum(rho(jump(psi,p1,s)) for s in [-1,1])/2
            actual = rate(p)*(jump_average-state)
            expected = p0@state@p0+p1@state@p1-state
            worst = max(worst,float(np.linalg.norm(actual-expected)))
    assert worst<1e-11
    return dict(joint_states=160,maximum_generator_error=worst)


def simulate(initial, count, horizon=None, phase_sign=1):
    p = np.full(count,initial,dtype=float)
    time = np.zeros(count)
    events = np.zeros(count,dtype=int)
    active = (p>0)&(p<1)
    while active.any():
        idx = np.flatnonzero(active)
        arrival = time[idx]+RNG.exponential(1/rate(p[idx]))
        if horizon is not None:
            within = arrival<=horizon
            active[idx[~within]] = False
            idx,arrival = idx[within],arrival[within]
        if not len(idx):
            continue
        time[idx] = arrival
        old = p[idx]
        p[idx] = np.clip(old+RNG.choice([-1,1],size=len(idx))*np.minimum(old,1-old),0.,1.)
        events[idx] += 1
        active[idx[(p[idx]==0)|(p[idx]==1)]] = False
    x = phase_sign*2*np.sqrt(p*(1-p))
    return p,time,events,x


def check_timed_ensembles():
    count = 180000
    records=[]
    for tau in [.2,1.,2.]:
        # Both A components have identical X statistics by reflection symmetry.
        _,_,ea,xa = simulate(.1,count,tau)
        _,_,eb,xb = simulate(.5,count,tau)
        # Independent actual preparation choice: 80% +X, 20% -X.
        xb *= np.where(RNG.random(count)<.8,1.,-1.)
        pa,pb = (1+xa)/2,(1+xb)/2
        expected = .5+.3*np.exp(-tau)
        za = (pa.mean()-expected)/(pa.std(ddof=1)/np.sqrt(count))
        zb = (pb.mean()-expected)/(pb.std(ddof=1)/np.sqrt(count))
        assert max(abs(za),abs(zb))<5
        na,nb = float(np.mean(ea==0)),float(np.mean(eb==0))
        for empirical,theory in [(na,np.exp(-3*tau)),(nb,np.exp(-tau))]:
            assert abs(empirical-theory)<5*np.sqrt(theory*(1-theory)/count)
        records.append(dict(tau=tau,trials_per_ensemble=count,
            expected_both_plus_X=expected,A_plus_X=float(pa.mean()),B_plus_X=float(pb.mean()),
            A_MC_z=float(za),B_MC_z=float(zb),
            A_no_event=na,B_no_event=nb,
            A_expected_no_event=float(np.exp(-3*tau)),B_expected_no_event=float(np.exp(-tau))))
    return records


def check_completion():
    records=[]
    for initial in [.1,.25,.49,.5,.9]:
        count=100000
        p,time,events,_=simulate(initial,count)
        z=(p.mean()-initial)/np.sqrt(initial*(1-initial)/count)
        assert abs(z)<5
        assert time.mean()<2.02
        records.append(dict(p=initial,trials=count,upper_frequency=float(p.mean()),
            binomial_z=float(z),mean_duration_in_inverse_gamma=float(time.mean()),
            mean_steps=float(events.mean())))
    return records


def dimensionless_energy(q):
    """E_G / (G*m^2/sigma), Gaussian density with coordinate std sigma."""
    if q==0:
        return 0.
    if abs(q)<1e-3:
        return (q*q/12-q**4/160+q**6/2688)/np.sqrt(np.pi)
    return 1/np.sqrt(np.pi)-erf(q/2)/q


def gravity_checks():
    quadrature=[]
    # Independent Fourier integral: 2/pi int exp(-u^2)[1-sinc(q*u)] du.
    for q in [.01,.1,1.,3.,10.]:
        numerical,error=quad(lambda u: 2/np.pi*np.exp(-u*u)*(1-np.sinc(q*u/np.pi)),0,12,
                             epsabs=1e-13,epsrel=1e-11)
        exact=dimensionless_energy(q)
        assert np.isclose(numerical,exact,rtol=1e-8,atol=1e-13)
        quadrature.append(dict(separation_over_sigma=q,formula=exact,integral=numerical))
    scenarios=[]
    for mass,sigma,sep in [(1e-17,1e-7,1e-7),(1e-15,1e-6,1e-6),(1e-12,1e-5,1e-5)]:
        energy=G*mass*mass/sigma*dimensionless_energy(sep/sigma)
        gamma=energy/hbar
        scenarios.append(dict(mass_kg=mass,gaussian_sigma_m=sigma,separation_m=sep,
            energy_J=energy,gamma_per_second=gamma,coherence_efold_seconds=1/gamma,
            naive_balanced_mean_completion_seconds=1/gamma,
            compensated_balanced_mean_completion_seconds=1/gamma,
            compensated_p_point1_initial_event_rate=3*gamma))
    assert dimensionless_energy(0)==0
    assert np.isclose(dimensionless_energy(1e-5)/(1e-10/(12*np.sqrt(np.pi))),1.)
    return dict(density_convention='m*(2*pi*sigma^2)^(-3/2)*exp(-|x-x0|^2/(2*sigma^2))',
        energy_definition='(G/2) double integral (mu0-mu1)(x)(mu0-mu1)(y)/|x-y| dx dy',
        quadrature=quadrature,illustrative_scenarios=scenarios,
        caveat='These are smooth hypothetical densities, not measured devices or a derived microscopic regularization.')


if __name__=='__main__':
    out=dict(status='all checks passed',seed=20260906,
        scope='Postulated dynamics, no novelty claim, no experimental validation.',
        generator=check_generator(),timed_ensembles=check_timed_ensembles(),
        completion=check_completion(),gravity=gravity_checks())
    Path(__file__).with_name('gravity_clock_checks.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out,indent=2))
