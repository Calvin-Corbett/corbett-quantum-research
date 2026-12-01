"""Quantum-graphity add-on (Konopka-Markopoulou-Severini 2008 style) on top of the entanglement loop.

Their energy has two pieces: a VALENCE term (each point prefers v links) and a LOOP term
(links that close short cycles are rewarded). Our glue is pairwise, so it can't see loops.
Here the update becomes
    J_new = k * I_ij * (1 + lam * C_ij) * exp(-mu * [(d_i - v)^2 + (d_j - v)^2])
C_ij = weighted count of closed 4-step loops through the link, (W^3)_ij * W_ij, normalized
d_i  = weighted number of links at point i, W = J / max J
lam = 0, mu = 0 is the plain loop from before.
Tested on: 2D 3x4 torus grid (v=4), 1D ring (v=2), and random starts.
"""
import numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
from lib import *
import e16
n=12; pairs=allpairs(n); B=e16.B; psi0=e16.psi0; tau, h = 1.0, 0.5
def mat(J):
    W=np.zeros((n,n))
    for (i,j),v in J.items(): W[i,j]=W[j,i]=v
    return W/max(W.max(),1e-12)
def update(J,I,k,lam,mu,v):
    W=mat(J); W3=W@W@W; C=W3*W; C=C/max(C.max(),1e-12); d=W.sum(1)
    return {p:k*I[p]*(1+lam*C[p])*np.exp(-mu*((d[p[0]]-v)**2+(d[p[1]]-v)**2)) for p in pairs}
def run(args):
    kind,lam,mu,v,seed=args
    J=e16.start(kind,seed)
    for it in range(250):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
        Jn=update(J,I,4.0,lam,mu,v); d=max(abs(Jn[p]-J[p]) for p in pairs)
        J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if d<1e-6: break
    m=max(J.values())
    if m<1e-3: return kind,lam,mu,v,seed,'VACUUM',it+1
    E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n)
    tgt=e16.GRID if kind=='grid' else e16.RING
    kept=sum(1 for p in E if tgt[p])
    if kind!='random' and kept==len(E)==int(sum(tgt.values())) and ncomp(E,n)==1: verdict=f'{kind.upper()} SURVIVES'
    else: verdict=f'links={len(E)} pieces={ncomp(E,n)} deg={deg.tolist()}'
    return kind,lam,mu,v,seed,verdict,('settled' if d<1e-6 else 'moving')
if __name__=='__main__':
    jobs=[]
    for lam,mu in [(0,0),(2,0),(5,0),(0,0.3),(2,0.3),(5,0.3),(5,1.0)]:
        for s in range(2): jobs.append(('grid',lam,mu,4,s))
        jobs.append(('ring',lam,mu,2,0))
        jobs.append(('random',lam,mu,4,0))
    print("start lam(loop reward) mu(valence) v seed -> result")
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
