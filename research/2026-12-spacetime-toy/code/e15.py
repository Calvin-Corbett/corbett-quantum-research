from lib import *
import scipy.sparse.linalg as sla
# Dilution check (replaces an over-reaching appeal to the CKW monogamy theorem, which bounds
# concurrence, not mutual information): with the SAME per-link coupling, does neighbor mutual
# information after the time burst drop as the number of neighbors per particle grows?
n=12; B=bits(n); psi0=np.ones(2**n,complex)/np.sqrt(2**n)
def graph(kind):
    E=set()
    for i in range(n):
        if kind in('ring','ring+2','ring+3'): E.add(tuple(sorted((i,(i+1)%n))))
        if kind in('ring+2','ring+3'): E.add(tuple(sorted((i,(i+2)%n))))
        if kind=='ring+3': E.add(tuple(sorted((i,(i+6)%n))))
    if kind=='grid':
        for i in range(n):
            r,c=divmod(i,4); E.add(tuple(sorted((i,((r+1)%3)*4+c)))); E.add(tuple(sorted((i,r*4+(c+1)%4))))
    return E
print("neighbor mutual information after one burst, same coupling J on every link (h=0.5, tau=1)")
for J in [0.7,1.16,2.0]:
    row=[]
    for kind in ['ring','ring+3','grid','ring+2']:
        E=graph(kind); deg=2*len(E)/n
        Jd={p:(J if p in E else 0.0) for p in allpairs(n)}
        I=MI(sla.expm_multiply(-1j*1.0*build(n,Jd,'ising',0.5,B),psi0),n)
        row.append(f"{kind}(deg {deg:.0f}): {np.mean([I[p] for p in E]):.3f}")
    print(f"J={J}: "+" | ".join(row))
