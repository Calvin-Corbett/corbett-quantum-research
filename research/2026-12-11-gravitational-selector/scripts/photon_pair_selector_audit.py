"""Synthetic single-photon marker/echo and pair-overlap audit (2026-12-11).
Python 3, NumPy, SciPy. No experimental measurements or new collapse law inferred.
"""
import numpy as np
from scipy.linalg import null_space
from scipy.stats import beta
from math import sqrt, log
rng = np.random.default_rng(20261211)
n=4; u=np.ones(n)/2; I=np.eye(n); omega=np.exp(2j*np.pi/3)
R=np.array([[1,1/sqrt(3),1/sqrt(3),1/sqrt(3)], [0,sqrt(2/3),sqrt(2/3)*omega,sqrt(2/3)*omega**2]])
M=R.T; P=M@M.conj().T/2
s=np.r_[0,np.ones(3)/sqrt(3)]; e=np.eye(4)[:,0]
v=np.r_[0,np.array([1,omega,omega**2])/sqrt(3)]; w=v.conj()
V=np.column_stack([(e+s)/sqrt(2),v,(e-s)/sqrt(2),w])
assert np.allclose(V.conj().T@V,I) and np.allclose(V[:,:2]@V[:,:2].conj().T,P)
U=np.zeros((8,8),complex)
for j,a in enumerate(R.T): U[2*j:2*j+2,2*j:2*j+2]=np.column_stack([a,[-a[1].conj(),a[0].conj()]])
psi=U@np.kron(u,[1,0]); rho=np.outer(psi,psi.conj()); D=rho*np.kron(I,np.ones((2,2)))
maxerr=0
for c in np.linspace(0,1,101):
    rr=(1-c)*rho+c*D; echo=U.conj().T@rr@U
    F=np.vdot(np.kron(u,[1,0]),echo@np.kron(u,[1,0])).real
    pur=np.trace(rr@rr).real
    maxerr=max(maxerr,abs(F-(1-3*c/4)),abs(pur-(1-3*(2*c-c*c)/4)))
assert maxerr<1e-12
print('explicit analyzer/8-mode echo: 101 cases, maximum error',maxerr)
# Unnormalized two-copy antisymmetric weight; common passive attenuation.
def anti(A,B): return (np.trace(A).real*np.trace(B).real-np.trace(A@B).real)/2
worst=0; zero=0; sharp=0
for _ in range(2000):
    qmin=rng.uniform(.01,1); qmax=rng.uniform(qmin,1); c=rng.random()
    X=rng.normal(size=(6,4))+1j*rng.normal(size=(6,4)); L,_=np.linalg.qr(X)
    X=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); H,_=np.linalg.qr(X)
    qs=np.r_[qmin,qmax,rng.uniform(qmin,qmax,2)]
    T=(L*np.sqrt(qs))@H.conj().T
    r0=np.outer(u,u); rc=(1-c)*r0+c*I/4
    sig=T@rc@T.conj().T; p=T@r0@T.conj().T
    a=anti(sig,sig); a0=3*(2*c-c*c)/8
    worst=max(worst,qmin*qmin*a0-a,a-qmax*qmax*a0)
    zero=max(zero,abs(anti(p,p)))
    sharp=max(sharp,abs(anti(qmin*rc,qmin*rc)-qmin*qmin*a0))
assert max(worst,zero,sharp)<1e-12
print('2000 common passive contractions: max violation, pure loss coincidence, equality error',worst,zero,sharp)
# Arbitrary correlated pair phases and diagonal loss, randomized marker choices.
# Direct trace checks of the unnormalized overlap identity, not just Gaussian noise.
err=0
for _ in range(3000):
    a,b=rng.random(2); p=rng.dirichlet(np.ones(n))*rng.random(); q=rng.dirichlet(np.ones(n))*rng.random()
    phi=rng.uniform(-np.pi,np.pi,n); theta=phi+rng.normal(0,rng.random(),n)
    x=np.sqrt(p)*np.exp(1j*phi); y=np.sqrt(q)*np.exp(1j*theta)
    X=np.outer(x,x.conj()); Y=np.outer(y,y.conj()); Xd=np.diag(p); Yd=np.diag(q)
    A=(1-a)*X+a*Xd; B=(1-b)*Y+b*Yd
    base=np.trace(X@Y).real; diag=p@q; direct=np.trace(A@B).real
    err=max(err,abs(direct-diag-(1-a)*(1-b)*(base-diag)))
assert err<1e-12
print('3000 general correlated-phase/diagonal-loss overlap tests: max error',err)
# OU phase increments: each path phase has stationary variance sig2.
# Average product overlap; independent complete path selection per copy.
sig2=.16; c=.02; N=200000
print('lag/tau, analytic off/off overlap, Monte Carlo, analytic on/on, Monte Carlo')
for t in [0,.01,.1,1,3,10]:
    inc=max(0.,2*sig2*(-np.expm1(-t))); phases=rng.normal(0,np.sqrt(inc),(N,n))
    base=np.abs(np.mean(np.exp(1j*phases),axis=1))**2
    # If either copy projects, overlap with an unprojected balanced copy is 1/4;
    # if both project independently, overlap is the indicator of equal paths.
    f=(rng.random(N)<c); g=(rng.random(N)<c); direct=base.copy()
    direct[f^g]=.25; both=f&g; direct[both]=(rng.integers(n,size=both.sum())==rng.integers(n,size=both.sum()))
    v0=.25+.75*np.exp(-inc); v1=.25+(1-c)**2*(v0-.25)
    assert abs(base.mean()-v0)<.005 and abs(direct.mean()-v1)<.005
    print(t, v0,base.mean(),v1,direct.mean())
# Classical independent phase kick exactly realizes the postulated dephasing.
F=np.exp(2j*np.pi*np.arange(n)[:,None]*np.arange(n)[None,:]/n)
err=0
for _ in range(1000):
    X=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); r=X@X.conj().T; r/=np.trace(r)
    c=rng.random(); d=sum(z[:,None]*r*z[None,:].conj() for z in F.T)/n
    err=max(err,np.max(abs((1-c)*r+c*d-((1-c)*r+c*np.diag(np.diag(r))))))
assert err<1e-12
print('1000 exact classical phase-channel controls, max error',err)
# Conservative independent-pair upper limits, perfect single-photon input and
# certified lower joint coincidence readout efficiency; all prepared pairs counted.
qmin=.90; eta=.95
for N,k in [(1000,0),(10000,0),(100000,0),(10000,10),(10000,100)]:
    upper=beta.ppf(.95,k+1,N-k) if k<N else 1.
    x=upper/(eta*qmin**2*3/8); cap=1-sqrt(max(0,1-x))
    print('N, coincidences, one-sided upper observed A, independent c cap',N,k,upper,cap)
print('all checks passed')
