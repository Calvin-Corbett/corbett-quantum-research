import ctypes as C,json,collections,hashlib
import numpy as np
from pathlib import Path
lib=C.CDLL('./bridge.so');lib.init.restype=lib.score.restype=None
def scores(path,rows):
 lib.init(path.encode(),0)
 x=np.array(rows,dtype='f',order='C',copy=True);x[:,54]=0
 y=np.zeros(len(x),'f')
 lib.score(C.c_void_p(x.ctypes.data),len(x),C.c_void_p(y.ctypes.data),0)
 assert np.isfinite(y).all()
 return y
def grade(name,rows,meta):
 y=scores(name,rows);groups=collections.defaultdict(list)
 for j,v in enumerate(meta):groups[v[0]].append(j)
 out={}
 for k,v in groups.items():
  j=max(v,key=lambda j:y[j]);out[k]=meta[j][-1]
 gold={k:list(map(int,z)) for k,*z in map(str.split,open('future32'))}
 assert len(gold)==5000
 exact=sum(z==gold[k] for k,z in out.items())
 result=dict(seq_hits=exact,wrong=len(out)-exact,abstain=len(gold)-len(out))
 for k,n in [(3,33),(4,16)]:
  mask=rows[:,k]==1
  pred=y[mask][-n*(500 if k==3 else 120):].reshape(-1,n)
  label=rows[mask,54][-pred.size:].reshape(-1,n)
  result['poly' if k==3 else 'tactics']=[int(label[np.arange(len(pred)),pred.argmax(1)].sum()),len(pred),int(label.max(1).sum())]
 result['MAE']=float(np.mean([np.mean(abs(y[rows[:,j]==1]-rows[rows[:,j]==1,54])) for j in range(5)]))
 return result
if __name__=='__main__':
 meta=json.load(open('hold32.json'));x=np.fromfile('test.dat','f').reshape(-1,55)
 assert len(meta)==sum(x[:,:3].sum(0))
 print(json.dumps({name:grade(name,x,meta) for name in ['epoch6','selected','latest']},indent=2))
