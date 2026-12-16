"""Benchmarks. The solver process reads observations only."""
import numpy as np,json,random
from sympy.polys.rings import ring
from sympy import ZZ
R,x,y,z=ring('x,y,z',ZZ)
def oper(op,u,a):
 v=a[op%3]
 k=op//3
 return [lambda:u+v,lambda:u-v,lambda:u*v,lambda:u/v,lambda:v-u,lambda:v/u,lambda:1/u,lambda:-u][k]()
def symbolic(p):
 a=[x,y,z,R.one]
 u,v=a[p[0]],R.one
 for op in p[1:]:
  t=a[op%3]
  k=op//3
  if k==0:u=u+t*v
  if k==1:u=u-t*v
  if k==2:u=u*t
  if k==3:v=v*t
  if k==4:u=t*v-u
  if k==5:u,v=t*v,u
  if k==6:u,v=v,u
  if k==7:u=-u
  if not v:raise ValueError('undefined')
 return u,v
def value(a,p):
 v=a[p[0]] if p[0]<3 else np.ones(a.shape[1])
 for j in p[1:]:v=oper(j,v,a)
 return v
def build():
 r=random.Random(43250710);rng=np.random.default_rng(1548931)
 used=set();tasks=[]
 test=rng.uniform(.38,1.86,(3,40))
 with open('observations.dat','w') as f:
  for group,depth in [('five',5),('eight',8),('long',14),('fractions',8),('mixed',9)]:
   for _ in range(180):
    for attempt in range(10000):
     p=[r.randrange(3)]
     for t in range(depth):
      if group=='fractions':k=(5 if t%2==0 else 0)
      elif group=='mixed':k=r.choice([0,1,4] if t%2==0 else [2,3,5])
      else:k=r.randrange(6)
      j=r.randrange(3)
      if not t and j==p[0]:j=(j+1)%3
      op=k*3+j
      if t and op==[3,0,9,6,12,15][p[-1]//3]+p[-1]%3:op=3*k+(j+1)%3
      p.append(op)
     try:
      with np.errstate(all='raise'):
       target=value(test,p)
       key=tuple(target.round(6))
       if key in used or np.std(target)<.02 or np.max(abs(target))>500:continue
       if min(np.std(target-value(np.array([a if i!=j else a[::-1] for i,a in enumerate(test)]),p)) for j in range(3)) <.001:continue
       a=rng.uniform(.38,1.86,(3,12));u=value(a,p)
       if max(abs(u))>500:continue
       symbolic(p)
     except (FloatingPointError,ValueError):continue
     used.add(key);tasks.append([group,p])
     print(*a.flatten(),*u,file=f)
     break
    else:raise RuntimeError(group)
 json.dump(tasks,open('answers.json','w'))
if __name__=='__main__':build()
