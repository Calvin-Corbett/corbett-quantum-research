"""Four-path tetrahedral marker benchmark. Python 3, NumPy, SciPy.
Synthetic model only. No raw experimental fit or claim of priority.
"""
import numpy as np
from scipy.optimize import differential_evolution
from math import sqrt, log, ceil
rng=np.random.default_rng(20261211)
R=np.array([[1,1/sqrt(3),1/sqrt(3),1/sqrt(3)],
            [0,*[sqrt(2/3)*np.exp(2j*np.pi*k/3) for k in range(3)]]])
M=R.T; G=M@M.conj().T; P=G/2; I=np.eye(4); plus=np.ones(4)/2
B=(2+sqrt(3))/4; cstar=1-sqrt(3)/2
assert np.allclose(R@R.conj().T,2*np.eye(2))
assert np.allclose(P@P,P) and np.allclose(np.diag(P),.5)
assert np.allclose(np.linalg.eigvalsh(G),[0,0,2,2])
# Explicit classical decomposition at the exact boundary.
Q=G/np.abs(G); C=Q@Q.conj().T/4
assert np.allclose(C,(1-cstar)*G+cstar*I)
for c in np.linspace(cstar,1,101):
    a=(1-c)/(1-cstar)
    assert np.allclose(a*C+(1-a)*I,(1-c)*G+c*I)
print('rank-2 projector eigenvalues',np.linalg.eigvalsh(P))
print('classical ceiling and optimal eraser',B,'sharp dephasing boundary',cstar)
print('boundary decomposition max residual',np.max(abs(C-((1-cstar)*G+cstar*I))))
# Independent maximization over three phase variables.
def score(z):return np.vdot(z,P@z).real/4
opt=differential_evolution(lambda x:-score(np.r_[1,np.exp(1j*x)]),[(0,2*np.pi)]*3,seed=115,tol=1e-11)
assert abs(-opt.fun-B)<1e-9
print('independent phase optimization',-opt.fun)
# Direct random-phase and attenuating filters; explicit classical mixtures.
Z=np.exp(2j*np.pi*rng.random((20000,4))); A=rng.random((20000,4))
sc=lambda z: np.einsum('bi,ij,bj->b',z.conj(),P,z).real/4
assert sc(Z).max()<=B+1e-12 and sc(A*Z).max()<=B+1e-12
print('20000 random phase and loss cases: maxima',sc(Z).max(),sc(A*Z).max())
# Hermite majorant checked over 100001 points; exact proof in note.
a=1/3; f0=sqrt(a); fp=1/(2*f0); k=(1-f0-fp*(1-a))/(1-a)**2
x=np.linspace(0,1,100001); poly=f0+fp*(x-a)+k*(x-a)**2
assert min(poly-np.sqrt(x))>=-1e-15
# Independent sphere grid and optimum POVM.
r=np.array([[0,0,1],*[[2*sqrt(2)/3*np.cos(2*np.pi*k/3),2*sqrt(2)/3*np.sin(2*np.pi*k/3),-1/3] for k in range(3)]])
n=100000; z=1-2*(np.arange(n)+.5)/n; theta=np.pi*(3-sqrt(5))*np.arange(n)
xyz=np.c_[np.sqrt(1-z*z)*np.cos(theta),np.sqrt(1-z*z)*np.sin(theta),z]
u=np.clip((1+xyz@r.T)/2,0,1)
F=np.sum(np.sqrt(u),axis=1)**2/8
assert F.max()<=B+1e-12 and B-F.max()<1e-5
print('100000-direction sphere maximum',F.max())
# Two-output projective receiver (numerical optimum, not used in proof).
F2=(np.sum(np.sqrt(u),axis=1)**2+np.sum(np.sqrt(1-u),axis=1)**2)/16
print('two-output sphere grid maximum',F2.max(),'edge-axis achievable',(1+sqrt(2/3))/2)
# Direct POVM calculation. An outcome has effect |v><v|, unnormalized electron amplitude R.T@v* /2.
def povm_fid(vectors):
    amp=M@vectors.conj()/2
    return np.sum(np.sum(abs(amp),axis=0)**2/4)
