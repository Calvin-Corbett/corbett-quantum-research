"""Search worker. Reads only queries and responses, never a target expression."""
import ctypes,itertools,math,sys,json
import numpy as np
P=1000003
if __name__=="__main__":
 kernel=ctypes.CDLL('./reduce.so').kernel
 kernel.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.c_int,ctypes.c_void_p]
def null(a):
 a=np.array(a%P,dtype='int64',order='C');m,n=a.shape
 b=np.zeros((4,n),dtype='int64')
 return b[:kernel(a.ctypes.data,m,n,b.ctypes.data)]
def powers(x,d):
 t=[np.ones_like(x)]
 for i in range(d):t.append(t[-1]*x%P)
 return np.array(t)
def encode(coef,basis,den):
 # Try integer lifts of the modular coefficient ratios.
 best=None
 for k in range(1,65):
  c=(coef*k+P//2)%P-P//2
  score=np.max(abs(c))
  if best is None or score<best[0]:best=(score,c)
 c=best[1];i=len(basis)
 return [[[int(q),*e] for q,e in zip(v,B) if q] for v,B in [(c[:i],basis),(c[i:],den)]]
def bounds(ask,rng,d,log):
 t=np.arange(2*d+6,dtype='int64')+1
 a=powers(t,d).T
 pts=[]
 for i in range(4):
  v=rng.integers(1,P,size=3)
  if i<3:v[np.arange(3)!=i]=0
  pts.append((rng.integers(1,P,size=3)+t[:,None]*v)%P)
 ys=ask(np.vstack(pts)).reshape(4,-1);result=[]
 for y in ys:
  M=np.stack([a,-a*y[:,None]],axis=2).reshape(len(t),-1)
  V=null(M)
  if not len(V):log.append(['no_line_fit',d]);return None
  v=V[0]
  result.append([int(max(np.flatnonzero(w),default=0)) for w in (v[::2],v[1::2])])
 return np.array(result).T.tolist()
def support(s):
 return [e for e in itertools.product(*(range(i+1) for i in s[:3])) if sum(e)<=s[3]]
def matrix(X,B):
 t=[powers(v,max(e[i] for e in B)) for i,v in enumerate(X.T)]
 i,j,k=np.array(B).T
 return (t[0][i]*t[1][j]%P*t[2][k]%P).T
def sparse(ask,rng,B,log):
 # Search for a recurrence on geometric samples, then enumerate possible roots.
 base=rng.integers(2,P,size=3)
 roots=matrix(base[None,:],B)[0]
 y=ask(powers(base,39))
 V=null(np.lib.stride_tricks.sliding_window_view(y,17))
 if not len(V):log.append(['no_recurrence',16]);return
 v=V[0];vals=v@powers(roots,len(v)-1)%P;ids=np.flatnonzero(vals==0)
 if len(ids)!=max(np.flatnonzero(v)):log.append(['root_count',len(ids)]);return
 short=[B[j] for j in ids]
 if not short:return
 W=null(np.column_stack([powers(roots[ids],39),-y]))
 if len(W) and W[0,-1]:return encode(W[0],short,[(0,0,0)])
def solve(ask,submit,seed,log,order):
 rng=np.random.default_rng(seed)
 for d in order:
  b=bounds(ask,rng,d,log)
  if not b:continue
  A,D=map(support,b);n=len(A)+len(D)
  log.append(['basis',b,n])
  if len(D)==1:
   p=sparse(ask,rng,A,log)
   if p and submit(p):return True
  if n>850:log.append(['basis_limit',n]);continue
  X=rng.integers(1,P,size=(n+7,3));y=ask(X)
  W=null(np.column_stack([matrix(X,A),-y[:,None]*matrix(X,D)]))
  if not len(W):log.append(['no_dense_fit',n])
  for w in W:
   if any(w[len(A):]) and submit(encode(w,A,D)):return True
 return False
def send(a):
 print(json.dumps(a),flush=True);return json.loads(input())
if __name__=='__main__':
 for line in sys.stdin:
  seed,order=json.loads(line);log=[]
  def ask(X):
   y=send(['ask',X.tolist()])
   if y is None:raise ZeroDivisionError
   return np.array(y,dtype='int64')
  def submit(p):
   good=send(['verify',p])
   if not good:log.append(['failed_identity',p])
   return good
  try:ok=solve(ask,submit,seed,log,order)
  except ZeroDivisionError:ok=False;log.append(['pole'])
  print(json.dumps(['done',ok,log]),flush=True)
