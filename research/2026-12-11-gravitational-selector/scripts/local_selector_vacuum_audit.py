"""Finite-dimensional selector audit, 2026-12-11.
Requires numpy. No claim of a continuum relativistic theory.
Units: hbar = 1; energy gap = 1 unless specified.
"""
import numpy as np
from numpy.linalg import eigh, norm

rng = np.random.default_rng(20261211)
I = np.eye(2)
X = np.array([[0,1],[1,0]], complex)
Y = np.array([[0,-1j],[1j,0]], complex)
Z = np.diag([1.,-1.])

def randvec(n):
    v = rng.normal(size=n)+1j*rng.normal(size=n)
    return v/norm(v)

def randbasis():
    a = randvec(2)
    return np.column_stack((a, [-a[1].conjugate(), a[0].conjugate()]))

def ground_cost(omega, H0, L, dB):
    v = np.kron(L, np.eye(dB)) @ omega
    return np.vdot(v,H0@v).real

def reduced(omega,dB):
    a=omega.reshape(2,dB)
    return a@a.conj().T

# Exact exclusive jumps: rank-one local Kraus operators; arbitrary local basis,
# arbitrary output states, and randomly chosen interacting Hamiltonian above a gap.
ratios=[]; worst=0.; sharp=[]
for _ in range(5000):
    omega=randvec(6); rho=reduced(omega,3); det=np.linalg.det(rho).real
    P=np.eye(6)-np.outer(omega,omega.conj())
    R=rng.normal(size=(6,6))+1j*rng.normal(size=(6,6))
    H0=P+P@R.conj().T@R@P/12
    gap=eigh(H0)[0][1]
    B=randbasis(); hs=np.exp(rng.uniform(-2,2,2)); power=0
    for a,h in zip(B.T,hs):
        L=np.sqrt(h)*np.outer(randvec(2),a.conj())
        assert abs(norm(L@a)**2-h)<1e-12
        power+=ground_cost(omega,H0,L,3)
    bound=gap*det*sum(hs)
    ratios.append(power/bound); worst=max(worst,bound-power)
    # Sharp lower bound with flat excited spectrum and optimal local reset,
    # even in an arbitrary measurement basis.
    opt=0.
    for a,h in zip(B.T,hs):
        v=rho@a; v/=norm(v)
        opt+=ground_cost(omega,P,np.sqrt(h)*np.outer(v,a.conj()),3)
    sharp.append(abs(opt-det*sum(hs)))
print('5000 randomized exact-jump tests:')
print(' min ratio observed / lower bound:',min(ratios))
print(' max bound violation:',worst)
print(' max sharp-example absolute error:',max(sharp))

# General contrast in the Schmidt basis. Random Kraus operators need not be diagonal.
worst=0.; sharp_err=0.
for _ in range(5000):
    w=rng.uniform(.001,.999)
    omega=np.array([np.sqrt(w),0,0,np.sqrt(1-w)])
    H0=np.eye(4)-np.outer(omega,omega)
    L=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
    r=np.sum(np.abs(L)**2,axis=0)
    rhs=w*(1-w)*(np.sqrt(r[0])-np.sqrt(r[1]))**2
    worst=max(worst,rhs-ground_cost(omega,H0,L,2))
    sharp_err=max(sharp_err,abs(rhs-ground_cost(omega,H0,np.diag(np.sqrt(r)),2)))
print('5000 arbitrary Schmidt-basis record tests:')
print(' max bound violation:',worst,' max diagonal saturation error:',sharp_err)

# Sharp stationary exact selection: local qubit + qutrit environment.
# |02>, |12> are degenerate stationary branches. The entangled ground state
# has support only on environment levels 0 and 1. Jumps preserve record branches.
print('Stationary exact-selection toy, dimensionless energy gap and hazard = 1:')
for w in [.001,.01,.1,.25,.5]:
    omega=np.zeros(6); omega[0]=np.sqrt(w); omega[4]=np.sqrt(1-w)
    H0=np.eye(6)-np.outer(omega,omega)
    P0=np.diag([1.,0]); P1=I-P0
    power=sum(ground_cost(omega,H0,L,3) for L in [P0,P1])
    assert norm(H0@np.eye(6)[:,2]-np.eye(6)[:,2])<1e-12
    assert norm(H0@np.eye(6)[:,5]-np.eye(6)[:,5])<1e-12
    print(f'w={w:.3f}, P*T/gap={power:.9f}, predicted={2*w*(1-w):.9f}')

# Ising chain: H=-J sum ZZ - g sum X, open boundaries, local central qubit.
# The record alternatives are just calibration inputs, not necessarily stationary
# branches of this Hamiltonian. This test concerns the instantaneous vacuum cost.
def op_at(A,i,N):
    r=np.array([[1.]])
    for j in range(N): r=np.kron(r,A if i==j else I)
    return r
N=6
xs=[op_at(X,i,N) for i in range(N)]
zs=[op_at(Z,i,N) for i in range(N)]
ys=[op_at(Y,i,N) for i in range(N)]
J=1.
print('Six-spin open Ising chain, one-site projective events at unit rate:')
print('g/J, gap/J, det(rho), lower bound/J, optimal axis power/J')
for g in [.5,1.,2.]:
    H=-J*sum(zs[i]@zs[i+1] for i in range(N-1))-g*sum(xs)
    es,vec=eigh(H); om=vec[:,0]; H0=H-es[0]*np.eye(2**N)
    center=N//2
    loc=[xs[center],ys[center],zs[center]]
    r=np.array([np.vdot(om,O@om).real for O in loc]); det=(1-r@r)/4
    # P+ and P- jumps at rate 1: power = (1/2)*<sigma_n H0 sigma_n>
    v=np.column_stack([O@om for O in loc]); G=(v.conj().T@H0@v).real/2
    ev,axes=eigh(G); bound=2*(es[1]-es[0])*det
    assert ev[0]>=bound-1e-10
    print(f'{g:.2f}, {es[1]-es[0]:.9f}, {det:.9f}, {bound:.9f}, {ev[0]:.9f}')

# Full energy conservation of a finite quantum channel: first AND second moments
# must be fixed. For each Kraus operator, the positive sum of commutator squares
# equals E*(H^2)-E*(H)H-H E*(H)+H^2. Verify algebra for random channels.
worst=0.
for _ in range(100):
    H=rng.normal(size=(3,3))+1j*rng.normal(size=(3,3)); H=(H+H.conj().T)/2
    v=rng.normal(size=(9,3))+1j*rng.normal(size=(9,3)); v,_=np.linalg.qr(v)
    ks=[v[i:i+3] for i in range(0,9,3)]
    adj=lambda A:sum(k.conj().T@A@k for k in ks)
    comm=lambda k:H@k-k@H
    lhs=sum(comm(k).conj().T@comm(k) for k in ks)
    rhs=adj(H@H)-adj(H)@H-H@adj(H)+H@H
    worst=max(worst,norm(lhs-rhs))
print('100 random channels, max commutator identity discrepancy:',worst)
