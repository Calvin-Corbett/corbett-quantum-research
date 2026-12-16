"""Python 3, standard library. Exact three-bit quantum histories.
Start in 000. One Hadamard creates two equal positive amplitudes.
CNOT and X permute them. Matrix entries below are doubled integers.
A and B are observed, E is an environment qubit. No collapse assumed.
"""
from itertools import permutations,product,combinations
bits='ABE'
mask=dict(zip(bits,(4,2,1)))
gates=list(permutations(bits,2))
def gate(state,g):
    c,t=g
    return tuple(sorted(x^mask[t] if c is None or x&mask[c] else x for x in state))
def matrix(state,keep=7,coherent=True):
    return tuple(sorted((x&keep,y&keep) for x in state for y in state
                 if (x^y)&(7^keep)==0 and (coherent or x==y)))
def run(h,probe=None):
    root,g1,g2=h
    s=(0,mask[root])
    trace=[s]
    for step,g in enumerate((g1,g2)):
        if probe and probe[0]==step:
            s=gate(s,(None,probe[1]))
        s=gate(s,g)
        trace.append(s)
    return trace
def read(h,p=None):
    return matrix(run(h,p)[-1],7 if p and full else 6)
full=False
hist=list(product(bits,gates,gates))
target=((0,0),(6,6))
hits=[h for h in hist if read(h)==target]
assert all(run(h)[-1]==(0,7) for h in hits)
probes=list(product(range(2),bits))
def classes(ps):
    return len({tuple(read(h,p) for p in ps) for h in hits})
print(len(hist),len(hits),classes(probes))
for h in hits:
    print(h,run(h),['same' if read(h,p)==target else 'opposite' for p in probes])
for n in range(7):
    best=[ps for ps in combinations(probes,n) if classes(ps)==len(hits)]
    if best:
        print('minimum',best);break
# Same AB for coherent and incoherent preparation. XXX swaps 000 and 111.
for coherent in (True,False):
    assert matrix((0,7),6,coherent)==target
    rho=matrix((0,7),7,coherent)
    print('coherent',coherent,'XXX expectation',sum(x^y==7 for x,y in rho)//2)
full=True
print('including E', classes(probes))
for n in range(7):
    best=[ps for ps in combinations(probes,n) if classes(ps)==len(hits)]
    if best:
        print('minimum',best);break
