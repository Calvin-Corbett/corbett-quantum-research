"""Combining toys: Calvin's catalog ideas I21/I22 (the past as an index / the whole history underlies
the present) and I10 (noise isn't random) applied to the self-consistent spacetime loop.

M1  heavier memory: J <- (1-m) J + m*k*I with small m (links remember much more of their past)
M2  whole-history: the quantum state is NOT reset each round; it keeps evolving while the links
    update from its current entanglement (the past stays inside the state)
N1  white noise: each particle gets its own random nudge each round
N2  patterned noise: nudges correlated in space (smooth over neighbors) and in time (slow drift)
Each is tested on: ring (1D), 3x4 torus grid (2D), and random start (space from scratch).
"""
import sys, numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
from lib import *
n=12; B=bits(n); D=2**n; psi0=np.ones(D,complex)/np.sqrt(D)
h0,tau,k=0.5,1.0,4.0
pairs=allpairs(n)
def tor(i): return divmod(i,4)
GRID={p:1.0 if (min(abs(tor(p[0])[0]-tor(p[1])[0]),3-abs(tor(p[0])[0]-tor(p[1])[0]))+min(abs(tor(p[0])[1]-tor(p[1])[1]),4-abs(tor(p[0])[1]-tor(p[1])[1])))==1 else 0.0 for p in pairs}
RING={p:1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0 for p in pairs}
def start(kind,seed):
    rng=np.random.default_rng(seed)
    if kind=='random': return {p:rng.uniform(0,1) for p in pairs}
    J0=GRID if kind=='grid' else RING
    return {p:(J0[p]*(1+0.1*rng.normal()) if J0[p] else 0.05*rng.uniform()) for p in pairs}
def build_h(J,hvec):
    # Ising links plus per-particle transverse nudges h_i
    H=build(n,J,'ising',0.0,B)
    import scipy.sparse as sp
    idx=np.arange(D); rows=[];cols=[];vals=[]
    for i in range(n):
        rows+=list(idx); cols+=list(idx^(1<<(n-1-i))); vals+=[-hvec[i]]*D
    return H+sp.csr_matrix((vals,(rows,cols)),shape=(D,D))
def judge(J,kind):
    m=max(J.values())
    if m<1e-3: return 'VACUUM'
    E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n); c=ncomp(E,n)
    if len(E)>=40: return f'BLOB(links={len(E)})'
    tgt=GRID if kind=='grid' else RING
    if kind!='random' and all(tgt[p] for p in E) and len(E)==int(sum(tgt.values())) and c==1: return f'{kind.upper()} SURVIVES'
    if kind=='random' and c==1 and len(E)<=2*n and max(deg)<=4: return f'SPACE-LIKE? links={len(E)} deg={deg.tolist()}'
    return f'broken(links={len(E)},pieces={c},deg={deg.tolist()})'
def run(args):
    mode,kind,seed=args; rng=np.random.default_rng(1000+seed)
    J=start(kind,seed); psi=psi0.copy(); hvec=np.full(n,h0); mix=0.3
    if mode=='M1': mix=0.05
    drift=rng.normal(size=n)
    iters=600 if mode=='M1' else 200
    for it in range(iters):
        if mode=='N1': hvec=h0*(1+0.5*rng.normal(size=n))
        if mode=='N2':
            drift=0.9*drift+np.sqrt(1-0.81)*rng.normal(size=n)          # slow in time
            sm=np.array([(drift[i]+drift[(i-1)%n]+drift[(i+1)%n])/3 for i in range(n)])  # smooth in space
            hvec=h0*(1+0.5*sm)
        H=build_h(J,hvec)
        src=psi if mode=='M2' else psi0
        psi=sla.expm_multiply(-1j*tau*H,src)
        I=MI(psi,n); Jn={p:k*I[p] for p in pairs}
        d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:(1-mix)*J[p]+mix*Jn[p] for p in pairs}
        if mode in('M1','base') and d<1e-6: break
    return mode,kind,seed,judge(J,kind),round(max(J.values()),3)
if __name__=='__main__':
    jobs=[(m,kd,s) for m in ['base','M1','M2','N1','N2'] for kd in ['ring','grid','random'] for s in range(3)]
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
