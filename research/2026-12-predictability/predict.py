"""Fresh preparations with N constituents. All errors normalized by one-site RMS."""
import numpy as np
from scipy.special import ndtr,bdtr

print('split gas variance ratios',10**(np.array([-4.9,-4.4,3.8])/10))
print('ion clock predicted ratio at eight',8**-.5)
print('C70 half visibility pressure range in 1e-7 mbar',np.log(2)*np.array([4.6,13.2]))
n=np.arange(1,4097)
def check(label,var,prob):
    def first(mask):
        return n[mask][0] if mask.any() else '-'
    print(label, 'RMS sizes 20,10,5%',*[first(var<=q*q+1e-15) for q in [.2,.1,.05]],
          '95% within 0.1 first',first(prob>=.95),'last fail',n[prob<.95][-1] if (prob<.95).any() else '-')
    for size in [99,100,101,385,4096]:
        print(size,round(np.sqrt(var[size-1]),6),round(prob[size-1],6))
def gauss(var):
    return 2*ndtr(.1/np.sqrt(var))-1
for f in [0,.001,.005,.01,.02,1]:
    v=f+(1-f)/n
    check('Gaussian common fraction '+str(f),v,gauss(v))
# One continuous-variable particle per independent, equal-width minimum-uncertainty
# Gaussian. Free spreading changes the absolute unit but not normalized width.
# Independent binary +/-1 outcomes, then perfectly correlated clusters of size b.
for b in [1,2,8,32]:
    k=n//b
    r=n%b
    var=(k*b*b+r*r)/n**2
    p=np.zeros(len(n))
    for sign in [-1,1]:
        # |b*(2X-k)+sign*r| <= n/10
        hi=(n+10*b*k-10*sign*r)//(20*b)
        lo=-((n-10*b*k+10*sign*r)//(20*b))
        def cdf(t):
            return np.where(t<0,0.,bdtr(np.clip(t,0,k),k,.5))
        p+=.5*(cdf(hi)-cdf(lo-1))
    check('binary blocks '+str(b),var,p)
    assert np.all((p>=-1e-9)&(p<=1+1e-9))
    for N in range(1,13):
        from itertools import product
        counts=[sum(z[i//b] for i in range(N)) for z in product([-1,1],repeat=(N+b-1)//b)]
        assert np.isclose(np.mean(10*np.abs(counts)<=N),p[N-1])
        assert np.isclose(np.var(counts)/N**2,var[N-1])
# Counterexample to a variance-only confidence boundary: iid random impulses.
# At 400 sites let a single site's impulse have probability 1/2500, size 50, random sign.

# Exact recurrence, including zero impulses.
dist=np.ones(1)
for N in range(1,401):
    dist=np.convolve(dist,[.0002,.9996,.0002])
print('N=400 RMS .05, Gaussian vs rare kick coverage',gauss(.0025),dist[400])
assert dist[400]<.95<gauss(.0025)
# Parameter sweep. Mean displacement of two equally noisy Gaussian alternatives:
# independent component plus common component, with a fraction of signs reversed.
# sum of signs after N additions is N-2*floor(N*a).
for seed in [372,373]:
    rng=np.random.default_rng(seed)
    crossed=lost=indonly=0
    for _ in range(32):
        a=rng.uniform(0,.5,(128,1))
        f=rng.uniform(0,.1,(128,1))
        S=n-2*np.floor(n*a)
        v=(1-f)/n+f*(S/n)**2
        hit=v<=.01
        crossed+=hit.any(1).sum()
        lost+=(hit[:,:-1]&~hit[:,1:]).any(1).sum()
        indonly+=((1-f)/n+f<=.01).any(1).sum()
    print(seed,'builds 4096 crossing, later lost, same-sign control',crossed,lost,indonly)
