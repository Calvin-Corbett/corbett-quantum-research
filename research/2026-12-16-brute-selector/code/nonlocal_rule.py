"""Hand-built nonlocal rule (Toner-Bacon style): Bob's outcome sees Alice's setting. Reproduces singlet CHSH."""
import numpy as np
rng=np.random.default_rng(0); M=2_000_000; l1,l2=rng.random(M),rng.random(M)
A_=[0,np.pi/2];B_=[np.pi/4,-np.pi/4];E=lambda a,b:-np.cos(a-b);S=0
for i,a in enumerate(A_):
  for j,b in enumerate(B_):
    A=np.where(l1<.5,1,-1); B=np.where(l2<(1+E(a,b))/2,A,-A); e=(A*B).mean()
    print((i,j),'measured %.4f quantum %.4f Alice avg %.4f Bob avg %.4f'%(e,E(a,b),A.mean(),B.mean())); S+=-e if (i,j)==(1,1) else e
print('CHSH %.4f (quantum 2.8284)'%abs(S))
