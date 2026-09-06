"""Checks for the QND information criterion; not a measurement-problem solution.

Run: python verify_measurement_step.py
Requires numpy, scipy, matplotlib. The mathematical proof is in the note.
Checks actual Gaussian Kraus instruments, independently integrates Bayesian
laws, and includes controls which deliberately break the construction.
"""
from pathlib import Path
import json
import math
import platform

import numpy as np
import scipy
from numpy.polynomial.hermite import hermgauss
from scipy.integrate import quad
from scipy.special import expit, ndtr

ROOT = Path(__file__).resolve().parent
CHECKS = []


def check(name, condition, **data):
    CHECKS.append(dict(name=name, passed=bool(condition), **data))
    print(('PASS' if condition else 'FAIL') + ': ' + name)


NODES, WEIGHTS = hermgauss(100)
NODES *= np.sqrt(2)
WEIGHTS /= np.sqrt(np.pi)
Z = np.diag([1., -1.])
P0 = np.diag([1., 0.])
I2 = np.eye(2)


def kraus(r, u, phi, *, omit_normalization=False, omit_phase=False):
    """Kraus density relative to a standard normal base measure.

    u=kappa*dt. The physical r distribution is tr(K rho K^dagger)*base.
    Each instrument is exact for an interval with constant parameters.
    """
    c, s = np.cos(phi), np.sin(phi)
    if omit_phase:
        s = 0.
    offset = 0. if omit_normalization else -u*c*c
    return np.diag(np.exp(np.sqrt(u)*(c-1j*s)*r*np.array([1., -1.])+offset))


def apply_average(rho, u, phi, **kwargs):
    return sum(w*(k@rho@k.conj().T)
               for r, w in zip(NODES, WEIGHTS)
               for k in [kraus(r, u, phi, **kwargs)])


def apply_target(rho, u):
    out = np.array(rho, dtype=complex, copy=True)
    out[0, 1] *= np.exp(-2*u)
    out[1, 0] *= np.exp(-2*u)
    return out


units = []
for i in range(2):
    for j in range(2):
        e = np.zeros((2, 2), dtype=complex)
        e[i, j] = 1
        units.append(e)

average_error = tp_error = 0.
for u in [.001, .05, .3, .8]:
    for phi in [0., .3, np.pi/4, np.pi/2]:
        tp = sum(w*(k.conj().T@k) for r, w in zip(NODES, WEIGHTS)
                 for k in [kraus(r, u, phi)])
        tp_error = max(tp_error, float(np.max(abs(tp-I2))))
        for e in units:
            average_error = max(average_error,
                float(np.max(abs(apply_average(e,u,phi)-apply_target(e,u)))))
check('Gaussian instrument trace preservation', tp_error < 2e-12,
      max_error=tp_error)
check('All matrix units give the same dephasing channel at every tested angle',
      average_error < 2e-12, max_error=average_error, cases=64)

choi = sum(np.kron(e, apply_average(e,.3,.37)) for e in units)
mineig = float(np.linalg.eigvalsh(choi)[0])
check('Independently assembled Choi matrix is positive', mineig > -2e-12,
      minimum_eigenvalue=mineig)

posterior_error = purity_error = 0.
for q0 in [.17,.5,.83]:
    psi = np.array([np.sqrt(q0), 1j*np.sqrt(1-q0)])
    rho = np.outer(psi,psi.conj())
    for u in [.02,.3]:
        for phi in [0.,.41,np.pi/2]:
            for r in [-2.,-.3,.8,2.]:
                k = kraus(r,u,phi)
                out = k@rho@k.conj().T
                out /= np.trace(out)
                expected = expit(np.log(q0/(1-q0))+4*np.sqrt(u)*np.cos(phi)*r)
                posterior_error = max(posterior_error,abs(out[0,0].real-expected))
                purity_error = max(purity_error,abs(np.trace(out@out).real-1))
check('Actual normalized Kraus outputs match the separately derived likelihood',
      posterior_error < 2e-12,max_error=float(posterior_error))
check('Efficient conditional updates preserve pure states',purity_error < 2e-12,
      max_error=float(purity_error))

rho = np.array([[.5,.5],[.5,.5]],dtype=complex)
uninformative = []
informative = []
for r in [-1.,1.]:
    for phi, dest in [(np.pi/2,uninformative),(0.,informative)]:
        k=kraus(r,.3,phi)
        out=k@rho@k.conj().T
        out/=np.trace(out)
        dest.append(float(out[0,0].real))
