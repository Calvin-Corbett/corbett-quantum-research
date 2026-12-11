"""Ready/outgoing carrier model. Not a gravity derivation. NumPy/SciPy.
Free energy is degenerate; dissipative transfer is postulated.
"""
import numpy as np
from scipy.linalg import expm
I=np.eye(4,dtype=complex)
VA=np.outer(I[:,2],I[:,0]); VB=np.outer(I[:,3],I[:,1]); V=VA+VB
psi0=(I[:,0]+I[:,1])/np.sqrt(2); rho0=np.outer(psi0,psi0.conj())
X=np.kron(np.eye(2),np.array([[0,1],[1,0]])); Pout=np.diag([0,0,1,1])
def generator(ops):
    L=np.zeros((16,16),complex)
    for A in ops:
        B=A.conj().T@A
        L+=np.kron(A.conj(),A)-.5*(np.kron(I,B)+np.kron(B.T,I))
    return L
def ops(k,eta):
    return [np.sqrt(k*(1-eta))*V,np.sqrt(k*eta)*VA,np.sqrt(k*eta)*VB]
def state(L,t,rho=rho0):
    return (expm(L*t)@rho.flatten(order='F')).reshape(4,4,order='F')
rng=np.random.default_rng(20261211); err=0.
for i in range(300):
    k=10**rng.uniform(-2,2); eta=rng.random(); t=10**rng.uniform(-2,2)
    K=ops(k,eta); L=generator(K); R=state(L,t)
    q=-np.expm1(-k*t); vis=1-eta*q
    assert np.min(np.linalg.eigvalsh(R))>-1e-10
    assert abs(np.trace(R)-1)<1e-10
    K2=[K[0],(K[1]+K[2])/np.sqrt(2),(K[1]-K[2])/np.sqrt(2)]
    err=max(err,abs(np.trace(Pout@R).real-q),abs(np.trace(X@R).real-vis),np.max(abs(generator(K2)-L)))
assert err<1e-10
print('300 random tests, maximum absolute error',err)
for kt in [.1,1,3,10]:
    for eta in [0,.5,1]:
        R=state(generator(ops(1,eta)),kt)
        print('kt, eta, completion, exact-labelled probability, joint visibility',kt,eta,np.trace(Pout@R).real,eta*(-np.expm1(-kt)),np.trace(X@R).real)
for i in range(100):
    p=rng.random(); phase=rng.uniform(0,2*np.pi); q=rng.random(); eta=rng.random()
    psi=np.array([np.sqrt(p),np.sqrt(1-p)*np.exp(1j*phase),0,0])
    A=[np.sqrt(1-q)*np.diag([1,1,0,0]),np.sqrt(q*(1-eta))*V,np.sqrt(q*eta)*VA,np.sqrt(q*eta)*VB]
    joint=np.stack([a@psi for a in A],axis=1)
    reduced=joint@joint.conj().T
    model=state(generator(ops(1,eta)),-np.log1p(-q),np.outer(psi,psi.conj()))
    assert np.max(abs(reduced-model))<1e-12
    assert abs(np.linalg.norm(joint)-1)<1e-12
print('100 arbitrary pure inputs: ordinary dilation reproduces channel, with reversible full state')
