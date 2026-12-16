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
check('projection dual','x y p u v r b m c','(and (>= x 0) (>= y 0) (>= p 0) (>= u 0) (>= v 0) (>= r 0) (<= (+ x p) (- (/ 1 2) (/ r 2))) (<= y (- (/ 1 2) (/ r 2))) (= b (+ y u v)) (<= m (- r v)) (<= (* 2 c) (+ x y (* 3 p) (/ u 3) (/ r 2) v)))','(<= (* 2 (+ x y m)) (- (+ (/ 17 6) (/ b 3)) (* 2 c)))')
check('edge Cauchy bound','a b c t','(and (> t 0) (>= a 0) (>= b 0) (<= (* c c) (* a b)))','(<= (* 2 t c) (+ (* t t a) b))')
Path('edge.json').write_text(json.dumps(out,indent=1))
assert all(v[-1][1]=='unsat' for _,_,v in out)