check('Phase-only records do not change outcome weights',
      max(abs(np.array(uninformative)-.5)) < 2e-12,weights=uninformative)
check('Informative records change outcome weights in opposite directions',
      informative[0] < .2 and informative[1] > .8,weights=informative)

# The instrument acts on arbitrary entangled reference states, not just
# classical preparations. Trace preservation must preserve the remote marginal.
rng=np.random.default_rng(20260904)
psi=rng.normal(size=4)+1j*rng.normal(size=4)
psi/=np.linalg.norm(psi)
rho_ab=np.outer(psi,psi.conj())
out_ab=sum(w*(kk@rho_ab@kk.conj().T) for r,w in zip(NODES,WEIGHTS)
           for kk in [np.kron(kraus(r,.3,.37),I2)])
partial_a=lambda a: np.einsum('abad->bd',a.reshape(2,2,2,2))
ns_error=float(np.max(abs(partial_a(rho_ab)-partial_a(out_ab))))
check('Entangled reference marginal is unchanged by the local average',
      ns_error < 2e-12,max_error=ns_error)

normal=lambda x: np.exp(-x*x/2)/np.sqrt(2*np.pi)


def integrate_posterior(q0, info, function):
    if info == 0:
        return float(function(q0))
    root=np.sqrt(info)
    logit=np.log(q0/(1-q0))
    def integrand(x):
        density=q0*normal(x-root)+(1-q0)*normal(x+root)
        return density*function(expit(logit+2*root*x))
    boundary=-logit/(2*root)
    return (quad(integrand,-np.inf,boundary,epsabs=2e-12)[0]
            +quad(integrand,boundary,np.inf,epsabs=2e-12)[0])


martingale_error=max(abs(integrate_posterior(q,info,lambda p:p)-q)
                     for q in [.17,.5,.83] for info in [.01,.4,1.,4.,8.])
check('Numerically integrated record laws preserve Born weights',
      martingale_error < 2e-10,max_error=float(martingale_error))
error_formula=max(abs(integrate_posterior(.5,info,lambda p:min(p,1-p))
                      -ndtr(-np.sqrt(info))) for info in [.01,.4,1.,4.,8.])
check('Integrated best decision error matches the Gaussian-tail formula',
      error_formula < 2e-10,max_error=float(error_formula))

# Deliberate corruptions: each must move a diagnostic which passed above.
bad_tp=sum(w*(k.conj().T@k) for r,w in zip(NODES,WEIGHTS)
           for k in [kraus(r,.3,0.,omit_normalization=True)])
bad_tp_error=float(np.max(abs(bad_tp-I2)))
check('Control: missing Kraus normalization is rejected',bad_tp_error > .1,
      detected_error=bad_tp_error)
bad_phase_error=float(np.max(abs(apply_average(rho,.3,np.pi/2,omit_phase=True)
                                  -apply_target(rho,.3))))
check('Control: deleting phase disturbance breaks equal average dynamics',
      bad_phase_error > .1,detected_error=bad_phase_error)
wrong_weight=expit(2*np.sqrt(.3))
check('Control: a factor-of-two error in the likelihood is rejected',
      abs(wrong_weight-informative[1]) > .1,
      detected_error=float(abs(wrong_weight-informative[1])))

# A degenerate observable records total Z but cannot distinguish |01>, |10>.
psi=np.array([0.,1.,1.,0.])/np.sqrt(2)
collective_z=np.array([2.,0.,0.,-2.])
# Real QND Gaussian Kraus operator for L=sqrt(kappa)*(Z_A+Z_B).
k=np.diag(np.exp(np.sqrt(.3)*collective_z*1.4-.3*collective_z**2))
post=k@psi
post/=np.linalg.norm(post)
fidelity=float(abs(np.vdot(psi,post))**2)
check('Degeneracy control: a collective record leaves an internal superposition',
      fidelity > 1-2e-12,bell_state_fidelity=fidelity)

# An outside-class control: projective jumps can collapse at a finite time.
# The diffusion-only finite-time statement must not be applied to this process.
P1=I2-P0
jump_error=0.
for t in [.02,.2,2.]:
    for e in units:
        projective=np.exp(-2*t)*e+(1-np.exp(-2*t))*(P0@e@P0+P1@e@P1)
        phase=(1+np.exp(-2*t))*e/2+(1-np.exp(-2*t))*(Z@e@Z)/2
        jump_error=max(jump_error,float(np.max(abs(projective-phase))))
