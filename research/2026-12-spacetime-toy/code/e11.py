import sys
from lib import *
import scipy.sparse.linalg as sla
h,tau,k=0.5,1.0,4
def setup(n):
    B=bits(n); psi0=np.ones(2**n,complex)/np.sqrt(2**n); return B,psi0
def run(n,J,B,psi0,iters=300,mix=0.3):
    pairs=allpairs(n)
    for it in range(iters):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
        Jn={p:k*I[p] for p in pairs}; d=max(abs(Jn[p]-J[p]) for p in pairs)
        J={p:(1-mix)*J[p]+mix*Jn[p] for p in pairs}
        if d<1e-7: break
    return J,it+1,d
def graph(J,n,th=0.3):
    m=max(J.values()); E=[p for p in J if J[p]>th*m]; deg=np.bincount(np.array(E).ravel(),minlength=n) if E else np.zeros(n,int)
    return E,deg,ncomp(E,n)
which=sys.argv[1]
if which=='scratch':
    n=10;B,psi0=setup(n)
    print("TEST 1: can the winning rule BUILD space from scratch? (h=0.5, tau=1, k=4)")
    for s in range(4):
        rng=np.random.default_rng(s); J,it,d=run(n,{p:rng.uniform(0,1) for p in allpairs(n)},B,psi0)
        E,deg,c=graph(J,n); print(f" random start {s}: settled={d<1e-6} links={len(E)} pieces={c} deg={deg.tolist()}")
    for s in range(3):
        rng=np.random.default_rng(s); J,it,d=run(n,{p:0.05*rng.uniform(0,1) for p in allpairs(n)},B,psi0)
        E,deg,c=graph(J,n); print(f" weak random start {s}: settled={d<1e-6} maxJ={max(J.values()):.3f} links={len(E)} pieces={c} deg={deg.tolist()}")
if which=='big':
    n=12;B,psi0=setup(n)
    print("TEST 2: bigger universe, 12 particles. 1D ring vs 2D grid (3x4 torus) - which survives?")
    ring12={p:(1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0) for p in allpairs(n)}
    def tor(i): return divmod(i,4)
    grid={}
    for p in allpairs(n):
        (r1,c1),(r2,c2)=tor(p[0]),tor(p[1]); dr=min(abs(r1-r2),3-abs(r1-r2)); dc=min(abs(c1-c2),4-abs(c1-c2))
        grid[p]=1.0 if dr+dc==1 else 0.0
    for name,J0 in [('ring',ring12),('grid',grid)]:
        for eps in [0.0,0.2]:
            rng=np.random.default_rng(7); Jk={p:(J0[p]*(1+eps*rng.normal()) if J0[p] else eps*rng.uniform()*0.5) for p in J0}
            J,it,d=run(n,Jk,B,psi0,iters=200)
            E,deg,c=graph(J,n); kept=sum(1 for p in E if J0[p]); 
            print(f" {name} kick={eps}: settled={d<1e-6} links={len(E)} (orig links kept {kept}/{int(sum(J0.values()))}) pieces={c} deg={deg.tolist()}")
