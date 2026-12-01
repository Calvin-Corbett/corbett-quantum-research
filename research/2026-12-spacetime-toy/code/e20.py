"""Checks on the e19 survivor (loop reward lam=0.5, valence mu=3, v=4):
A) entanglement OFF (k=0): do the graph rules alone hold the grid? If yes, entanglement is decoration.
B) bigger kicks (30%, 50%) with entanglement on.
C) does the link strength the grid settles at depend on k (i.e. does entanglement set anything)?"""
import numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
from lib import *
import e16, e19
n=12; pairs=e19.pairs
def run(args):
    k,eps,seed=args; e19.k=k
    rng=np.random.default_rng(500+seed)
    J={p:(e16.GRID[p]*(1+eps*rng.normal()) if e16.GRID[p] else eps*0.5*rng.uniform()) for p in pairs}
    for it in range(300):
        if k>0:
            psi=sla.expm_multiply(-1j*e19.tau*build(n,J,'ising',e19.h,e19.B),e19.psi0); I=MI(psi,n)
        else: I={p:0.0 for p in pairs}
        Jn=e19.update(J,I,0.5,3.0,4); dd=max(abs(Jn[p]-J[p]) for p in pairs)
        J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if dd<1e-6: break
    m=max(J.values())
    if m<1e-3: return k,eps,seed,'VACUUM',''
    E=[p for p in J if J[p]>0.3*m]; kept=sum(1 for p in E if e16.GRID[p])
    ok=kept==len(E)==24 and ncomp(E,n)==1
    gl=[J[p] for p in pairs if e16.GRID[p]]
    return k,eps,seed,('GRID SURVIVES' if ok else f'broken links={len(E)} kept={kept}'),f'grid-link J mean={np.mean(gl):.3f} spread={np.std(gl):.3f} settled={dd<1e-6}'
if __name__=='__main__':
    jobs=[(0.0,0.1,s) for s in range(2)]+[(0.0,0.3,s) for s in range(2)]+[(4.0,e,s) for e in (0.3,0.5) for s in range(3)]+[(2.0,0.1,0),(8.0,0.1,0)]
    print("k(entanglement weight) kick seed -> result")
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