check('Finite-time projective jumps and nonselecting phase jumps have equal averages',
      jump_error < 2e-12,max_error=jump_error)
psi=np.array([np.sqrt(.3),np.sqrt(.7)])
rho=np.outer(psi,psi)
branch_weights=[]
branch_purities=[]
for p in [P0,P1]:
    branch=p@rho@p
    probability=float(np.trace(branch))
    branch/=probability
    branch_weights.append(probability)
    branch_purities.append(float(np.trace(branch@branch)))
check('Outside diffusion class: the first projective jump gives an exact pointer outcome',
      np.max(abs(np.array(branch_weights)-[.3,.7])) < 2e-12
      and min(branch_purities) > 1-2e-12,
      branch_weights=branch_weights,first_jump_mean_time_at_kappa_1=.5)

finite_info=4.
summary={
  'status':'Derived example and checks of established measurement machinery; not a solution or novelty claim.',
  'environment':{'python':platform.python_version(),'numpy':np.__version__,
                 'scipy':scipy.__version__},
  'checks':CHECKS,
  'passed':sum(c['passed'] for c in CHECKS),'total':len(CHECKS),
  'finite_information_example':{'limiting_information':finite_info,
      'limiting_minimum_average_error':float(ndtr(-np.sqrt(finite_info))),
      'limiting_mean_residual_weight_product':integrate_posterior(.5,4.,lambda p:p*(1-p)),
      'ensemble_coherence_at_t_10':float(np.exp(-20))},
  'limitations':['Numerics supplement the analytic all-time proof.',
      'Gaussian quadrature is numerical, not formal exact arithmetic.',
      'One actual measurement/noise record and the Born interface remain assumptions.',
      'Finite-time exact collapse is absent in the regular diffusive family; the separate projective-jump model does select in finite time.',
      'The auxiliary binary label in the sampler is not a derived physical hidden variable.']}
(ROOT/'verification_results.json').write_text(json.dumps(summary,indent=2)+'\n')
if not all(c['passed'] for c in CHECKS):
    raise SystemExit('At least one check failed.')


def make_figure():
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,
                         'axes.spines.top':False,'axes.spines.right':False})
    t=np.linspace(0,5,1201)
    fig,axes=plt.subplots(2,2,figsize=(11.5,8.6),layout='constrained')
    schedules=[('Record keeps resolving the alternatives',4*t,'#176b67'),
               ('Record contains phase noise only',np.zeros_like(t),'#bb6734'),
               ('Total resolving information stays finite',4*t/(1+t),'#7862a5')]
    for ax,(title,info,color) in zip([axes[0,0],axes[0,1],axes[1,0]],schedules):
        rr=np.random.default_rng(842)
        count=16
        labels=rr.choice([-1,1],size=count)
        changes=2*labels[:,None]*np.diff(info)+2*np.sqrt(np.diff(info))*rr.normal(size=(count,len(t)-1))
        logits=np.concatenate([np.zeros((count,1)),np.cumsum(changes,axis=1)],axis=1)
        paths=expit(logits)
        ax.plot(t,paths.T,color=color,alpha=.55,lw=.8)
        ax.set(title=title,xlabel='Time (units of 1 / kappa)',
               ylabel='Conditional weight of outcome 0',ylim=(-.04,1.04),xlim=(0,5))
        ax.set_yticks([0,.5,1],['0','1/2','1'])
        ax.grid(alpha=.15)
    ax=axes[1,1]
    ax.plot(t,np.exp(-2*t),color='#1f3852',lw=2.5)
    ax.set(title='All three have exactly the same average',
           xlabel='Time (units of 1 / kappa)',ylabel='Remaining interference (normalized)',
           ylim=(-.04,1.04),xlim=(0,5))
    ax.grid(alpha=.15)
    ax.text(.39,.73,'Averaging cannot tell\nthese histories apart.',
            transform=ax.transAxes,color='#1f3852',fontsize=12)
    fig.suptitle('Fading interference does not identify a mechanism for one outcome',
                 fontsize=16,fontweight='bold',color='#1f3852')
    fig.supxlabel('Illustrative mathematical histories, not experimental data.\n'
                  'An actual record is assumed; endpoint convergence is an infinite-time statement.',fontsize=10)
    fig.savefig(ROOT/'measurement_histories.png',dpi=180)
    plt.close(fig)


make_figure()
print(f"{summary['passed']}/{summary['total']} checks passed; figure saved.")
