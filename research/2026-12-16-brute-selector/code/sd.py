import numpy as np, itertools
from scipy.optimize import minimize
L=list(itertools.product([1,-1],repeat=4))           # 16 local deterministic plans: A0,A1,B0,B1
P=np.array(L)
A_=[0,np.pi/2];B_=[np.pi/4,-np.pi/4]
def run(lam_corr_target):
    # q[ab,λ]: probability of hidden plan λ given the settings pair. Uniform settings.
    def unpack(x):
        q=np.exp(x.reshape(4,16)); return q/q.sum(1,keepdims=True)
    def MI(q):
        qb=q.mean(0); return (q*np.log2(q/qb)).sum()/4
    def E(q):
        out=[]
        for ab,(a,b) in enumerate(itertools.product([0,1],[0,1])):
            out.append((q[ab]*P[:,a]*P[:,2+b]).sum())
        return np.array(out)
    def margins(q):
        return np.array([(q[ab]*P[:,i]).sum() for ab in range(4) for i in range(4)])
    def S(q):e=E(q);return e[0]+e[1]+e[2]-e[3]
    best=None
    for t in range(12):
        x0=np.random.default_rng(t).normal(size=64)
        cons=[{'type':'ineq','fun':lambda x:lam_corr_target-MI(unpack(x))},
              {'type':'eq','fun':lambda x:margins(unpack(x))}]
        r=minimize(lambda x:S(unpack(x)),x0,constraints=cons,method='SLSQP',options={'maxiter':800})
        q=unpack(r.x)
        if MI(q)<=lam_corr_target+1e-4 and np.abs(margins(q)).max()<1e-4:
            if best is None or abs(S(q))>best[0]: best=(abs(S(q)),MI(q))
    return best
for cap in [0,0.01,0.02,0.04,0.06,0.08,0.1,0.15,0.2,0.3,0.5]:
    b=run(cap); print(f'allowed hidden-setting correlation {cap:5.3f} bits -> best CHSH {b[0]:.3f}' if b else f'{cap} failed',flush=True)
