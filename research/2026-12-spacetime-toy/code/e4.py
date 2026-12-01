from lib import *
n=10
print("FOUND: Ising h=2, beta=20: a ring is a FIXED POINT. Is it STABLE? Kick it and see if it comes back.")
def fE(b):
    return lambda I:{p:np.exp(b*(I[p]/max(I.values())-1)) for p in I}
def stat(J):
    m=max(J.values()); E,deg,c=summarize(J,n,0.3)
    rv=[J[tuple(sorted((i,(i+1)%n)))]/m for i in range(n)]
    return f"links={len(E):2d} pieces={c} deg={deg.tolist()} ring-links min/max={min(rv):.2f}/{max(rv):.2f}"
for h in [1.5,2.0,3.0]:
  for b in [10,20,40]:
    line=[]
    for eps in [0.01,0.1,0.3]:
        rng=np.random.default_rng(5)
        J0={p:(1+eps*rng.normal() if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else eps*rng.uniform()) for p in allpairs(n)}
        J,it,d=loop(n,J0,'ising',h,fE(b),mix=0.3,iters=300)
        E,deg,c=summarize(J,n,0.3)
        ok = len(E)==n and c==1 and all(deg==2)
        line.append(f"kick {eps}: {'RING SURVIVES' if ok else 'breaks -> links=%d pieces=%d'%(len(E),c)} (it={it})")
    print(f"h={h} beta={b}: "+" | ".join(line))
