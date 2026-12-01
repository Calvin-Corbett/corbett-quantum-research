from lib import *
n=10
print("Three dead ends: SHATTER (pairs), BLOB (all-to-all), VACUUM (J->0). Scan k between vacuum and blob for a middle phase.")
def stat(J):
    rv=np.mean([J[tuple(sorted((i,(i+1)%n)))] for i in range(n)])
    nn=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==2])
    far=np.mean([J[p] for p in J if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))>=3])
    return rv,nn,far
for k in np.round(np.arange(0.55,1.01,0.05),2):
    f=lambda I,k=k:{p:k*I[p] for p in I}
    J0={p:(1.0 if min(abs(p[0]-p[1]),n-abs(p[0]-p[1]))==1 else 0.0) for p in allpairs(n)}
    J,it,d=loop(n,J0,'ising',1.0,f,mix=0.3,iters=400)
    rv,nn,far=stat(J)
    phase='VACUUM' if rv<1e-3 else ('BLOB' if far>0.5*rv else 'LOCAL SPACE?')
    print(f"k={k}: it={it:3d} neighbor J={rv:.4f}  2-away J={nn:.5f}  far J={far:.6f}  -> {phase}")
