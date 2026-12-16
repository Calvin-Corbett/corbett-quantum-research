from fractions import Fraction as F
import random,os,sys,subprocess,json
from pathlib import Path
import numpy as np,sympy as s
from itertools import product
os.chdir('pair');sys.path.insert(0,os.getcwd())
from problems import symbolic,x,y,z
# Scalar propagation on the same ten clock vertices. Unit mismatch at the ends.
def inverse(a,b,c):
 a,b,c=map(s.sympify,(a,b,c))
 L=s.zeros(10)
 edges=[(0,1,a),(1,2,b)]+[(2+i,2+i+j,c) for i in range(8) for j in [1,2,4] if not i&j]
 for i,j,r in edges:
  L[i,i]+=1/r;L[j,j]+=1/r;L[i,j]-=1/r;L[j,i]-=1/r
 y=L[1:9,1:9].inv()*(-L[1:9,9])
 return s.cancel(y[0]/a)
rng=random.Random(154)
rows=[]
for j in range(12):
 v,u,w=[F(rng.randint(1,49),101) for _ in range(3)]
 rows.append([v,u,w,inverse(v,u,w)])
np.savetxt('queries.dat',np.array(rows,float).T.reshape(1,-1))
banks=[[],[],json.load(open('arms.json'))['recursive'][1],[line.split()[1] for line in open('archive.tsv')]]
spec=''.join('16 '+' '.join(b)+'\n' for b in banks)
out=subprocess.check_output(['./eval','queries.dat'],input=spec,text=True)
Path('trace.txt').write_text(out)
for i,line in enumerate(out.splitlines()):
 cost,jumps,*p=map(int,line.split())
 print('constraint cost',['old','joint','stored','fresh'][i%4],cost,jumps,end=' ')
 if not p:print('miss');continue
 u,v=symbolic(p)
 print(u,'over',v)
 assert u*(6*x+6*y+5*z)==v*6
os.chdir('../modular');sys.path.insert(0,os.getcwd())
from engine import P
A,B,C=s.symbols('A B C')
for j in [0]:
 proc=subprocess.Popen([sys.executable,'engine.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 def target(a,b,c):
  return inverse(a,b,c)
 msg=[587+j,[1,2,4,8]];calls=0;verified=False
 while True:
  print(json.dumps(msg),file=proc.stdin,flush=True)
  tag,*data=json.loads(proc.stdout.readline())
  if tag=='ask':
   msg=[]
   for a,b,c in data[0]:
    val=target(F(a),F(b),F(c))
    msg.append(int(val.p)*pow(int(val.q),-1,P)%P)
   calls+=len(msg)
  elif tag=='verify':
   data_saved=data[0]
   top,bot=[sum(q*A**i*B**k*C**l for q,i,k,l in v) for v in data[0]]
   f=s.cancel(top/bot)
   verified=msg=bool(bot!=0 and s.cancel(f-target(A,B,C))==0)
  else:
   assert verified and data[0]
   Path('choice%d.json'%j).write_text(json.dumps(data_saved))
   print('queries',calls,'formula',f,'log',data[1]);break
 proc.stdin.close();assert proc.wait()==0
