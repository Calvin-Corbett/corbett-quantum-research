exec(open('e7.py').read().split('for model,h in')[0].replace('print(','(lambda *a,**k:None)('))
print("Light-speed version kept a ring alive. Kick test (the one the frozen version failed):")
for h,tau in [(0.0,0.2),(0.5,0.2),(0.5,1.0),(0.5,0.7),(0.3,1.0),(0.8,1.0)]:
    out=[]
    for eps in [0.01,0.1,0.3]:
        rng=np.random.default_rng(5)
        J0={p:(1+eps*rng.normal() if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else eps*rng.uniform()) for p in allpairs(n)}
        J,it=run(J0,tau,'ising',h,iters=300)
        rv,far,L,c,deg=stat(J)
        ok=L==n and c==1 and all(x==2 for x in deg)
        out.append(f"kick {eps}: {'SURVIVES' if ok else 'breaks(links=%d,pieces=%d)'%(L,c)} far={far:.2f}")
    print(f"h={h} tau={tau}: "+" | ".join(out))
