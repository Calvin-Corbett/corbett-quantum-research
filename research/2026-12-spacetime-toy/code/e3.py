from lib import *
n=10
print("Diagnosis: global-max normalization = positive feedback => winner-take-all (shatter) or cat state (blob).")
print("IDEA D: fixed 'connection budget' per particle: J_ij = I_ij/sqrt(S_i S_j), S_i = sum_k I_ik")
print("IDEA E: softmax spread: J_ij = exp(beta*I_ij/Imax)/max")
def fD(I):
    S=np.zeros(n)
    for (i,j),v in I.items(): S[i]+=v;S[j]+=v
    J={p:I[p]/np.sqrt(S[p[0]]*S[p[1]]) for p in I}; m=max(J.values()); return {p:J[p]/m for p in J}
def fE(b):
    def f(I):
        m=max(I.values()); J={p:np.exp(b*(I[p]/m-1)) for p in I}; return J
    return f
def stat(J):
    m=max(J.values()); ringshare=np.mean([J[tuple(sorted((i,(i+1)%n)))]/m for i in range(n)])
    far=np.mean([J[p]/m for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=3])
    E,deg,c=summarize(J,n,0.3); return f"links={len(E):2d} pieces={c} deg={deg.tolist()} near/far={ringshare:.2f}/{far:.2f}"
for model,h in [('heis',0),('ising',2.0),('ising',1.0)]:
    print(f"-- {model} h={h}")
    for name,f in [('D budget',fD)]+[(f'E beta={b}',fE(b)) for b in [2,5,10,20]]:
        a=loop(n,dict(ring(n)),model,h,f,mix=0.3,iters=200)
        rng=np.random.default_rng(0); b_=loop(n,{p:rng.uniform(.1,1) for p in allpairs(n)},model,h,f,mix=0.3,iters=200)
        print(f"  {name:10s} ring-start: it={a[1]:3d} {stat(a[0])}\n  {'':10s} rand-start: it={b_[1]:3d} {stat(b_[0])}")
