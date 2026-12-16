"""Run with Python 3 and SymPy. No temperature, tolerance or sampling.
Exact finite-state search over stabilizer preparations, Clifford gates,
and optional unconditional channels. Full density matrices, no postselection.
Only these finite orbits are exhaustively covered. Do not add arbitrary
continuous gates without a termination proof. A gate is one ideal operation.
"""
from sympy import ImmutableMatrix as M, I, eye, kronecker_product as K, diag, Rational
from collections import deque

def evolve(r, operators):
    return M(sum((u*r*u.H/w for u,w in operators), 0*r)).applyfunc(lambda z:z.expand())

def audit(label,start,target,gates,expected):
    for ops in gates.values():
        assert sum((u.H*u/w for u,w in ops),0*start)==eye(start.rows)
    paths={start:[()]}; queue=deque([start])
    while queue:
        r=queue.popleft()
        for name,ops in gates.items():
            s=evolve(r,ops)
            if s not in paths:
                paths[s]=[]
                queue.append(s)
            if not paths[s] or len(paths[s][0])==len(paths[r][0])+1:
                paths[s].extend(p+(name,) for p in paths[r])
    hits=paths.get(target,[])
    assert bool(hits)==expected
    print(label, 'reachable states',len(paths),'shortest exact sequences',hits)
    return paths

def main():
    # Fixed-nucleus electronic model: every allowed operation preserves Z.
    z={'Ag':47,'Au':79}
    print('Ag -> Au under fixed nuclei:',z['Ag']==z['Au'],
          'required change in proton count',z['Au']-z['Ag'])
    h=M([[1,1],[1,-1]])
    s=diag(1,I)
    x=M([[0,1],[1,0]])
    zero=M(diag(1,0)); one=M(diag(0,1)); mixed=M(eye(2)/2)
    local={'H':[(h,2)],'S':[(s,1)]}
    audit('Single spin flip',zero,one,local,True)
    audit('Purify by rotations',mixed,zero,local,False)
    # Reset represents entropy export to an external system.
    reset=[(zero,1),(zero*x,1)]
    audit('Purify with reset',mixed,zero,dict(local,reset=reset),True)
    pair={name+str(j):[(M(K(u,eye(2)) if j==0 else K(eye(2),u)),w)]
          for name,((u,w),) in local.items() for j in (0,1)}
    initial=M(K(zero,zero))
    v=M([1,0,0,1]); bell=M(v*v.H/2)
    audit('Bell by local gates',initial,bell,pair,False)
    cx=M([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
    pair['CX']=[(cx,1)]
    states=audit('Bell with coupling',initial,bell,pair,True)
    assert len(states)==60
    # Identical record populations can conceal different global states.
    dephase=[(M(K(p,eye(2))),1) for p in (zero,one)]
    records=evolve(bell,dephase)
    assert records.diagonal()==bell.diagonal() and records!=bell
    audit('Classical record mixture by gates',initial,records,pair,False)
    audit('Record mixture with dephasing',initial,records,dict(pair,dephase=dephase),True)
    undo=[(M(K(h,eye(2))*cx),2)]
    for r,p in [(bell,1),(records,Rational(1,2))]:
        assert evolve(r,undo)[0,0]==p
        print('Probability of 00 after undo',p)
if __name__=='__main__':
    main()

def sweep():
    """Enumerate subsets and simultaneous disjoint layers via exact closure.
    Each path carries a bit mask of every control used. Supersets of a
    successful mask also work because available controls may be idle.
    """
    from itertools import combinations
    a=M(diag(1,0)); b=M(diag(0,1)); h=M([[1,1],[1,-1]])
    cx=M([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]])
    controls=[]
    for j in (0,1):
        for label,ops in [('H',[(h,2)]),('S',[(diag(1,I),1)]),('D',[(a,1),(b,1)])]:
            controls.append((label+str(j),1<<j,[(M(K(u,eye(2)) if j==0 else K(eye(2),u)),w) for u,w in ops]))
    controls.append(('CX',3,[(cx,1)]))
    x=M([[0,1],[1,0]])
    y=M([[0,-I],[I,0]])
    controls.extend([
        ('XYpulse',3,[(M(eye(4)-I*K(x,y)),2)]),
        ('shared_flip',3,[(eye(4),2),(K(x,x),2)]),
        ('coin0',1,[(eye(4),2),(K(x,eye(2)),2)]),
        ('coin1',2,[(eye(4),2),(K(eye(2),x),2)])])
    for _,_,ops in controls:
        assert sum((u.H*u/w for u,w in ops),0*eye(4))==eye(4)
    layers=[(1<<i,ops) for i,(_,_,ops) in enumerate(controls)]
    for (i,(_,m,left)),(j,(_,n,right)) in combinations(enumerate(controls),2):
        if not m&n:
            layers.append(((1<<i)|(1<<j),[(M(u*v),w*z) for u,w in left for v,z in right]))
    start=M(K(a,a)); todo=deque([(start,0)]); reached={(start,0)}
    cache={}
    while todo:
        r,mask=todo.popleft()
        if r not in cache:
            cache[r]=[(evolve(r,ops),bits) for bits,ops in layers]
        for s,bits in cache[r]:
            key=(s,mask|bits)
            if key not in reached:
                todo.append(key); reached.add(key)
    print(len(layers),'layers',len(cache),'states',len(reached),'state-mask pairs')
    v=M([1,0,0,1])
    for label,t in [('Bell',M(v*v.H/2)),('records',M(diag(1,0,0,1)/2))]:
        hits={m for r,m in reached if r==t}
        good=[m for m in range(2048) if any(k&m==k for k in hits)]
        minimal=[m for m in good if not any(k!=m and k&m==k for k in good)]
        print(label,len(good),'of 2048',[[name for i,(name,_,_) in enumerate(controls) if m>>i&1] for m in minimal])
if __name__=='__main__':
    sweep()
