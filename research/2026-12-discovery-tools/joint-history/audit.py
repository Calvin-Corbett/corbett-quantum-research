from pathlib import Path
from itertools import permutations
import sympy as s,json
a,b,c=s.symbols('a b c',positive=True)
terms=json.loads(Path('modular/choice0.json').read_text())
num,den=[sum(q*a**i*b**j*c**k for q,i,j,k in row) for row in terms]
cost=s.cancel(num/den)
assert s.cancel(cost-6/(6*a+6*b+5*c))==0
print('unit mismatch coefficient',cost)
I=s.eye(24)
def split(i,j):
 R=s.eye(3)
 R[i,i]=R[j,j]=s.Rational(3,5)
 R[j,i]=s.Rational(4,5);R[i,j]=-R[j,i]
 return s.kronecker_product(R,s.eye(8))
def copy(k):
 U=s.zeros(24)
 for j in range(24):
  U[j^(1<<k) if j//8==k else j,j]=1
 return U
U,V=split(0,1),split(1,2)
C=[copy(i) for i in range(3)]
edges=[(0,1,U),(1,2,V)]+[(2+m,2+m+(1<<i),C[i]) for m in range(8) for i in range(3) if not m&(1<<i)]
T=[I,U,V*U]+[None]*7
v=I[:,0]
for i,j,G in edges:
 assert G.T*G==I
 if T[j] is None:T[j]=G*T[i]
 assert T[j]==G*T[i]
for order in permutations(C):assert order[2]*order[1]*order[0]*V*U==T[9]
# Solve simultaneous affine equations exactly, without terminal conditions.
def system(fix):
 rows={}
 for k,(i,j,G) in enumerate(edges):
  for (l,m),val in G.todok().items():rows[24*k+l,24*i+m]=-val
  for l in range(24):rows[24*k+l,24*j+l]=1
 if fix:
  for l in range(24):rows[336+l,l]=1
 return s.SparseMatrix(336+24*fix,240,rows)
M=system(1)
rhs=s.zeros(360,1);rhs[336]=1
R,piv=M.row_join(rhs).rref()
assert piv==tuple(range(240))
sol=R[:240,240]
assert M*sol==rhs
print('unknowns',M.cols,'equations',M.rows,'rank',len(piv),'unfixed nullity',240-system(0).rank())
end=sol[216:,0]
assert end==T[9]*v
print('final nonzero (position, memory mask, amplitude)',[(i//8,i%8,t) for i,t in enumerate(end) if t])
for k in range(3):
 P=s.diag(*[int(j%8==1<<k) for j in range(24)])
 p=end.dot(P*end)
 # Minimize total squared equation residual on edges only, input fixed.
 delta=T[9].T*(P*end-end)
 # harmonic potential across the two edges then cube layers
 h=[0,6,12,14,14,15,14,15,15,17]
 approx=[T[i]*(v+s.Rational(h[i],17)*delta) for i in range(10)]
 assert approx[0]==v and approx[9]==P*end
 res=system(0)*s.Matrix.vstack(*approx)
 assert (system(0).T*res)[24:216,:]==s.zeros(192,1)
 assert res.dot(res)==cost.subs({a:1,b:1,c:1})*(1-p)>0
 print('record',k,'weight',p,'forced residual',res.dot(res))
assert (split(0,1)*I[:,0]).dot(split(0,1)*I[:,0])==1
print('deterministic control: bypass both splitters')
assert C[2]*C[1]*C[0]*v==I[:,1]
