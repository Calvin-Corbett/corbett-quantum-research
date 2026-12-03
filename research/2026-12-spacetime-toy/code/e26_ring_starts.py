# e26 companion: the 12-ring from three starting strengths (unsymmetrized loop), to show which fixed point it lands on.
import sys, numpy as np, scipy.sparse.linalg as sla
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__))); from lib import bits, build, MI, allpairs
n=12;B=bits(n);psi0=np.ones(2**n,complex)/np.sqrt(2**n);pairs=allpairs(n);h,tau,k=0.5,1.0,4.0
def F(J):
    psi=sla.expm_multiply(-1j*tau*build(n,dict(zip(pairs,J)),'ising',h,B),psi0);I=MI(psi,n);return k*np.array([I[p] for p in pairs])
g=np.array([1.0 if (j-i)%n in(1,n-1) else 0 for i,j in pairs])
for label,J0 in [("start exact ring J=1",g),("start ring J=0.5",0.5*g),("start ring J=2",2*g)]:
    J=J0.copy(); traj=[]
    for it in range(400):
        Jn=F(J); d=np.abs(Jn-J).max(); J=0.7*J+0.3*Jn
        if it%20==0: traj.append(round(float(J[g==1].mean()),4))
        if d<1e-10: break
    cl={}
    for a,(i,j) in enumerate(pairs): cl.setdefault(min((j-i)%n,(i-j)%n),[]).append(J[a])
    print(label, f"iters={it+1} resid={d:.1e}")
    print("  link-mean trajectory every 20 steps:",traj)
    print("  per distance: "+"  ".join(f"d{dd}: mean {np.mean(v):.4f} spread {np.ptp(v):.1e}" for dd,v in sorted(cl.items())))
