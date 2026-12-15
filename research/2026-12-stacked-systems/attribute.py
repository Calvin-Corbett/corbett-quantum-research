"""Match the layouts of scan.py. Count adjacent increases and upward half-crossings."""
import numpy as np
N=512
ns=np.arange(1,N+1)
for seed in [1512,1513]:
    rng=np.random.default_rng(seed)
    m=2048
    sigma=np.exp(rng.uniform(np.log(.005),np.log(.7),(m,1)))
    s=rng.choice([-1,1],(m,N))
    s[::4]=1
    s[1::4]=(-1)**ns
    s[2::4]=(-1)**((ns-1)//8)
    z=s.cumsum(1)
    h=s.reshape(m,-1,8).cumsum(2).reshape(m,N)
    for kind,x,g in [('independent',ns,s),('shared',z*z,z),('blocks8',(2*h*s-1).cumsum(1),h),('binary',z*z,z)]:
        def vis(t):
            if kind=='binary': return abs(np.cos(sigma*np.sqrt(t)))
            return np.exp(-.5*sigma**2*t)
        before=vis(x)[:,:-1]
        after=vis(x)[:,1:]
        flip=vis(x-4*(g-s)*s)[:,1:]
        independent=(vis(x)*vis(np.ones_like(s)))[:,:-1]
        cross=(before<.5)&(after>=.5)
        cancel=((g-s)*s)[:,1:]<0
        up=after>before+1e-12
        assert not (cross&(independent>=.5)).any()
        if kind!='binary': assert not (up&~cancel).any()
        print(seed,kind,'builds',cross.any(axis=1).sum(),'rises',up.sum(),'crossings',cross.sum(),'opposing', (cross&cancel).sum(),'same direction',(cross&~cancel).sum(),'flip still crosses',(cross&(flip>=.5)).sum(),'independent still crosses',(cross&(independent>=.5)).sum())
