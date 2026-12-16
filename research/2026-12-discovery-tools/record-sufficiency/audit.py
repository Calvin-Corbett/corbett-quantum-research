from pathlib import Path
import json
import sympy as s
a,b,c=s.symbols('a b c', real=True)
terms=json.loads(Path('modular/choice0.json').read_text())
num,den=[sum(q*a**i*b**j*c**k for q,i,j,k in row) for row in terms]
gap=s.cancel(num/den)
assert s.expand(gap-c*(1-a*a-b*b-(1-a-b)**2))==0
p=[s.Rational(n,66) for n in (31,4,31)]
v=s.Matrix([s.sqrt(i) for i in p])
pure=v*v.T
mix=s.diag(*p)
print('gap',gap,'archive purity',s.trace(mix**2))
for n in range(1,7):
 # Logical isometry into n qutrits, encoded with base-3 strings.
 K=s.MutableSparseMatrix(3**n,3,{(i*((3**n-1)//2),i):1 for i in range(3)})
 assert K.T*K==s.eye(3)
 for i in range(3):
  assert all(((i*((3**n-1)//2))//(3**j))%3==i for j in range(n))
 # Independent check using inner products of traced-out label strings.
 for m in range(n+1):
  G=s.Matrix(3,3,lambda i,j:int([i]*m==[j]*m))
  rho=pure.multiply_elementwise(G)
  assert rho==(mix if m else pure)
  assert s.trace(pure*(rho-mix))==gap.subs({a:p[0],b:p[1],c:int(m==0)})
 print('copies',n,'perfect-copy access cases',n+1,'passed')
# All independent sign choices preserve weights, average to full dephasing.
from itertools import product
avg=s.zeros(3)
for signs in product([-1,1], repeat=3):
 D=s.diag(*signs)
 avg+=D*pure*D/8
assert avg==mix
for overlap in (0,s.Rational(1,2),1):
 rho=overlap*pure+(1-overlap)*mix
 print('overlap',overlap,'coherent return',s.trace(pure*rho),'dephased return',s.trace(pure*mix),'gap',s.trace(pure*(rho-mix)))
