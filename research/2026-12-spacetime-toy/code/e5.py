from lib import *
n=10
print("Ring was a fixed point but UNSTABLE (1% kick -> collapse to one link). Cause: dividing by the max = rich-get-richer.")
print("IDEA F: no normalization. J_ij = k * I_ij (entanglement directly sets coupling strength). Ising, field h=1.")
def stat(J):
    vals=np.array(list(J.values())); m=vals.max()
    E,deg,c=summarize(J,n,0.3)
    rv=[J[tuple(sorted((i,(i+1)%n)))] for i in range(n)]
    far=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=3])
    return f"maxJ={m:.3f} links={len(E):2d} pieces={c} deg={deg.tolist()} ring={np.mean(rv):.3f} far={far:.4f}"
for k in [0.5,1,2,4,8,16]:
    f=lambda I,k=k:{p:k*I[p] for p in I}
    rng=np.random.default_rng(5)
    Jr={p:(1+0.1*rng.normal() if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.05*rng.uniform()) for p in allpairs(n)}
    a=loop(n,Jr,'ising',1.0,f,mix=0.3,iters=400)
    rng=np.random.default_rng(0); b=loop(n,{p:rng.uniform(.1,1) for p in allpairs(n)},'ising',1.0,f,mix=0.3,iters=400)
    print(f"k={k:4}: kicked-ring it={a[1]:3d} {stat(a[0])}\n        random     it={b[1]:3d} {stat(b[0])}")
