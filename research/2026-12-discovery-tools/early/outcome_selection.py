"""Python 3. Exact finite outcome selection audit. Run without -O.
Inputs are ideal model probabilities, no experimental data.
Uniform tickets are invented auxiliary variables, not observed objects.
"""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import factorial,prod

def audit(name,w):
    # One label per complete measurement outcome. For the earlier circuits
    # j denotes the entire string j...j. Every successful circuit with a
    # given d has this same law, so evaluate once per d.
    a=tuple(i for i,c in enumerate(w) for _ in range(c))
    n=len(a)
    # Rotate by the largest block. This minimizes overlap on a circle.
    k=max(w)
    b=a[k:]+a[:k]
    assert Counter(a)==Counter(b)
    mismatch=F(sum(x!=y for x,y in zip(a,b)),n)
    # Largest block must overlap by at least max(0,2k-n) tickets.
    assert mismatch==min(F(1),F(2*(n-k),n))
    rules=factorial(n)//prod(factorial(c) for c in w)
    if len(w)**n<=1000000:
        valid=[r for r in product(range(len(w)),repeat=n) if Counter(r)==Counter(a)]
        assert len(valid)==rules
        assert max(sum(x!=y for x,y in zip(a,r)) for r in valid)==mismatch*n
    print(name,'weights',w,'ticket maps',rules,'max disagreement',mismatch)
    # Two separately prepared trials. Fresh independent tickets vs reuse.
    def pairs(rule,reuse):
        return Counter((rule[i],rule[i if reuse else j])
                       for i,j in product(range(n),repeat=2))
    fresh=pairs(a,False)
    sticky=pairs(a,True)
    assert fresh==pairs(b,False) and sticky==pairs(b,True)
    assert all(fresh[i,j]==x*y for i,x in enumerate(w) for j,y in enumerate(w))
    assert sum(sticky[i,i] for i in range(len(w)))==n*n
    print('  P(same after reset) fresh',F(sum(x*x for x in w),n*n),'reused 1')

for d in (2,3,4):
    audit('equal branches d='+str(d),[1]*d)
# Squared amplitudes of normalized vectors.
audit('spin (2,1)/sqrt(5)',[4,1])
audit('three paths (1,1,2)/sqrt(6)',[1,1,4])
audit('definite state',[1,0])
# Same initial spin |0>, two ideal projective measurements. First basis
# (2,1),(-1,2) normalized by sqrt(5). Second basis depends on protocol.
# Each protocol is held fixed across selectors. Independent fresh tickets
# conditional on the first result vs reusing its ticket.
for protocol,thresholds in [('repeat',(5,0)),('reset',(4,4)),('return to Z',(4,1))]:
    def law(reuse,reverse):
        counts=Counter()
        for i,j in product(range(5),repeat=2):
            if reverse:
                i,j=4-i,4-j
            x=int(i>=4)
            y=int((i if reuse else j)>=thresholds[x])
            counts[x,y]+=1
        return tuple(counts[p] for p in product(range(2),repeat=2))
    a=law(False,False)
    assert a==law(False,True)
    assert a=={'repeat':(20,0,0,5),'reset':(16,4,4,1),'return to Z':(16,4,1,4)}[protocol]
    print(protocol,'joint 00 01 10 11 out of 25, fresh',a,'reused',law(True,False))
# Exhaust all binary joint laws on a 25-ticket grid with both marginals
# (20,5)/25. The same bounds follow continuously from nonnegativity.
laws=[]
for aa,ab,ba in product(range(26),repeat=3):
    bb=25-aa-ab-ba
    if bb>=0 and aa+ab==aa+ba==20:
        laws.append((aa,ab,ba,bb))
        print('reset compatible joint counts',(aa,ab,ba,bb),'P(match)',F(aa+bb,25))
assert len(laws)==6
# Distinct deterministic paired-output assignments with independent law
print('maps with independent pair counts',factorial(25)//(factorial(16)*factorial(4)**2))
