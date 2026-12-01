from lib import *
import scipy.sparse.linalg as sla, multiprocessing as mp
n=12; B=bits(n); psi0=np.ones(2**n,complex)/np.sqrt(2**n)
def tor(i): return divmod(i,4)
grid={}
for p in allpairs(n):
    (r1,c1),(r2,c2)=tor(p[0]),tor(p[1]); dr=min(abs(r1-r2),3-abs(r1-r2)); dc=min(abs(c1-c2),4-abs(c1-c2))
    grid[p]=1.0 if dr+dc==1 else 0.0
def job(args):
    h,tau,k=args; J=dict(grid); pairs=allpairs(n)
    rng=np.random.default_rng(3); J={p:(J[p]*(1+0.1*rng.normal()) if J[p] else 0.05*rng.uniform()) for p in pairs}
    for it in range(150):
        psi=sla.expm_multiply(-1j*tau*build(n,J,'ising',h,B),psi0); I=MI(psi,n)
        Jn={p:k*I[p] for p in pairs}; d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:0.7*J[p]+0.3*Jn[p] for p in pairs}
        if d<1e-6: break
    m=max(J.values()); E=[p for p in J if J[p]>0.3*m]; deg=np.bincount(np.array(E).ravel(),minlength=n) if E else np.zeros(n,int)
    kept=sum(1 for p in E if grid[p]); return (h,tau,k,d<1e-5,len(E),kept,ncomp(E,n),deg.tolist(),m)
if __name__=='__main__':
    grid_params=[(h,t,k) for h in [0.2,0.5,1.0,1.5] for t in [0.3,0.6,1.0] for k in [2,4,8]]
    with mp.Pool(4) as P:
        for r in P.imap(job,grid_params):
            h,t,k,ok,L,kept,c,deg,m=r
            tag='2D GRID SURVIVES' if (kept==24 and L==24 and c==1) else ''
            print(f"h={h} tau={t} k={k}: settled={ok} maxJ={m:.2f} links={L} grid-links-kept={kept}/24 pieces={c} deg={deg} {tag}",flush=True)
