from lib import *
n=10
print("Two failure modes so far: SHATTER (pairs, Heisenberg/XY) or BLOB (all-to-all, Ising).")
print("IDEA C: sharpen the map J=(I/Imax)^alpha so weak links die (alpha>1). Ising.")
def dimstats(J):
    E,deg,c=summarize(J,n,th=0.3); return len(E),c,deg.tolist()
for h in [0.5,1.0,2.0]:
  for a in [1.5,2,3,4,6]:
    f=lambda I,a=a:{p:(I[p]/max(I.values()))**a for p in I}
    r1=loop(n,dict(ring(n)),'ising',h,f)[0]
    rng=np.random.default_rng(0); r2=loop(n,{p:rng.uniform(.1,1) for p in allpairs(n)},'ising',h,f)[0]
    rng=np.random.default_rng(1); r3=loop(n,{p:rng.uniform(.1,1) for p in allpairs(n)},'ising',h,f)[0]
    print(f"h={h} a={a}: fromRing links,pieces,deg={dimstats(r1)} | rand0={dimstats(r2)[:2]} deg={dimstats(r2)[2]} | rand1={dimstats(r3)[:2]}")
