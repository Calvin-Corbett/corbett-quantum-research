"""Writes the three datasets fed to the frozen fit tool (research/2026-12-discovery-tools/fit.py).
A: Born probability of outcome 1. B: which outcome happened in each run (Born-random).
C: hidden-value flip point between outcomes 2 and 3 in a deterministic hidden-value world."""
from fractions import Fraction as F
import random,sys
out=sys.argv[1] if len(sys.argv)>1 else '.'
random.seed(7); rows=[tuple(F(random.randint(1,40),10) for _ in range(3)) for _ in range(22)]
open(f'{out}/A.csv','w').write('\n'.join(f'{x},{y},{z},{x/(x+y+z)}' for x,y,z in rows))
open(f'{out}/B.csv','w').write('\n'.join(f'{x},{y},{z},{1 if random.random()<float(x/(x+y+z)) else 0}' for x,y,z in rows))
random.seed(3); rows=[]
def world(x,y,z,lam):
    c=lam*(x+y+z); return 1 if c<x else (2 if c<x+y else 3)
for _ in range(22):
    x,y,z=[F(random.randint(1,40),10) for _ in range(3)]; lo,hi=F(0),F(1)
    for _ in range(60):
        m=(lo+hi)/2
        if world(x,y,z,m)<3: lo=m
        else: hi=m
    rows.append(f'{x},{y},{z},{hi.limit_denominator(10**6)}')
open(f'{out}/C.csv','w').write('\n'.join(rows))
