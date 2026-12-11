"""Autonomous history-clock memory and local projection-noise echo.
Units hbar=1, single-spin hopping frequency g=1. Not a gravitational model.
Requires numpy and scipy. Run: python autonomous_record_echo_audit.py
"""
import numpy as np
from scipy.linalg import expm
from scipy.sparse import diags, kron, eye, csr_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import jv, binom
from scipy.stats import binom as binom_dist

def Hclock(N,g=1.):
    off=g*np.sqrt(np.arange(1,N+1)*np.arange(N,0,-1))
    return diags([off,off],[-1,1],format='csr')

def echo(N,lam,g=1.):
    T=np.pi/(2*g); H=Hclock(N,g); v=np.zeros(N+1,complex); v[0]=1
    K=-1j*H-lam*diags(np.arange(N+1),format='csr')
    w=expm_multiply(T*K,v)
    r=expm_multiply(T*K.getH(),w)
    a=expm(T*np.array([[0.,-1j*g],[-1j*g,-lam]]))[:,0]
    predicted=float(np.vdot(a,a).real)**N
    direct=np.vdot(v,r).real
    return direct,predicted

def completion(N,lam,g=1.):
    T=np.pi/(2*g); H=Hclock(N,g); n=N+1; I=eye(n,format='csr')
    # column-major vectorization: commutator and each memory bit's dephasing
    L=-1j*(kron(I,H)-kron(H.T,I))-lam*diags(np.abs(np.arange(n)[:,None]-np.arange(n)[None,:]).ravel(order='F'))
    v=np.zeros(n*n,complex); v[0]=1
    rho=expm_multiply(T*L.tocsr(),v).reshape((n,n),order='F')
    assert abs(np.trace(rho)-1)<1e-9
    assert np.linalg.eigvalsh(rho).min()>-1e-9
    assert abs(np.trace(H@rho))<1e-8
    return rho[-1,-1].real

def full_history_check(N,lam):
    # Explicit clock times all memory strings, including the source as bit 0.
    n=2**(N+1); H=np.zeros(((N+1)*n,)*2,complex)
    for j in range(N):
        g=np.sqrt((j+1)*(N-j))
        for b in range(n):
            bnew=b ^ (((b>>j)&1)<<(j+1))
            a=j*n+b; z=(j+1)*n+bnew
            H[a,z]=H[z,a]=g
    # Independently construct restricted history embedding and local projectors.
    W=np.zeros((len(H),2*(N+1)))
    for branch in range(2):
        for j in range(N+1):
            b=branch*((1<<(j+1))-1)
            W[j*n+b,branch*(N+1)+j]=1
    Hred=W.T@H@W; Hexpected=np.kron(np.eye(2),Hclock(N).toarray())
    assert np.max(abs(H@W-W@Hred))<1e-12
    assert np.max(abs(Hred-Hexpected))<1e-12
    m=len(Hred); d=np.zeros((m,m))
    for r in range(1,N+1):
        vals=np.array([(i%n>>r)&1 for i in range(len(H))]); p=W.T@(vals[:,None]*W)
        assert np.max(abs(vals[:,None]*W-W@p))<1e-12
        e=np.diag(p); d-=lam*(e[:,None]-e[None,:])**2
    def generator(Hh):
        return -1j*(np.kron(np.eye(m),Hh)-np.kron(Hh.T,np.eye(m)))+np.diag(d.ravel(order='F'))
    psi=np.zeros(m,complex); psi[0]=psi[N+1]=1/np.sqrt(2)
    rho=np.outer(psi,psi.conj()).ravel(order='F')
    T=np.pi/2
    fin=(expm(T*generator(-Hred))@expm(T*generator(Hred))@rho).reshape((m,m),order='F')
    return abs(2*fin[0,N+1])

if __name__=='__main__':
    max_err=0.; max_full_err=0.
    for N in [1,2,4,8,16]:
        H=Hclock(N); e=np.zeros(N+1); e[0]=1
        for t in np.linspace(0,np.pi,17):
            w=expm_multiply(-1j*t*H,e)
            theory=binom_dist.pmf(np.arange(N+1),N,np.sin(t)**2)
            max_err=max(max_err,np.max(abs(abs(w)**2-theory)))
        for lam in [0,.01,.1,.5,1,2,5,10,20,100]:
            a,b=echo(N,lam); max_err=max(max_err,abs(a-b))
    for N in [1,2,3]:
        for lam in [0,.1,1.,10.]:
            max_full_err=max(max_full_err,abs(full_history_check(N,lam)-echo(N,lam)[0]))
    print('max binomial and echo disagreement:',max_err)
    print('max explicit local Hamiltonian/projector master equation disagreement:',max_full_err)
    print('N=8, lambda/g, echo, conditional branch-1 record completion')
    for lam in [0,.01,.1,.5,1,2,5,10,20,100,1000]:
        print(f'{lam:8g} {echo(8,lam)[0]:.9f} {completion(8,lam):.9f}')
    # Ground-state disturbance: D^dagger(H)=-lambda H on branch 1.
    for N in [1,4,8,16]:
        H=Hclock(N).toarray(); j=np.arange(N+1); D_H=-abs(j[:,None]-j[None,:])*H
        assert np.allclose(D_H,-H)
        assert abs(np.linalg.eigvalsh(H)[0]+N)<1e-10
    print('ground-state initial injection = N*lambda*hbar*g, verified N=1,4,8,16')
    # Semi-infinite uniform chain, clock initially at boundary; Bessel solution.
    print('semi-infinite uniform chain: gt, probability first 10 cells written (branch 1), norm')
    for t in [1,5,10,20,50,100,200]:
        j=np.arange(int(2*t+20*np.sqrt(t)+100))
        w=jv(j,2*t)+jv(j+2,2*t)
        p=abs(w)**2
        print(f'{t:8g} {p[10:].sum():.9f} {p.sum():.12f}')
    print('done')
