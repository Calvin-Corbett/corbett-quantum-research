import numpy as np,random,json,math
def row(f,v,w,a,b,label):
 x=[float(i==f) for i in range(5)]+v;z=x+w+[t*t for t in v]
 return x+[0]*(16-len(x))+z+[0]*(36-len(z))+[a,b,label]
def tactic(script,j,y=0):
 v=[min(1,script.count(tok)/8) for tok in ['Int','Real','(* ','(+ ','(mod ','(- ','(= ','(ite ','(distinct ']]+[j/16]
 return row(4,v,[int(j==i) for i in range(10)],.7,.8,y)
def poly(seed,count):
 r=random.Random(seed);out=[]
 for j in range(count):
  a,b,c,p,q=r.randint(1,30),r.randint(1,30),r.randint(-900,900),r.randint(1,10),r.randint(1,10)
  for m in range(2,35):
   v=[a/30,b/30,c/900,p/10,q/10,m/34,math.gcd(a,m)/m,math.gcd(b,m)/m,math.gcd(p,m-1)/m,math.gcd(q,m-1)/m]
   ok={a*pow(t,p,m)%m for t in range(m)}.isdisjoint({(c-b*pow(t,q,m))%m for t in range(m)})
   out.append(row(3,v,[a%m/m,b%m/m,c%m/m,m%2],.2,.12,int(ok)))
 return np.array(out,'f')
if __name__=='__main__':
 new=json.load(open('new.json'));old=json.load(open('school.json'))
 seen=set();unique=[]
 for s,y in old[:180]+new:
  if s not in seen:unique.append([s,y]);seen.add(s)
 print(len(unique))
 for i,(key,part) in enumerate([('train',unique[:-240]),('val',unique[-240:-120]),('test',unique[-120:])]):
  a=np.array([tactic(s,j,y) for s,ys in part for j,y in enumerate(ys)],'f')
  seq=np.concatenate([np.load('rows%d.npz'%z)['rows'] for z in range(10)]) if not i else np.load('hold%d.npz'%(30+i))['rows']
  p=poly(127823+i,2400 if not i else 500)
  x=np.concatenate([seq,p,a]);assert x.shape[1]==55 and np.isfinite(x).all()
  print(key,x.shape,x[:,:5].sum(0));x.tofile(key+'.dat')
