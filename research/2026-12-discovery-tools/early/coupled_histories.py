"""Run with Python 3. Exact modular circuit search, no sampling.
Root starts in uniform superposition, all others zero. Gates are SUM
(target += control mod d) or SWAP. Goal is equal positive amplitudes
on (j,...,j) for all j. Each probe is applied on a separate copy.
"""
from itertools import permutations, combinations
from math import factorial

def apply(v,g,d):
    op,a,b=g
    w=list(v)
    if op=='S':
        w[a],w[b]=w[b],w[a]
    else:
        w[b]=(w[b]+w[a])%d
    return tuple(w)

def search(n,d,extra=0,swap=False):
    sites=range(n)
    gates=[('+',a,b) for a,b in permutations(sites,2)]
    if swap:
        gates += [('S',a,b) for a,b in combinations(sites,2)]
    units=[tuple(int(i==j) for i in sites) for j in sites]
    L=n-1+extra
    calibrated=set()
    pair,full,phase,both=set(),set(),set(),set()
    examples={}
    hits=0
    def visit(v,path,trace):
        nonlocal hits
        # Branch j has labels j*v mod d by linearity. Each gate can
        # fix at most one wrong entry (SWAP preserves their count).
        if n-v.count(1)>L-len(path):
            return
        if len(path)<L:
            for g in gates:
                visit(apply(v,g,d),path+(g,),trace+(v,))
            return
        hits+=1
        # A local +1 shift propagates as a column of the suffix map.
        # Uniform shifts merely relabel j. Subtract site 0 to get a
        # unique representative of the final shifted superposition.
        cols=units.copy()
        sig=[]
        absolute=[]
        for g in reversed(path):
            op,a,b=g
            if op=="S":
                cols[a],cols[b]=cols[b],cols[a]
            else:
                cols[a]=tuple((x+y)%d for x,y in zip(cols[a],cols[b]))
            if extra:
                # Separate runs with root preparation disabled. A unit
                # shift now gives an absolute output, no relabeling.
                absolute.extend(cols)
                for u,col in zip(units,cols):
                    direct=u
                    for step in path[L-len(absolute)//n:]:
                        direct=apply(direct,step,d)
                    assert direct==col
            sig.extend(tuple((x-c[0])%d for x in c[1:]) for c in cols)
        if extra:
            calibrated.add((tuple(absolute),trace[0]))
        key=tuple(sig)
        pair.add(tuple(c[0] for c in key))
        full.add(key)
        # Local clock Z contributes exp(2 pi i j*v_i/d), measurable
        # via the final collective shift eigenvalue (negative exponent).
        phase.add(trace)
        combined=(key,trace)
        if combined in both and 'collision' not in examples:
            examples['collision']=(examples[combined],(trace[0],path))
        if extra:
            examples[combined]=(trace[0],path)
        both.add(combined)
    for u in units:
        visit(u,(),())
    if extra==0:
        assert hits==factorial(n)*factorial(n-1)
    if extra:
        assert len(calibrated)==hits
    print(n,d,L,swap,n*len(gates)**L,hits,len(pair),len(full),len(phase),len(both),len(calibrated) if extra else "-")
    if 'collision' in examples:
        print('Indistinguishable under separate shift and clock tests', examples['collision'])
    return hits,len(pair),len(full),len(both)

if __name__=='__main__':
    print('sites levels gates swaps candidates hits pair_shift full_shift clock joint_classes calibrated_with_root')
    assert search(3,2)==(12,7,12,12)
    for n in (4,5,6):
        search(n,2)
    for d in (3,4):
        for n in (3,4,5):
            search(n,d)
    for d in (2,3,4):
        for swaps in (False,True):
            search(3,d,2,swaps)
            search(4,d,1,swaps)
