import numpy as np
from scipy.optimize import minimize
def unpack(v):
 q,x,y,u=v
 r=1-2*q
 b=10/11
 z=b-y-u
 return np.array([[x,q-x,r/2],[y,u,z]])
def f(v):
 a,b=unpack(v)
 return -2*(a[0]+b[0]+2*a[2]-b[2])/3
def g(v):
 a,b=unpack(v)
 return np.r_[a,b,2*a[2]-b[2],v[0]-b[:2],np.sqrt(abs(a*b)).sum()-5/8]
r=minimize(f,[.43,.37,.41,.41],method='SLSQP',constraints=dict(type='ineq',fun=g),options={'ftol':1e-13})
print(r.x,r.fun,g(r.x),unpack(r.x),r.success)
