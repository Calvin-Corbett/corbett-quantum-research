"""Frozen joint search. Input CSV is x,y,z,target with no header, at least 12 rows."""
from pathlib import Path
import subprocess,sys,json,tempfile
from fractions import Fraction as F
import numpy as np
base=Path(__file__).resolve().parent/'first_click'/'pair'
sys.path.insert(0,str(base))
from problems import symbolic
def main(file):
 rows=[[F(a.strip()) for a in line.split(',')] for line in Path(file).read_text().splitlines() if line.strip()]
 if len(rows)<12 or any(len(r)!=4 for r in rows):raise ValueError('need 12 or more rows of four numbers')
 samples=np.array(rows[:12],float)
 if not np.isfinite(samples).all() or (samples[:,:3]<=0).any():raise ValueError('use finite positive search inputs')
 banks=[[],[],json.loads((base/'arms.json').read_text())['recursive'][1],[line.split()[1] for line in (base/'archive.tsv').read_text().splitlines()]]
 spec=''.join('16 '+' '.join(b)+'\n' for b in banks)
 with tempfile.NamedTemporaryFile(mode='w') as f:
  np.savetxt(f,samples.T.reshape(1,-1));f.flush()
  out=subprocess.check_output(['./eval',f.name],input=spec,cwd=base,text=True)
 if len(out.splitlines())!=4:raise RuntimeError('missing solver output')
 for name,line in zip(['older','joint','stored operations','current operations'],out.splitlines()):
  cost,jumps,*p=map(int,line.split())
  if not p:print(name,'no fit');continue
  u,v=symbolic(p)
  def match(r):
   a,b,c,t=r
   def ev(poly):return sum(int(d)*a**i*b**j*c**k for (i,j,k),d in poly.items())
   return ev(v)!=0 and ev(u)==t*ev(v)
  print(name,'candidate (%s) / (%s)'%(u,v),'exact fit',sum(map(match,rows[:12])),'/12','extra',sum(map(match,rows[12:])),'/',len(rows)-12,'cost',cost,'macro jumps',jumps)
if __name__=='__main__':main(sys.argv[1])
