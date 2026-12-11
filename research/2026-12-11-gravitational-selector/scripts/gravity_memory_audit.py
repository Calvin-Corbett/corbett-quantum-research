"""Reproduce gravitational memory tests (Python 3, NumPy, SciPy).
Model A: stationary Gaussian DP spatial covariance times OU temporal correlation.
Frozen position / impulsive phase approximation, not a freely evolving mass.
Model B: linearized TT gravitational radiation from a prescribed trace-free
quadrupole difference with Gaussian-smoothed rise and fall. No collapse assumed.
No experimental claim or proof of full relativistic consistency.
"""
import numpy as np
from scipy.integrate import quad
from scipy.special import erf, dawsn
from math import pi, exp, sqrt, log
G=6.67430e-11; HBAR=1.054571817e-34; C=299792458.

def free_filter(T,tau):
    return T + tau*np.expm1(-T/tau)

def echo_filter(T,tau):
    return T-3*tau+4*tau*exp(-T/(2*tau))-tau*exp(-T/tau)

def numeric_filter(T,tau,echo=False):
    # F = half of integrated two-sided covariance, normalized to white limit.
    # C(t)=exp(-|t|/tau)/(2*tau); integrate over both time variables.
    # Integrate each rectangle, splitting inner integrals at the cusp.
    intervals=[(0,T,1)] if not echo else [(0,T/2,1),(T/2,T,-1)]
    total=0.
    for a,b,s in intervals:
      for c,d,r in intervals:
        def inner(t):
            return quad(lambda u: s*r*exp(-abs(t-u)/tau)/(2*tau),c,d,
                        points=[t] if c<t<d else None,epsabs=1e-12)[0]
        total+=quad(inner,a,b,epsabs=1e-12)[0]
    return total

# DP spatial kernel: normalized d/R0 and Gamma/(GM^2/(hbar R0)).
def dp_spatial(x):
    return 1/sqrt(pi)-erf(x/2)/x

def dp_spatial_integral(x):
    return 2/pi*quad(lambda k: exp(-k*k)*(1-np.sinc(k*x/pi)),0,12,epsabs=1e-13)[0]

# Quadrupole radiation: N = G Q0^2 / (5 pi hbar c^5 sigma^4) * n(y),
# y=T/sigma; n(y) = integral u^3 exp(-u^2) (2-2 cos(y*u)) du.
# Fourier convention: Qtilde = integral exp(i omega t)Q(t)dt;
# Q0^2 = Frobenius norm squared of trace-free quadrupole difference.
def n_quad(y):
    # use Fourier quadrature for large y
    v=quad(lambda u:u**3*exp(-u*u),0,np.inf,weight='cos',wvar=y,epsabs=1e-12)[0]
    return 1-2*v

def n_closed(y):
    # differentiate Dawson transform of sine (see derivation: I3= -I1'')
    z=y/2; d=dawsn(z)
    # integral u exp(-u^2)cos(yu)du = (1-2zD(z))/2
    # I3 = (1-z^2 + (2z^3-3z)D(z))/2
    i3=(1-z*z+(2*z**3-3*z)*d)/2
    return 1-2*i3

def n_energy(y):
    return quad(lambda u:2*u**4*exp(-u*u)*(1-np.cos(y*u)),0,12,epsabs=1e-12,limit=1000)[0]

if __name__=='__main__':
    print('OU filters: T/tau, free, echo, echo/free, max quadrature error')
    for x in [0.1,0.5,1,2,5,10,100]:
      a=free_filter(x,1); b=echo_filter(x,1)
      err=max(abs(a-numeric_filter(x,1)),abs(b-numeric_filter(x,1,True)))
      print(f'{x:6g} {a:.12g} {b:.12g} {b/a:.9g} {err:.3g}')
      assert err<2e-8
    print('\nDP spatial: d/R0, normalized rate, dimensionless bound ratio')
    for x in [.01,.1,.5,1,2,10,100]:
      a=dp_spatial(x); b=dp_spatial_integral(x); eta=12*sqrt(pi)*a/x**2
      assert abs(a-b)<1e-10 and eta<=1+1e-10
      print(f'{x:6g} {a:.12g} {eta:.9g}')
    print('\nQuadrupole radiation: hold/sigma, numerical normalized N, closed-form N')
    for y in [.1,.5,1,2,3,5,10,20,100]:
      a=n_quad(y); b=n_closed(y)
      print(f'{y:6g} {a:.12g} {b:.12g}')
      assert abs(a-b)<1e-8 and 0<=a<=2
    M=1.15e-15; R=5e-6; d=R
    gamma=G*M*M/(HBAR*R)*dp_spatial(d/R)
    heat=G*HBAR*M/(12*sqrt(pi)*R**3) # directional
    print(f'\nPoint mass M={M:g}, d=R={R:g}, DP gamma={gamma:.12g} /s, parallel heat={heat:.12g} W')
    for tau in [.01,1,10,100]:
      T=100; F=free_filter(T,tau); Fe=echo_filter(T,tau)
      D=gamma*F; De=gamma*Fe; K=heat*F
      pmax=-np.expm1(-D); bound=-np.expm1(-M*d*d*K/HBAR**2)
      assert pmax<=bound+1e-12
      print(f'tau={tau:g}s, T=100s: V={exp(-D):.9g}, echo V={exp(-De):.9g}, Pexact<={pmax:.9g}, heat={K:.9g} J, heat Pbound={bound:.9g}')
    Q=1e-14*(250e-9)**2; sigma=1e-6
    N=G*Q*Q/(5*pi*HBAR*C**5*sigma**4)
    print(f'\nQuadrupole Q0={Q:.9g} kg m^2, rise sigma={sigma:g}s, N infinity={N:.12g}, optimal exact record probability={N/2:.12g}')
    print(f'Radiative energy of difference waveform long hold={G*Q*Q/(5*pi*C**5*sigma**5)*3*sqrt(pi)/4:.12g} J')
    # Independent finite-dimensional Kraus test of exact declaration upper bound.
    # For each random instrument, amplitudes a,b of each outcome define channel V.
    rng=np.random.default_rng(91382); margins=[]
    for _ in range(5000):
      a=rng.normal(size=8)+1j*rng.normal(size=8)
      b=rng.normal(size=8)+1j*rng.normal(size=8)
      a[:2]=0; b[2:4]=0
      a/=np.linalg.norm(a); b/=np.linalg.norm(b)
      p=(np.sum(abs(b[:2])**2)+np.sum(abs(a[2:4])**2))/2
      v=abs(np.vdot(b,a)); margins.append(1-v-p)
    print('random instrument checks=5000, minimum upper-bound margin=',min(margins))
    assert min(margins)>-1e-12
    for v in np.linspace(0,1,101):
      a=np.sqrt([v,1-v,0]); b=np.sqrt([v,0,1-v]); assert abs((1-abs(np.vdot(b,a)))-(1-v))<1e-14
    print('101 saturating instrument checks passed')
