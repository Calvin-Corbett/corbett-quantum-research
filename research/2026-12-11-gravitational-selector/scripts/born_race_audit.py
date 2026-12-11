"""Born race / refinement / local-clock causality audit, 2026-12-11.
Standalone synthetic checks and arithmetic from published count summaries.
Requires numpy, scipy. Not a physical derivation of objective collapse.
"""
import numpy as np
from scipy.special import roots_legendre
from math import pi, atan, sqrt
rng=np.random.default_rng(20261211)

# Exact first nonempty clock bin with uniform tie-breaking.
def binned(p,h):
    p=np.asarray(p,dtype=float); n=len(p)
    x,w=roots_legendre((n+1)//2); x=(x+1)/2; w=w/2
    click=-np.expm1(-h*p)
    g=1-(1-x[:,None])*click[None,:]
    prod=g.prod(axis=1)
    return click*(w@(prod[:,None]/g))/(-np.expm1(-h*p.sum()))

err=0.; scaled=0.
for _ in range(2000):
    n=int(rng.integers(2,25)); p=rng.dirichlet(np.ones(n)); h=rng.uniform(.001,5)
    w=binned(p,h); err=max(err,abs(w.sum()-1)); assert np.min(w)>=0
    h0=.001; delta=(binned(p,h0)-p)/h0**2; leading=p*(p@p-p)/12
    scaled=max(scaled,np.max(abs(delta-leading)))
assert err<1e-12 and scaled<1e-6
print('2000 finite-bin checks: max normalization error',err,'max scaled Taylor residual at h=.001',scaled)

print('bin exposure h; split half into k equal branches; P(unsplit half)')
for h in [.1,.5,1.,2.,5.]:
    print(h,*[binned(np.r_[.5,np.full(k,.5/k)],h)[0] for k in [1,2,4,16,128]])

# Physical Gaussian threshold example: fresh |Z|² ~ Exp(1), so chance
# below h p is 1-exp(-hp). Equivalent first bin of exponential clocks.
# Independent continuous clocks vs coarsened ticks and uniform tie breaks.
N=350000
for p,h in [(np.array([.8,.2]),1.),(np.array([.5,.25,.25]),1.),(np.r_[.5,np.full(8,.5/8)],2.),(np.array([.1,.2,.3,.4]),.5)]:
    T=rng.exponential(size=(N,len(p)))/p
    exact=np.bincount(T.argmin(1),minlength=len(p))/N
    ticks=np.floor(T/h); priorities=rng.random(T.shape); priorities[ticks!=ticks.min(axis=1,keepdims=True)]=2
    empirical=np.bincount(priorities.argmin(1),minlength=len(p))/N
    prediction=binned(p,h)
    assert max(np.max(abs(exact-p)),np.max(abs(empirical-prediction)))<.005
    print('MC race p, h, exact, binned prediction, binned MC',p,h,exact,prediction,empirical)

# Countermodel: one-sided Brownian threshold race, independent normal variates
# from exact first-hitting time distribution T_j = 1/(p_j Z_j^2).
for p in [.2,.5,.8,.9]:
    z=rng.normal(size=(N,2)); empirical=np.mean(p*z[:,0]**2>(1-p)*z[:,1]**2)
    theory=2/pi*atan(sqrt(p/(1-p)))
    assert abs(empirical-theory)<.005
    print('Brownian first passage p, probability, MC',p,theory,empirical)

# Two independent local clocks, no inhibitor available until causal delay d.
# A second actual click occurs if the clock difference is less than d.
for p in [.1,.25,.5,.8]:
    for z in [.01,.1,1.,5.]:
        expected=p*(-np.expm1(-z*(1-p)))+(1-p)*(-np.expm1(-z*p))
        times=rng.exponential(size=(N,2))/[p,1-p]
        emp=np.mean(abs(times[:,0]-times[:,1])<z)
        assert abs(emp-expected)<.005
        if p==.5: print('causal delay lambda*d, double probability, MC',z,expected,emp)
# Independent local gate at matched station times with duration < causal delay.
for a in [.5,.9,.99,.999]:
    h=-np.log1p(-a); both=(-np.expm1(-.5*h))**2
    print('balanced gate any click, both, both conditional on >=1',a,both,both/a)

# Common scalar brightness with conditional independent clicks and monotone responses
# cannot create negative covariance. Anti-correlated branch fractions can, but the
# next bound forces near-exclusive allocation for the specified finite-gate model.
mincov=np.inf; mingap=np.inf
for _ in range(4000):
    p=rng.dirichlet(np.ones(20)); x=np.sort(rng.random(20)); a,b=np.exp(rng.uniform(-6,3,2))
    A=-np.expm1(-a*x); B=-np.expm1(-b*x)
    cov=p@(A*B)-(p@A)*(p@B); mincov=min(mincov,cov)
    B=-np.expm1(-b*(1-x)); alpha=(p@(A*B))/((p@A)*(p@B)); m=p@x
    L=(-np.expm1(-a)/a)*(-np.expm1(-b)/b)
    lower=L*(p@(x*(1-x)))/(m*(1-m)); mingap=min(mingap,alpha-lower)
assert mincov>=-1e-12 and mingap>=-1e-12
print('4000 latent-power checks: min common-intensity covariance',mincov,'min alpha bound gap',mingap)
# Published Table 1 central counts, Guerreiro et al. (2012), arXiv:1204.1712.
pa=94800/5570000; pb=63800/5860000; pab=4/17145000
alpha=pab/(pa*pb)
print('published central rates, product, alpha',pa,pb,pab,pa*pb,alpha)
print('independence expected triples at published joint exposure',(pa*pb)*17145000)
for k in [.01,.1,1.]:
    L=(-np.expm1(-k)/k)**2; split=alpha/(4*L)
    print('illustrative calibrated k, E[X(1-X)] upper, midrange probability upper',k,split,split/.09)
print('all assertions passed')
