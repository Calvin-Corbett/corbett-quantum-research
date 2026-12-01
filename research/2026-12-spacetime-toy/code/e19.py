"""e18 multiplied the graphity terms into the update, which tipped the marginal k*I fixed point into
collapse/vacuum (implementation choice, not a test of the idea). Graphity ADDS energy terms, so:
    J_new = max(0, k*I_ij + lam*C_ij - mu*(|d_i - v| + |d_j - v|))
C_ij = number of true 4-cycles (back-and-forth walks removed) the link closes in the CURRENT strong-link graph (J > 0.3 max), counted
with plain integers so there is no rich-get-richer normalization; d_i = strong links at point i."""
import numpy as np, scipy.sparse.linalg as sla, multiprocessing as mp
from lib import *
import e16
n=12; pairs=allpairs(n); B=e16.B; psi0=e16.psi0; tau,h,k=1.0,0.5,4.0
def update(J,I,lam,mu,v):
    m=max(J.values()); A=np.zeros((n,n))
    for (i,j),x in J.items():
        if x>0.3*m: A[i,j]=A[j,i]=1
    d=A.sum(1); A3=A@A@A
    # true 4-cycles through i-j: 3-step walks i->j minus the back-and-forth ones (A3 - d_i - d_j + A_ij)
    C=np.maximum(0, A3 - d[:,None] - d[None,:] + A)
    return {p:max(0.0,k*I[p]+lam*C[p]-mu*(abs(d[p[0]]-v)+abs(d[p[1]]-v))) for p in pairs}
def run(args):
    kind,lam,mu,v,seed=args; J=e16.start(kind,seed)
    for it in range(250):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
        Jn=update(J,I,lam,mu,v); dd=max(abs(Jn[p]-J[p]) for p in pairs)
        J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if dd<1e-6: break
    m=max(J.values())
    if m<1e-3: return kind,lam,mu,seed,'VACUUM'
    E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n)
    tgt=e16.GRID if kind=='grid' else e16.RING; kept=sum(1 for p in E if tgt[p])
    ok = kind!='random' and kept==len(E)==int(sum(tgt.values())) and ncomp(E,n)==1
    return kind,lam,mu,seed,(f'{kind.upper()} SURVIVES' if ok else f'links={len(E)} kept={kept} pieces={ncomp(E,n)} deg={deg.tolist()}'),('settled' if dd<1e-6 else 'moving')
if __name__=='__main__':
    jobs=[]
    for lam,mu in [(0.05,0.3),(0.05,1.0),(0.2,1.0),(0.2,3.0),(0.5,3.0),(0,1.0)]:
        jobs+= [('grid',lam,mu,4,0),('grid',lam,mu,4,1),('random',lam,mu,4,0)]
    print("start lam mu seed -> result")
    with mp.Pool(2) as P:
        for r in P.imap(run,jobs): print(*r,flush=True)
