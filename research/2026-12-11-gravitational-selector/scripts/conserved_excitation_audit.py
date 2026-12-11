"""Conserved excitation: first departure versus outgoing channels.
Standalone synthetic audit. Units hbar=J_A=1; no experiment or collapse law.
Requires NumPy and SciPy. Bell minimal rates assume Born equivariance.
"""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import j1


def sigma(E,J,g):
    if abs(E)<2*J:
        return g*g/(2*J*J)*(E-1j*np.sqrt(4*J*J-E*E))
    return 2*g*g/(E+np.sign(E)*np.sqrt(max(0,E*E-4*J*J)))


def spectrum(JA,JB,gA,gB,eps):
    # Centered, nested lead bands, positive couplings; no threshold poles in tests.
    leads=[(JA,gA),(JB,gB)]; edge=2*max(JA,JB)
    def se(e): return sum(sigma(e,J,g) for J,g in leads)
    def f(e): return e-eps-se(e).real
    cuts=sorted(set([-2*JA,2*JA,-2*JB,2*JB]))
    w=np.array([sum(quad(lambda E: -sigma(E,J,g).imag/np.pi/abs(E-eps-se(E))**2,a,b,epsabs=2e-11)[0] for a,b in zip(cuts,cuts[1:])) for J,g in leads])
    bound=[]; outer=100*(edge+abs(eps)+gA+gB)
    if f(-edge)>0: bound.append(brentq(f,-outer,-edge))
    if f(edge)<0: bound.append(brentq(f,edge,outer))
    Z=np.array([1/(1-sum(g*g/(2*J*J)*(1-abs(E)/np.sqrt(E*E-4*J*J)) for J,g in leads)) for E in bound])
    assert abs(w.sum()+Z.sum()-1)<1e-7
    return w,np.array(bound),Z


def finite_model(params,N):
    JA,JB,gA,gB,eps=params
    diagonal=np.zeros(2*N+1); diagonal[N]=eps
    off=np.r_[np.full(N-1,JA),gA,gB,np.full(N-1,JB)]
    return eigh_tridiagonal(diagonal,off)


def first_departure(params,N=128,T=20,dt=.002):
    _,_,gA,gB,_=params; E,V=finite_model(params,N)
    mid=(np.arange(round(T/dt))+.5)*dt
    X=(V[[N-1,N,N+1],:]*V[N,:])@np.exp(-1j*E[:,None]*mid)
    A,S,B=X; R=abs(S)**2
    currents=2*np.imag(np.stack([A.conj()*gA*S,B.conj()*gB*S]))
    rates=np.maximum(currents,0)/np.maximum(R,1e-30); total=rates.sum(axis=0)
    integrated=total*dt; surv=np.exp(-np.r_[0,np.cumsum(integrated)])
    weights=surv[:-1]*(-np.expm1(-integrated))
    probs=np.sum(weights*rates/np.maximum(total,1e-30),axis=1)
    assert abs(probs.sum()+surv[-1]-1)<1e-12
    return probs,surv[-1],currents.min(axis=1)


def far_weights(params,N,t,cut):
    E,V=finite_model(params,N); psi=V@(V[N,:]*np.exp(-1j*E*t)); p=abs(psi)**2
    assert abs(p.sum()-1)<1e-11
    return np.array([p[:N-cut+1].sum(),p[N+cut:].sum()])


# Equal spectra: bright/dark rotation and exact total continuum fraction.
for g in [.3,1.,1.4,1.5,2.,3.,5.,10.]:
    p=(1.,1.,g/np.sqrt(2),g/np.sqrt(2),0.)
    w,E,Z=spectrum(*p); theory=1 if g*g<=2 else 1/(g*g-1)
    assert abs(w.sum()-theory)<1e-9 and abs(w[0]-w[1])<1e-10
    if g>np.sqrt(2):
        assert np.allclose(E,[-g*g/np.sqrt(g*g-1),g*g/np.sqrt(g*g-1)])
    es,vec=finite_model(p,128); t=np.pi/(2*g)
    R=abs(np.sum(vec[128,:]**2*np.exp(-1j*es*t)))**2
    assert R<=1/g**2+1e-12
    print(f'equal bands g={g:g} escape={w.sum():.10f} trapped={Z.sum():.10f} source_at_pi_over_2g={R:.10f} first_exit_lower={1-R:.10f}')

# Independent check of uniform half-chain Bessel survival.
p=(1.,1.,1/np.sqrt(2),1/np.sqrt(2),0.)
E,V=finite_model(p,128); t=np.linspace(.01,20,2001)
a=V[128,:]**2@np.exp(-1j*E[:,None]*t)
err=np.max(abs(a-j1(2*t)/t)); assert err<1e-11
print('uniform bright chain Bessel amplitude maximum error',err)

# Asymmetric finite-band sources: compare Born-equivariant minimal first exit
# with actual asymptotic spectral channel weight in the unmonitored model.
cases=[(1.,.4,.6,.6,.5),(1.,.5,.5,1.,.1),(1.,.5,.8,.8,1.2)]
for p in cases:
    w,E,Z=spectrum(*p)
    f,s,back=first_departure(p,128,20,.002)
    f2,s2,_=first_departure(p,256,20,.0005)
    assert max(abs(f-f2))<3e-6
    far=far_weights(p,512,180,12); far2=far_weights(p,720,260,12)
    print('asymmetric params',p)
    print('  continuum weights',w,'bound weights',Z,'first by t20',f2,'not yet first',s2)
    print('  first-law convergence',max(abs(f-f2)),'most negative outward currents',back)
    print('  far populations t180,t260 (cut=12)',far,far2,'far/spectral max gap',max(abs(far2-w)))
    assert max(abs(far2-w))<.006

# Idealized stroboscopic path readout at the source/lead cut. No outcome =>
# rank-one source reset, so each trial repeats. This is an intervention,
# NOT a passive observation of the minimal Bell first exit.
p=cases[1]; N=128; E,V=finite_model(p,N)
for dt in [.02,.1,.5,1.,2.,4.,8.]:
    psi=V@(V[N,:]*np.exp(-1j*E*dt)); prob=abs(psi)**2
    a,b=prob[:N].sum(),prob[N+1:].sum(); q=a+b
    assert abs(q+prob[N]-1)<1e-11
    print(f'projective sampling dt={dt:g}: eventual A={a/q:.9f} B={b/q:.9f} mean_time={dt/q:.9f}')
print('all checks passed')
