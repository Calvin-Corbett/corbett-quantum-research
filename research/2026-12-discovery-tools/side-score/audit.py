import sympy as s
from pathlib import Path
import json
x,t=s.symbols('x t')
D=s.diag(-1,0,1)
P=s.ones(3)/3
poly=(D-t*P).charpoly(x).as_expr()
print('characteristic polynomial',poly)
terms=json.loads(Path('modular/choice0.json').read_text())
u,v=[sum(q*x**i*s.Rational(1,3)**l for q,i,k,l in row) for row in terms]
T=s.cancel(u/v)
assert s.cancel(poly.subs(t,T))==0
e=s.factor(-1/T.diff(x))
b=s.factor((1+x+T*e)/2)
print('multiplier',T,'leakage',e,'score',b)
w=s.Matrix([1/(x+1),1/x,1/(x-1)])
assert all(s.cancel(k)==0 for k in (D-T*P-x*s.eye(3))*w)
assert s.cancel(w.dot(P*w)/w.dot(w)-e)==0
assert s.cancel((1+w.dot(D*w)/w.dot(w))/2-b)==0
print('exact endpoint',s.simplify(b.subs(x,s.sqrt(3)/3)))
for fun,target in [(e,s.Rational(1,100)),(b,s.Rational(10,11))]:
 lo,hi=s.Rational(578,1000),s.Rational(999,1000)
 assert fun.subs(x,lo)<target<fun.subs(x,hi)
 for _ in range(60):
  mid=(lo+hi)/2
  if fun.subs(x,mid)<target:lo=mid
  else:hi=mid
 for a in (lo,hi):
  print('x, t, leakage, score',a,*[float(z.subs(x,a)) for z in (T,e,b)])
 if fun==e:assert (1+hi+T.subs(x,hi)*target)/2<s.Rational(845,1000)
 else:assert (2*target-1-lo)/T.subs(x,lo)>s.Rational(525,10000)
# Two-sided design with separate one-sided error guarantees.
import math
gap=float(s.Rational(10,11)-s.Rational(845,1000))-0.02
print('minimum iid trials for this Hoeffding design',math.ceil(2*math.log(100)/gap**2))
