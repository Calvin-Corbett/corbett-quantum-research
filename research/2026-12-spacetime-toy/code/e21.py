"""Untested combination: finite time burst (kept space local, e7-e10) + per-particle connection budget
(cancels the dilution measured in e15). Budget: J_ij = k * I_ij / sqrt(S_i * S_j), S_i = sum_j I_ij.
Each particle's links are judged relative to that particle's own total entanglement, so a point with
4 neighbors isn't penalized for having 4. Tests: 2D grid kicks, 1D ring kicks, random starts, and a
control that asks whether ANY starting structure just freezes in place (which would mean the rule
selects nothing)."""
import numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
from lib import *
import e16
n=12; pairs=allpairs(n); B=e16.B; psi0=e16.psi0; tau,h=1.0,0.5
def step(J,k):
    psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
    S=np.zeros(n)
    for (i,j),v in I.items(): S[i]+=v; S[j]+=v
    return {p:k*I[p]/np.sqrt(S[p[0]]*S[p[1]]) for p in pairs}
def shape(J):
    m=max(J.values())
    if m<1e-3: return 'VACUUM',None
    E=frozenset(p for p in J if J[p]>0.3*m); deg=np.bincount(np.array(list(E)).ravel(),minlength=n)
    return f'links={len(E)} pieces={ncomp(E,n)} deg={deg.tolist()}',E
def run(args):
    kind,k,eps,seed=args; rng=np.random.default_rng(700+seed)
    if kind=='random': J={p:rng.uniform(0,1) for p in pairs}
    elif kind=='blob': J={p:1.0 for p in pairs}
    else:
        T=e16.GRID if kind=='grid' else e16.RING
        J={p:(T[p]*(1+eps*rng.normal()) if T[p] else eps*0.5*rng.uniform()) for p in pairs}
    for it in range(250):
        Jn=step(J,k); d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if d<1e-6: break
    txt,E=shape(J)
    if E is not None and kind in('grid','ring'):
        T=e16.GRID if kind=='grid' else e16.RING
        if E==frozenset(p for p in pairs if T[p]): txt=kind.upper()+' SURVIVES'
    return kind,k,eps,seed,txt,('settled' if d<1e-6 else 'moving')
if __name__=='__main__':
    jobs=[(kd,k,e,s) for k in (1.0,2.0) for kd,e in (('grid',0.1),('grid',0.3),('ring',0.3)) for s in range(2)]
    jobs+=[('random',k,0,s) for k in (1.0,2.0) for s in range(3)]+[('blob',1.0,0,0)]
    print("start k kick seed -> result")
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
