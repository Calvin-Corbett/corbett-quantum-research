from lib import *
import scipy.sparse.linalg as sla
n=10
print("IDEA H (your light-speed idea): use a SHORT burst of time instead of the frozen lowest-energy state.")
print("Entanglement can only spread so fast, so in a short time it only reaches near neighbors. Maybe that keeps space local.")
B=bits(n); D=2**n
psi0=np.ones(D,complex)/np.sqrt(D)   # all spins pointing along x (product state, zero entanglement)
def stat(J):
    m=max(J.values())
    rv=np.mean([J[tuple(sorted((i,(i+1)%n)))] for i in range(n)])/m
    far=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=3])/m
    E,deg,c=summarize(J,n,0.3); return rv,far,len(E),c,deg.tolist()
def run(J,tau,model,h,iters=150,mix=0.3,norm=True,k=1.0):
    pairs=allpairs(n)
    for it in range(iters):
        H=build(n,J,model,h,B); psi=sla.expm_multiply(-1j*tau*H,psi0)
        I=MI(psi,n)
        if norm: m=max(I.values()); Jn={p:I[p]/m for p in pairs}
        else: Jn={p:k*I[p] for p in pairs}
        d=max(abs(Jn[p]-J[p]) for p in pairs); J={p:(1-mix)*J[p]+mix*Jn[p] for p in pairs}
        if d<1e-6: break
    return J,it+1
for model,h in [('ising',0.0),('ising',0.5),('heis',0.0)]:
  for tau in [0.2,0.5,1.0,2.0]:
    J0={p:(1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0) for p in allpairs(n)}
    a=run(dict(J0),tau,model,h)
    rng=np.random.default_rng(0); b=run({p:rng.uniform(.1,1) for p in allpairs(n)},tau,model,h)
    ra=stat(a[0]); rb=stat(b[0])
    print(f"{model} h={h} tau={tau}: ring-start it={a[1]} near={ra[0]:.2f} far={ra[1]:.2f} links={ra[2]} pieces={ra[3]} deg={ra[4]} || random-start it={b[1]} near={rb[0]:.2f} far={rb[1]:.2f} links={rb[2]} pieces={rb[3]}")
