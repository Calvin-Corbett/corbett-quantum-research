"""Python 3 standard library. Run python erasure_audit.py > erasure_results.txt
S,A,E are abstract system, apparatus, environment registers. X is the
first binary result. The reference log is used only for scoring.
Erasure discards registers and replaces them with a fixed state. The
decoder knows which were discarded. No other memory or feedback.
D is total variation for diagonal states, trace distance in general.
D=0 means no dependence, D=1 permits perfect decoding. For equal priors
best success is (1+D)/2. Also compute optimal success for P(X=0)=4/5.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from functools import lru_cache
names='SAE'
masks=(0,1,2,4,3,5,6,7)
def label(m):
    return ''.join(c for i,c in enumerate(names) if m>>i&1) or '-'
words=list(product(range(2),repeat=3))
@lru_cache(None)
def marginal(group,erase):
    return Counter(tuple(v for i,v in enumerate(w) if not erase>>i&1) for w in group)
def scores(groups,erase):
    a,b=groups
    p,q=marginal(a,erase),marginal(b,erase)
    den=len(a)*len(b)
    pairs=[(p[t]*len(b),q[t]*len(a)) for t in p.keys()|q.keys()]
    return (F(sum(abs(x-y) for x,y in pairs),2*den),
            F(sum(max(4*x,y) for x,y in pairs),5*den))
def minimum(ds):
    good=[7^e for e,d in ds.items() if d==1]
    return '/'.join(label(k) for k in masks if k in good and
                    not any(j!=k and j&k==j for j in good))
def phase(e):
    # GHZ signs encode X. Partial trace retains |u><v| only when
    # discarded indices agree. Compute twice the reduced matrices.
    rho=[]
    for sign in (1,-1):
        r=Counter()
        for u,v in product((0,7),repeat=2):
            if (u^v)&e==0:
                r[u&~e,v&~e]+=1 if u==v else sign
        rho.append(r)
    if rho[0]==rho[1]: return F(0),F(4,5)
    # Opposite signs give orthogonal states if no register was lost.
    assert e==0 and sum(v*rho[1][k] for k,v in rho[0].items())==0
    return F(1),F(1)
models={
 'S_only':(((0,0,0),),((1,0,0),)),
 'copies':(((0,0,0),),((1,1,1),)),
 'two_of_three':tuple(tuple((r,(r+x)%3,(r+2*x)%3) for r in range(3)) for x in range(2)),
 'parity':tuple(tuple(w for w in words if sum(w)%2==x) for x in range(2)),
 'GHZ_sign':None}
print('Erased',*models,'  entries are D and optimal 80/20 accuracy')
for e in masks:
    print(label(e),*[' '.join(map(str,phase(e) if g is None else scores(g,e))) for g in models.values()],sep=' | ')
# Every 3-bit word is unused, assigned to X=0, or assigned to X=1.
# Both groups nonempty. Uniform within each group. Labels distinguished.
counts=Counter()
stats={e:Counter() for e in masks}
for assignment in product(range(3),repeat=8):
    if 0 not in assignment or 1 not in assignment: continue
    g=tuple(tuple(w for w,z in zip(words,assignment) if z==x) for x in (0,1))
    ds={e:scores(g,e)[0] for e in masks}
    assert ds[0]==1 and ds[7]==0
    assert all(ds[e]>=ds[e|b] for e in masks for b in (1,2,4))
    counts[minimum(ds)]+=1
    for e,d in ds.items(): stats[e]['none' if not d else 'perfect' if d==1 else 'partial']+=1
assert sum(counts.values())==3**8-2*2**8+1
print('Ordered encodings',sum(counts.values()))
print('Erased | perfect | partial | none')
for e,s in stats.items(): print(label(e),s['perfect'],s['partial'],s['none'])
print('Minimal sufficient surviving sets, slash means OR')
for k,v in sorted(counts.items()):print(k,v)
# Fixed readout control, three copies. Read S only, replace lost S
# with a fresh independent 80/20 draw. No adaptive recovery.
print('Erased | fixed S only | any surviving copy, fresh draw if none')
for e in masks:
    match=sum(F(1,25) for i,j in product(range(5),repeat=2) if (i<4)==(j<4))
    print(label(e),match if e&1 else 1,match if e==7 else 1)
# Retained auxiliary ticket U is explicitly outside S,A,E. Compare both
# states of U for every mask. Recovery first uses a copy if available,
# otherwise thresholds U. Erased U is independently resampled.
print('Erased | U erased? | joint counts 00 01 10 11 out of 25 | match | D')
for e,reset in product(masks,(False,True)):
    counts=Counter()
    for i,j in product(range(5),repeat=2):
        x=int(i>=4)
        registers=[None if e>>k&1 else x for k in range(3)]
        u=j if reset else i
        y=next((v for v in registers if v is not None),int(u>=4))
        counts[x,y]+=1
    joint=tuple(counts[p] for p in product(range(2),repeat=2))
    assert joint==((16,4,4,1) if e==7 and reset else (20,0,0,5))
    print(label(e),reset,joint,F(joint[0]+joint[3],25),abs(F(joint[0],20)-F(joint[2],5)))