assert abs(povm_fid(R/sqrt(2))-B)<1e-12
max_random=0
for _ in range(3000):
    V=rng.normal(size=(2,6))+1j*rng.normal(size=(2,6)); e,w=np.linalg.eigh(V@V.conj().T); V=(w/np.sqrt(e))@w.conj().T@V
    assert np.allclose(V@V.conj().T,np.eye(2))
    f=povm_fid(V); max_random=max(max_random,f); assert f<=B+1e-12
print('3000 random rank-one POVMs, max',max_random,'tetrahedral POVM',povm_fid(R/sqrt(2)))
# Postselection attack: diagonal loss makes accepted classical state pass with probability 1.
filt=G[:,0]; p_loss=np.vdot(filt/2,filt/2).real; w_loss=score(filt)
assert abs(p_loss-.5)<1e-12 and abs(w_loss/p_loss-1)<1e-12
print('postselection attack accepted score',w_loss/p_loss,'acceptance',p_loss,'all-trial score',w_loss)
# Explicit 8D controlled unitary and path-dephasing channel, reversal.
U=np.zeros((8,8),complex)
for j,a in enumerate(R.T): U[2*j:2*j+2,2*j:2*j+2]=np.column_stack([a,[-a[1].conj(),a[0].conj()]])
assert np.allclose(U@U.conj().T,np.eye(8))
initial=np.kron(plus,[1,0]); psi=U@initial; joint=np.outer(psi,psi.conj()); diagonal=joint*np.kron(I,np.ones((2,2)))
T=np.kron(np.outer(plus,plus),np.eye(2)); maxerr=0
for c in np.linspace(0,1,101):
    rho=(1-c)*joint+c*diagonal
    reduced=np.trace(rho.reshape(4,2,4,2),axis1=1,axis2=3)
    W=np.trace(P@reduced).real; echo=np.trace(T@U.conj().T@rho@U).real
    # Tetrahedral photon measurement followed by diagonal phase correction.
    assisted=0
    for v in (R/sqrt(2)).T:
        A0=np.kron(np.eye(4),v.conj()[None,:]); sub=A0@rho@A0.conj().T
        phase=np.exp(-1j*np.angle(M@v.conj())); fixed=phase[:,None]*sub*phase.conj()[None,:]
        assisted+=np.vdot(plus,fixed@plus).real
    maxerr=max(maxerr,abs(W-(1-c/2)),abs(echo-(1-.75*c)),abs(assisted-((1-c)*B+c/4)))
assert maxerr<1e-12
print('101 full joint channel/echo tests max error',maxerr)
# Arbitrary mode-dependent final path-diagonal event mixtures, no path mixing after selection.
for _ in range(2000):
    a=rng.normal(size=4)+1j*rng.normal(size=4); a/=np.linalg.norm(a)
    c=rng.random(); d=rng.dirichlet(np.ones(4)); att=rng.random(4)
    rho=(1-c)*np.outer(a,a.conj())+c*np.diag(d)
    rho=att[:,None]*rho*att[None,:]
    assert np.trace(P@rho).real<=1-c/2+1e-12
print('2000 arbitrary event-mixture and diagonal loss tests passed')
# Conservative IID bounded-score planning; not an experimental confidence result.
# W expected = q(1-c/2), calibration budget delta on classical null only.
alpha=.01; beta=.10; delta=.005
for q,c in [(1,0),(.98,0),(.98,.02),(.98,.05),(.95,0),(.95,.02),(.90,0)]:
    w=q*(1-c/2); gap=w-B-delta
    N=ceil((sqrt(log(1/alpha)/2)+sqrt(log(1/beta)/2))**2/gap**2) if gap>0 else None
    print('q,c,expected score,gap,conservative N for 99% one-sided/90% power',q,c,w,gap,N)
print('all assertions passed')
