"""Published-summary audit of Henke and Preimesberger et al., Nature Physics,
9 Dec 2026. No raw data downloaded. The calculations are conditional model bounds,
not an experimental refit. Python 3 + NumPy.
"""
import numpy as np
from math import sqrt, log
# Published upper estimates of widths, in um and um^-1, and witness.
x,dx=1.164,.044
k,dk=.487,.009
W,dW=.321,.027
N,dN=.059,.008
C,dC=.14,.02
F,dF=.543,.008
print('MGVT product from reported widths', (x*k)**2)
print('independent-error propagation',2*(x*k)**2*sqrt((dx/x)**2+(dk/k)**2))
print('nominal distances to separability, in reported standard deviations', (1-W)/dW,N/dN,(F-.5)/dF)
print('separable-weight caps (central, illustrative 1.96-sigma conservative)')
for label,mid,upper in [('CV',sqrt(W),sqrt(W+1.96*dW)),('negativity',1-2*N,1-2*(N-1.96*dN)),('concurrence',1-C,1-(C-1.96*dC)),('Bell fidelity',2*(1-F),2*(1-(F-1.96*dF)))]:
    print(label,mid,upper)
print('independent local Gaussian localization: sigma in um, c caps')
for s in [.01,.05,.1,.25,.5,1,2]:
    print(s,min(1,4*s*s*k*k),min(1,4*s*s*(k+1.96*dk)**2))
print('all-pair Gaussian localization, sigma minimum um',1/(2*k),1/(2*(k+1.96*dk)))
# CV physical Gaussian test (canonical dimensionless coordinates x_e,k_e,x_p,k_p).
X=np.array([1.,0,-1,0]); K=np.array([0.,1,0,1]); U=np.array([1.,0,1,0]); V=np.array([0.,1,0,-1]);
J=np.kron(np.eye(2),np.array([[0.,1],[-1,0]])); PT=np.diag([1.,1,1,-1]);
def tms(r):
    a=np.cosh(2*r)/2; b=np.sinh(2*r)/2
    return np.array([[a,0,b,0],[0,a,0,-b],[b,0,a,0],[0,-b,0,a]])
def witness(v): return (X@v@X)*(K@v@K)
def pt_min(v): return np.min(np.abs(np.linalg.eigvals(1j*J@PT@v@PT)))
r=-log(W)/4; base=tms(r)
print('dimensionless illustrative squeezed state r',r)
for n in [0,.1,1,10,100,10000]:
    cov=base+n*(np.outer(U,U)+np.outer(V,V))
    w=witness(cov); p=pt_min(cov)
    print('collective noise variance, W, PT symplectic min, local x variance',n,w,p,cov[0,0])
    assert abs(w-W)<1e-10
    assert abs(p-np.exp(-2*r)/2)<1e-8
# Random physical mixtures of product squeezed Gaussians and entangled TMS states,
# arbitrary component means. Check law of total covariance and c <= sqrt(W).
rng=np.random.default_rng(20261211); margin=float('inf')
for _ in range(5000):
    c=rng.random(); s,t=rng.uniform(-2,2,2)
    sep=np.diag(np.exp([2*s,-2*s,2*t,-2*t]))/2
    ent=tms(rng.uniform(0,3)); delta=rng.normal(size=4)
    mix=c*sep+(1-c)*ent+c*(1-c)*np.outer(delta,delta)
    margin=min(margin,witness(mix)-c*c)
    assert witness(mix)>=c*c-1e-10
print('5000 random physical mixture tests, minimum W-c^2',margin)
# Sharpness of c <= sqrt(W) as a bound using ONLY the product of variances.
# Fixed c, product vacuum component, squeezed remainder with zero means.
for r in [1,2,4,6]:
    c=.5; mix=c*np.eye(4)/2+(1-c)*tms(r)
    print('approach sharpness: r, W, c^2',r,witness(mix),c*c)
# An independent random local momentum kick adds its variance to k_e+k_p.
# An opposite kick on the photon cancels exactly, even at arbitrary variance.
for n in [0,.1,1,100]:
    local=base+n*np.outer([0,1,0,0],[0,1,0,0]); opposite=base+n*np.outer(V,V)
    assert abs((K@local@K)-(K@base@K)-n)<1e-10
    assert abs((K@opposite@K)-(K@base@K))<1e-10
print('Independent versus opposite kick checks passed.')
