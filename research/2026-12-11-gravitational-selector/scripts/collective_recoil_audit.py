"""Collective recoil / event-record audit, 2026-12-11.
Model predictions only; no experimental raw data. NumPy + SciPy.
Units for continuous example: s=1, lambda=1 unless specified.
"""
import numpy as np
from scipy.integrate import quad
from math import pi, sqrt, exp
rng=np.random.default_rng(20261211)
A=sqrt(4/3)
def f(x): return A*np.cos(pi*x/2)**2 if abs(x)<1 else 0.
def df(x): return -A*pi/2*np.sin(pi*x) if abs(x)<1 else 0.
def ddf(x): return -A*pi*pi/2*np.cos(pi*x) if abs(x)<1 else 0.
def overlap(d): return quad(lambda x:f(x)*f(x+d),-1,1,points=[max(-1,min(1,1-d))],epsabs=1e-12)[0]
def exclusive(d): return quad(lambda x:f(x)**2,max(-1,1-d),1,epsabs=1e-12)[0]
def pdf(k):
    # Unitary Fourier-transform squared. np.sinc handles removable poles.
    h=A*(np.sinc(k/pi)+.5*(np.sinc((k-pi)/pi)+np.sinc((k+pi)/pi)))
    return h*h/(2*pi)
I=quad(lambda x:df(x)**2,-1,1)[0]; J=quad(lambda x:ddf(x)**2,-1,1)[0]
assert abs(quad(lambda x:f(x)**2,-1,1)[0]-1)<1e-12
assert abs(I-pi*pi/3)<1e-12 and abs(J-pi**4/3)<1e-12
for d in [.1,.25,.5,1,1.5,2,3]:
    q=exclusive(d); c=overlap(d)
    cf=2*quad(lambda k:pdf(k)*np.cos(k*d),0,200*pi,limit=1600,epsabs=1e-10)[0]
    assert abs(c-cf)<1e-8
    assert q<=2*d*d*I/pi**2+1e-12
    print('d/s, overlap, exclusive probability, hazard, varKminus rate',d,c,q,q,4*I)
assert abs(overlap(1)-1/6)<1e-12 and abs(exclusive(1)-.5)<1e-12
K=500*pi
for j,exact in [(0,1),(2,I),(4,J)]:
    numerical=2*sum(quad(lambda k:pdf(k)*k**j,m*pi,(m+1)*pi,epsabs=1e-12)[0] for m in range(500))
    # For k>=K: sin²<=1 and (k²-pi²)^2 >= k^4*(1-pi²/K²)^2.
    tail=A*A*pi**3/(1-pi*pi/(K*K))**2 * K**(j-5)/(5-j)
    assert numerical<=exact+1e-9 and numerical+tail>=exact-1e-9
    print('Fourier moment',j,'partial',numerical,'rigorous tail upper',tail,'exact',exact)
# All four EPR quadrature variances under independent common position and opposite momentum shifts.
M=np.array([[1,0,-1,0],[0,1,0,1],[1,0,1,0],[0,1,0,-1]],float)
for _ in range(500):
    a,b=rng.random(2)*10
    u=np.array([1,0,1,0]); v=np.array([0,1,0,-1]); inc=a*np.outer(u,u)+b*np.outer(v,v)
    assert np.max(abs(M@inc@M.T-np.diag([0,0,4*a,4*b])))<1e-12
# Compound-Poisson sample, numerical inverse CDF on a wide uniform grid.
# Symmetric truncation at 40*pi slightly underestimates fourth moment.
kgrid=np.linspace(-40*pi,40*pi,200001); pgrid=pdf(kgrid); cdf=np.cumsum(pgrid); cdf/=cdf[-1]
for lt in [.5,2,8]:
    N=300000; counts=rng.poisson(lt,N); ids=np.repeat(np.arange(N),counts)
    samples=np.interp(rng.random(len(ids)),cdf,kgrid)
    y=np.bincount(ids,weights=2*samples,minlength=N); y-=y.mean()
    var=np.mean(y*y); k4=np.mean(y**4)-3*var**2
    print('MC lambda*t, variance, excess kurtosis, exact var, exact excess',lt,var,k4/var**2,4*I*lt,3/lt)
    assert abs(var/(4*I*lt)-1)<.03
