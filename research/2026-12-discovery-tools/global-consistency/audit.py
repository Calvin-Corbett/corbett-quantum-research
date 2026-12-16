import sympy as s
import json
from pathlib import Path
from itertools import product
a,b,c=s.symbols('a b c',real=True)
terms=json.loads(Path('modular/choice0.json').read_text())
num,den=[sum(q*a**i*b**j*c**k for q,i,j,k in row) for row in terms]
G=s.cancel(num/den)
f=s.Matrix([a,b,c])
assert s.cancel(G-(3*f.dot(f)/sum(f)**2-1)/2)==0
w=(-1+s.sqrt(3)*s.I)/2
U=s.Matrix(3,3,lambda i,j:w**((i*j)%3))/s.sqrt(3)
assert s.simplify(U.H*U)==s.eye(3)
F=U.H*s.diag(a,b,c)*U
assert s.cancel(s.expand(F[0,1]*F[1,0])/F[0,0]**2-G)==0
p=s.Matrix([31,4,31])/66
assert all(s.simplify(t*s.conjugate(t))!=0 for t in U.H*p.applyfunc(s.sqrt))
print('normalized squared interference',G)
for bits in product([0,1],repeat=3):
 if not any(bits):continue
 q=s.diag(*bits)*p
 print('allowed',bits,'port weights',list(q/sum(q)),'interference squared',G.subs(dict(zip(f,bits))))
for i,r in [(0,s.Matrix([396,31,0])/427),(1,s.Matrix([2,3069,2])/3073)]:
 assert r[i]*p[i]/r.dot(p)==s.Rational(99,100)
 g=G.subs(dict(zip(f,r)))
 print('99 percent target',i,'min squared',g,'min',float(s.sqrt(g)))
# The unconditional port weights reappear when future evidence is ignored.
for h in [s.eye(3),s.diag(1,0,0),s.diag(s.Rational(1,2),s.Rational(1,3),0)]:
 assert h*p+(s.eye(3)-h)*p==p
