from lib import *
import scipy.sparse.linalg as sla, multiprocessing as mp
n=12; B=bits(n); psi0=np.ones(2**n,complex)/np.sqrt(2**n); S=1-2*B.astype(float)
def tor(i): return divmod(i,4)
grid={};ring={}
for p in allpairs(n):
    (r1,c1),(r2,c2)=tor(p[0]),tor(p[1]); dr=min(abs(r1-r2),3-abs(r1-r2)); dc=min(abs(c1-c2),4-abs(c1-c2))
    grid[p]=1.0 if dr+dc==1 else 0.0
    ring[p]=1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0
def corr(psi):
    pr=np.abs(psi)**2; z=S.T@pr
    return {p:abs((S[:,p[0]]*S[:,p[1]])@pr - z[p[0]]*z[p[1]]) for p in allpairs(n)}
def job(args):
    shape,h,tau,k=args; J0=grid if shape=='grid' else ring; pairs=allpairs(n)
    rng=np.random.default_rng(3); J={p:(J0[p]*(1+0.1*rng.normal()) if J0[p] else 0.05*rng.uniform()) for p in pairs}
    for it in range(150):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); C=corr(psi)
        Jn={p:k*C[p] for p in pairs}; d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if d<1e-6: break
    m=max(J.values()); E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n) if E else np.zeros(n,int)
    kept=sum(1 for p in E if J0[p]); tot=int(sum(J0.values()))
    return (shape,h,tau,k,d<1e-5,len(E),kept,tot,ncomp(E,n),deg.tolist(),m)
if __name__=='__main__':
    print("IDEA J: pairwise entanglement gets DILUTED when a particle has more neighbors -> rule always prefers 1D lines.")
    print("Swap the glue for plain correlation (not diluted the same way): J = k * |<ZiZj> - <Zi><Zj>|")
    ps=[(s,h,t,k) for s in ['grid','ring'] for h in [0.2,0.5,1.0] for t in [0.3,0.6,1.0] for k in [2,4]]
    with mp.Pool(2) as P:
        for r in P.imap(job,ps):
            s,h,t,k,ok,L,kept,tot,c,deg,m=r
            tag='SURVIVES' if (kept==tot and L==tot and c==1 and m>1e-3) else ''
            print(f"{s} h={h} tau={t} k={k}: settled={ok} maxJ={m:.2f} links={L} kept={kept}/{tot} pieces={c} deg={deg} {tag}",flush=True)
