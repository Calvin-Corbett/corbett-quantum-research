# Copy-and-freeze controls: random re-touch interactions (control must fire), copy-and-freeze fix, dt convergence.
import numpy as np
from scipy.linalg import expm
import os; src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'copy_and_freeze_check.py')).read(); exec(src[:src.index('# ---------------- T1/T2')])
rng=np.random.default_rng(7)
n=4;regs=[1,2,3];psi0=np.zeros(16,complex);psi0[0]=1
def emb(Hloc,n):   # Hloc on qubits (0,1) -> full
    return np.kron(Hloc,np.eye(2**(n-2)))
def emb5(Hloc):    # on qubits (0,1) of 5
    return np.kron(Hloc,np.eye(8))
print("trial | C1 |Bell-read| | read vs unread (R2 broken) | C2 copy-and-freeze |Bell-read|")
for t in range(6):
    A=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)); Hr=(A+A.conj().T)/2
    W=[(free(n)+write(0,1,n),1.0,1),(free(n)+emb(Hr,n),0.7,None),(free(n)+write(0,2,n),1.0,2),(free(n),0.7,None),(free(n)+write(0,3,n),1.0,3)]
    rc=run(n,regs,W,psi0,dt=5e-4)
    n2=5;p0=np.zeros(32,complex);p0[0]=1
    Pa=op(np.diag([0.,1]).astype(complex),1,n2); Hc=(np.pi/2)*Pa@(np.eye(32)-op(X,4,n2))
    W2=[(free(n2)+write(0,1,n2),1.0,None),(Hc,1.0,4),(free(n2)+emb5(Hr),0.7,None),(free(n2)+write(0,2,n2),1.0,2),(free(n2),0.7,None),(free(n2)+write(0,3,n2),1.0,3)]
    rf=run(n2,[4,2,3],W2,p0,dt=5e-4)
    print(f"  {t}   | {np.abs(rc['bell']-rc['read']).max():.4f}      | {np.abs(rc['read']-rc['unread']).max():.4f}                     | {np.abs(rf['bell']-rc['read']).max():.1e}")

# integration-error check: the Bell-vs-quantum gap in the frozen model must shrink with dt
n=4;regs=[1,2,3];psi0=np.zeros(16,complex);psi0[0]=1
W=[(free(n)+write(0,1,n),1.0,1),(free(n),0.7,None),(free(n)+write(0,2,n),1.0,2),(free(n),0.7,None),(free(n)+write(0,3,n),1.0,3)]
for dt in [4e-4,2e-4,1e-4]:
    r=run(n,regs,W,psi0,dt=dt); print(f"dt={dt:.0e}: frozen-model max|Bell-quantum|={np.abs(r['bell']-r['read']).max():.2e}")
