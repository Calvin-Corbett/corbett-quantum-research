exec(open('e7.py').read().split('for model,h in')[0].replace('print(','(lambda *a,**k:None)('))
print("IDEA I: light-speed burst (keeps it local) + NO dividing-by-max (no rich-get-richer): J = k*I")
def statA(J):
    rv=[J[tuple(sorted((i,(i+1)%n)))] for i in range(n)]
    far=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=2])
    return np.mean(rv),np.min(rv),np.max(rv),far
for h in [0.0,0.5]:
  for tau in [0.5,1.0]:
    for k in [1,2,4,8]:
        out=[]
        for eps in [0.0,0.1,0.3]:
            rng=np.random.default_rng(5)
            J0={p:(1+eps*rng.normal() if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else eps*rng.uniform()) for p in allpairs(n)}
            J,it=run(J0,tau,'ising',h,iters=300,norm=False,k=k)
            m,lo,hi,far=statA(J)
            tag='VACUUM' if m<1e-3 else ('RING ALIVE' if lo>0.5*hi and far<0.1*m else 'messy')
            out.append(f"kick{eps}: ring J={m:.3f} [{lo:.2f}-{hi:.2f}] off-ring={far:.4f} {tag}")
        print(f"h={h} tau={tau} k={k}: "+" | ".join(out))
