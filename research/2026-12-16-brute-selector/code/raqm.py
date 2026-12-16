import numpy as np
from fractions import Fraction as F
# Palmer's RaQM rule (arXiv:2602.16382 eq 1): a measurement is physically allowed only if
# cos^2(theta/2) is rational AND the angle is a rational fraction of a full turn.
# Brute-force every CHSH setting combo on a fine grid and keep only combos where ALL FOUR
# setting pairs are simultaneously allowed (that's what a Bell argument needs).
def allowed(deg):  # deg integer on a 1/4-degree grid -> rational fraction of the turn automatically
    c=np.cos(np.radians(deg)); # cos must be rational; Niven: only 0, ±1/2, ±1 qualify
    return any(abs(c-v)<1e-12 for v in (0,.5,-.5,1,-1))
grid=np.arange(0,360,0.25)
ok={g:allowed(g) for g in grid}
best=0;n=0;tot=0
for ap in grid:
  for b in grid:
    if not ok[b%360] or not ok[(ap-b)%360] or not ok[ap%360]: continue
    for bp in grid:
      tot+=1
      if not(ok[bp%360] and ok[(ap-bp)%360] and ok[(b-bp)%360]):continue
      n+=1
      E=lambda x,y:-np.cos(np.radians(x-y))
      S=abs(E(0,b)+E(0,bp)+E(ap,b)-E(ap,bp)); best=max(best,S)
print('setting combos checked (with a=0):',len(grid)**3)
print('combos where all four measurements are allowed:',n)
print('highest CHSH among them: %.4f   (quantum needs 2.828 at 0/90/45/-45)'%best)
print('is the standard 45-degree Bell setting allowed?', ok[45.0], '| cos^2(22.5deg)=%.6f, irrational'%np.cos(np.radians(22.5))**2)
