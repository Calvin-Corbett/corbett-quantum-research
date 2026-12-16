import numpy as np
rng=np.random.default_rng(1)
N=64  # hidden-value cells
A=np.array([0,np.pi/2]); B=np.array([np.pi/4,-np.pi/4])
Eq=lambda a,b:-np.cos(a-b)
target=np.array([[Eq(a,b) for b in B] for a in A])  # quantum singlet correlations
def score(E): # CHSH and distance to quantum
    S=abs(E[0,0]+E[0,1]+E[1,0]-E[1,1]); return S, np.abs(E-target).max()
def climb(kind,iters=20000):
    best=None
    for start in range(40):
        if kind=='local': R=rng.choice([-1,1],size=(2,2,N))      # A[a,cell], B[b,cell]
        else:             R=rng.choice([-1,1],size=(2,2,2,N))    # outcomes may see both settings
        def E(R):
            if kind=='local': return np.array([[np.mean(R[0,a]*R[1,b]) for b in range(2)] for a in range(2)])
            return np.array([[np.mean(R[0,a,b]*R[1,a,b]) for b in range(2)] for a in range(2)])
        def sig(R):  # does Alice's average depend on Bob's setting (or vice versa)?
            if kind=='local': return 0.0
            return max(abs(R[0,a,0].mean()-R[0,a,1].mean()) for a in range(2))+max(abs(R[1,0,b].mean()-R[1,1,b].mean()) for b in range(2))
        cost=lambda R: score(E(R))[1]+sig(R)
        c=cost(R)
        for _ in range(iters//40):
            Rn=R.copy(); idx=tuple(rng.integers(0,s) for s in R.shape); Rn[idx]*=-1
            cn=cost(Rn)
            if cn<=c: R,c=Rn,cn
        S,d=score(E(R))
        if best is None or c<best[0]: best=(c,S,d,sig(R))
    return best
for k in ['local','sees-other-setting']:
    c,S,d,s=climb(k,400000)
    print(f'{k:20s} CHSH={S:.3f} (quantum 2.828, local limit 2)  max error vs quantum={d:.3f}  signalling={s:.3f}')
# max CHSH any local rule can reach, by brute climbing on S itself
best=0
for t in range(200):
    R=rng.choice([-1,1],size=(2,2,N))
    for _ in range(3000):
        E=np.array([[np.mean(R[0,a]*R[1,b]) for b in range(2)] for a in range(2)]); S=abs(E[0,0]+E[0,1]+E[1,0]-E[1,1])
        Rn=R.copy(); Rn[tuple(rng.integers(0,s) for s in R.shape)]*=-1
        En=np.array([[np.mean(Rn[0,a]*Rn[1,b]) for b in range(2)] for a in range(2)])
        if abs(En[0,0]+En[0,1]+En[1,0]-En[1,1])>=S: R=Rn
    best=max(best,S)
print('highest CHSH found by any of 200 random local rules after climbing:',round(best,3))
