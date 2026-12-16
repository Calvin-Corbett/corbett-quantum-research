import numpy as np, sympy as s,json
from pathlib import Path
from e24 import Links
a,b,c=s.symbols('a b c')
terms=json.loads(Path('modular/choice0.json').read_text())
num,den=[sum(q*a**i*b**j*c**k for q,i,j,k in row) for row in terms]
disc=s.cancel(num/den)
assert s.expand(disc-(a+b)**2+4*c**2)==0
D=s.lambdify((a,b,c),disc,'numpy')
link=Links(4,1)
_,psi=link.ground(1,.5,.3,[[-2,0,0,0]])
occ=link.occupancy(psi)[1]
print('e24 gate',np.round(occ,4))
assert np.allclose(occ,[.414]*3+[.215]*3,atol=.001)
def solve(g=.3,hop=1,V=(0,0,0,0)):
 op=link.operator(hop,.5,g,[V])
 H=np.column_stack([op.matvec(col) for col in np.eye(256)])
 assert np.allclose(H,H.T)
 w,Q=np.linalg.eigh(H)
 def evolve(t):return (Q*np.exp(-1j*t*w))@Q.T
 return evolve
def run(name,evolve,mask=0):
 U=evolve(2)
 assert np.max(abs(U.conj().T@U-np.eye(256)))<1e-10
 # Prepare matter on 0 or 1. Discard matter after stage one.
 # Prepare identical probe on 0. Sum over the discarded index, no sampling.
 weights=[]
 for start in [0,1]:
  X=U[:,64*start+mask].reshape(4,64)
  Y=(U[:,:64]@X.T).reshape(4,64,4)
  weights.append((abs(Y)**2).sum(axis=(1,2)))
  assert abs(weights[-1].sum()-1)<1e-10
  if start:continue
  p=(abs(X)**2).sum(axis=1)
  u,v=X[1],X[2]
  est=np.sqrt(max(0,D(p[1],p[2],abs(np.vdot(u,v)))))
  direct=sum(abs(np.linalg.eigvalsh(np.outer(u,u.conj())-np.outer(v,v.conj()))))
  assert abs(est-direct)<1e-7
  if name=='live':
   print('link trace distance conditional on destination 1 vs 2',round(est/(p[1]+p[2]),8))
   print('matter purity',round(np.trace((X@X.conj().T)@ (X@X.conj().T)).real,8))
   assert np.all(p>1e-5)
  if name=='live':assert np.ptp(p[1:])<1e-10
 tv=sum(abs(weights[0]-weights[1]))/2
 print(name,'stage one',np.round(p,7),'probe TV',round(tv,9))
 if name in ['live','broken symmetry']:assert tv>1e-6
 else:assert tv<1e-10
run('live',solve())
run('broken symmetry',solve(V=(0,.17,-.23,.41)))
run('no hopping',solve(hop=0))
run('pinned open',solve(g=0),63)
run('pinned shut',solve(g=0))
U=solve()(2)
out={}
for mode in ['full','dephased','reset']:
 P=[]
 for start in [0,1]:
  x=U[:,64*start].reshape(4,64)
  rho=x.T@x.conj()
  if mode=='dephased':rho=np.diag(np.diag(rho))
  if mode=='reset':rho=np.diag([1]+[0]*63)
  y=U[:,:64]@rho@U[:,:64].conj().T
  P.append(y.diagonal().real.reshape(4,64).sum(axis=1))
  assert abs(P[-1].sum()-1)<1e-10
 out[mode]=np.array(P)
 tv=abs(P[0]-P[1]).sum()/2
 print(mode,'probe distributions',np.round(P,8),'TV',round(tv,9))
 if mode=='reset':assert tv<1e-10
 else:assert tv>1e-6
print('TV full vs dephased by input',np.round(abs(out['full']-out['dephased']).sum(axis=1)/2,9))
