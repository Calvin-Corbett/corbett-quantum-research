from fractions import Fraction as F
import random,os,sys,subprocess,json
from pathlib import Path
import numpy as np,sympy as s
from itertools import product
os.chdir('pair');sys.path.insert(0,os.getcwd())
from problems import symbolic,x,y,z
# Coarse-grain all microstates giving a certain prediction.
# Solve conservation for each basis input. Rates on each side port = z/2 for center input.
def flow(a,b,c,d):
 c=s.sympify(c)
 M=s.Matrix([[0,d,2*c],[c/2,0,c/2],[2*c,d,0]])
 return M.inv()*(a*M*s.ones(3,1)-b*s.ones(3,1))
rng=random.Random(337)
rows=[]
for j in range(12):
 a,b,c,d=[F(rng.randint(1,100),101) for _ in range(4)]
 h=flow(a,b,c,d)
 rows.extend([[a,b,c,h[0]],[a,b,d,h[1]]])
np.savetxt('queries.dat',np.array([np.array(rows[i::2],float).T.flatten() for i in range(2)]))
banks=[[],[],json.load(open('arms.json'))['recursive'][1],[line.split()[1] for line in open('archive.tsv')]]
spec=''.join('16 '+' '.join(b)+'\n' for b in banks)
out=subprocess.check_output(['./eval','queries.dat'],input=spec,text=True)
Path('trace.txt').write_text(out)
for i,line in enumerate(out.splitlines()):
 cost,jumps,*p=map(int,line.split())
 print(['edge','center'][i//4],['old','joint','stored','fresh'][i%4],cost,jumps,end=' ')
 if not p:print('miss');continue
 u,v=symbolic(p)
 print(u,'over',v)
 assert u*z==v*(x*z+(1 if i>=4 else -1)*y)
os.chdir('../modular');sys.path.insert(0,os.getcwd())
from engine import P
A,B,C=s.symbols('A B C')
for j in [0,1]:
 proc=subprocess.Popen([sys.executable,'engine.py'],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
 def target(a,b,c):
  return (flow(a,b,c,1)[0] if j==0 else flow(a,b,1,c)[1])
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
