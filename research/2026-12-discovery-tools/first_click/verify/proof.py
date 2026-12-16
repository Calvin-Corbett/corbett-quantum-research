from data import tactic
from evaluate import scores
import numpy as np, subprocess,sys,json
from pathlib import Path
out=[]
def test(name,decl,ass,conclusion):
 s=decl+'\n(assert '+ass+')\n(assert (not '+conclusion+'))'
 order=np.argsort(-scores('selected',[tactic(s,j) for j in range(16)]))
 trials=[]
 for j in order:
  ans=subprocess.run([sys.executable,'worker.py',str(j)],input=s,capture_output=True,text=True,timeout=8).stdout.strip()
  trials.append([int(j),ans])
  if ans in ('sat','unsat'):break
 print(name,trials,flush=True);out.append([name,s,trials])
def var(names,t='Int'):return ''.join(f'(declare-const {n} {t})' for n in names.split())
def check(name,variables,p,q):test(name,var(variables,'Real'),p,q)
check('real local oscillator leaves dephasing unchanged','a b c','true','(= (- (* 2 (- a c) (- b c)) (* (- a c) (- a c)) (* (- b c) (- b c))) (- (* (- a b) (- a b))))')
check('route weight telescopes','s w m','(and (> m 0) (> s w) (> w 0))','(= (* (/ (- s w) (* m s)) (/ 1 (- s w))) (/ 1 (* m s)))')
Path('local.json').write_text(json.dumps(out,indent=1))
assert all(v[-1][1]=='unsat' for _,_,v in out)