# Bell-space: for any product Kraus K, parity information vs average Bell survival.
I2=np.eye(2,dtype=complex); X=np.array([[0,1],[1,0]],complex); Y=np.array([[0,-1j],[1j,0]],complex); Z=np.diag([1,-1]).astype(complex)
P=[I2,X,Y,Z]; B=np.array([[1,1,0,0],[0,0,1,1],[0,0,1,-1],[1,-1,0,0]],complex)/sqrt(2)
# Columns Phi+,Phi-,Psi+,Psi-. For single product operator, outcome-weighted input posterior is p_b.
def stats(K):
    D=B.conj().T@K@B; norm=np.sum(abs(D)**2); p=np.sum(abs(D)**2,axis=0)/norm
    F=np.sum(abs(np.diag(D))**2)/norm; S=max(p[:2].sum(),p[2:].sum())
    return F,S
margin=1.
for _ in range(10000):
    A0=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2)); B0=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    F,S=stats(np.kron(A0,B0)); margin=min(margin,1.5-F-S); assert F+S<=1.5+1e-12
print('10000 random product operators min(1.5-F-S)',margin)
# Saturating instrument: with probability r read both local Zs, otherwise guess randomly.
for r in [0,.01,.1,.5,1]:
    Ks=[sqrt(1-r)*np.eye(4)]+[sqrt(r)*np.diag(np.eye(4)[j]) for j in range(4)]
    w=np.array([np.sum(abs(K)**2)/4 for K in Ks]); fs=np.array([stats(K) if w[j]>0 else (0,0) for j,K in enumerate(Ks)])
    F,S=w@fs; assert abs(F+S-1.5)<1e-12
    print('classical instrument r,F,S',r,F,S)
# Joint parity projectors: unchanged Bell calibration, perfect parity readout.
Pplus=(np.eye(4)+np.kron(Z,Z))/2; Pminus=np.eye(4)-Pplus
for K0 in [Pplus,Pminus]: assert np.allclose(stats(K0),(1,1))
# Same unread channel as random local product phase kicks.
for _ in range(500):
    a=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); rho=a@a.conj().T; rho/=np.trace(rho)
    proj=Pplus@rho@Pplus+Pminus@rho@Pminus
    kick=(rho+np.kron(Z,Z)@rho@np.kron(Z,Z))/2
    assert np.max(abs(proj-kick))<1e-12
print('Joint parity projection F=S=1; identical unread channel to random product kicks (500 inputs).')
# Finite cyclic translation-covariant Schur multiplier = random diagonal characters.
for n in [5,7,11]:
    z=np.arange(n); U=np.exp(2j*pi*z[:,None]*z[None,:]/n); a=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); rho=a@a.conj().T; rho/=np.trace(rho)
    p=rng.dirichlet(np.ones(n)); C=(U*p)@U.conj().T
    E=sum(p[j]*np.diag(U[:,j])@rho@np.diag(U[:,j]).conj().T for j in range(n))
    assert np.max(abs(E-C*rho))<1e-12
    assert np.min(np.linalg.eigvalsh(C))>=-1e-12
print('Cyclic covariance/character checks passed.')
# Illustrative propagating photon transverse wavevector bound at wavelength 550 nm.
for s_um in [.1,.5,1,5]:
    limit=2*pi/.55*s_um # dimensionless k*s at zero initial transverse wavevector
    # Tail quadrature to 500pi with explicit tail bound from above.
    partial=2*quad(pdf,limit,K,limit=2500,epsabs=1e-12)[0]
    tail=A*A*pi**3/(1-pi*pi/(K*K))**2/K**5/5
    print('s_um, probability |kick| exceeds k0 from center, interval',s_um,partial,partial+tail)
