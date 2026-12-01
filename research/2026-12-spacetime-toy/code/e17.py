"""Follow-up on e16: patterned noise (N2) turned two random starts into clean closed loops.
Is that real? 8 seeds each for no noise / white noise / patterned noise, from random starts.
Record the graph at rounds 200, 300 and 400 to see whether the loops persist or are a snapshot."""
import numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
import e16
from lib import *
n=e16.n
def shape(J):
    m=max(J.values()); E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n)
    return frozenset(E), ncomp(E,n), bool(all(deg==2)), len(E)
def run(args):
    mode,seed=args; rng=np.random.default_rng(1000+seed)
    J=e16.start('random',seed); hvec=np.full(n,e16.h0); drift=rng.normal(size=n); snaps={}
    for it in range(1,401):
        if mode=='white': hvec=e16.h0*(1+0.5*rng.normal(size=n))
        if mode=='pattern':
            drift=0.9*drift+np.sqrt(1-0.81)*rng.normal(size=n)
            sm=np.array([(drift[i]+drift[(i-1)%n]+drift[(i+1)%n])/3 for i in range(n)]); hvec=e16.h0*(1+0.5*sm)
        psi=sla.expm_multiply(-1j*e16.tau*e16.build_h(J,hvec),e16.psi0); I=MI(psi,n)
        J={p:0.7*J[p]+0.3*e16.k*I[p] for p in e16.pairs}
        if it in(200,300,400): snaps[it]=shape(J)
    s2,s3,s4=snaps[200],snaps[300],snaps[400]
    same = s2[0]==s3[0]==s4[0]
    return mode,seed,[(s[1],s[2],s[3]) for s in (s2,s3,s4)],same
if __name__=='__main__':
    jobs=[(m,s) for m in ['none','white','pattern'] for s in range(8)]
    print("mode seed  [(pieces, every-node-has-2-links, links) at rounds 200/300/400]  same-graph-all-three")
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
