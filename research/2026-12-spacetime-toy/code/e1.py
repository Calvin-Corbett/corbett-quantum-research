from lib import *
print("IDEA A: different force laws (maybe Heisenberg's pairing is the problem). random start, J<-I/Imax, n=10")
n=10
fmax=lambda I:{p:I[p]/max(I.values()) for p in I}
for model,h in [('heis',0),('xy',0),('ising',1.0),('ising',0.5),('ising',2.0)]:
    out=[]
    for seed in range(3):
        rng=np.random.default_rng(seed); J0={p:rng.uniform(.1,1) for p in allpairs(n)}
        J,it,d=loop(n,J0,model,h,fmax)
        E,deg,c=summarize(J,n); out.append(f"it={it} links={len(E)} pieces={c} deg={deg.tolist()}")
    print(f"{model:5s} h={h}: "+" | ".join(out))
print()
print("IDEA B: start FROM space (a ring) - does space keep itself alive?")
for model,h in [('heis',0),('xy',0),('ising',1.0),('ising',0.5),('ising',2.0)]:
    J,it,d=loop(n,dict(ring(n)),model,h,fmax)
    E,deg,c=summarize(J,n); print(f"{model:5s} h={h}: it={it} links={len(E)} pieces={c} deg={deg.tolist()} ring-links strength={[round(J[tuple(sorted((i,(i+1)%n)))]/max(J.values()),2) for i in range(n)]}")
