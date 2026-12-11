"""Readable classical noise predictor in chained Bell experiments.
Synthetic finite-probability models, not an experimental data fit.
Python 3 + numpy + scipy. All edge outputs +/-1.
"""
import numpy as np
from scipy.optimize import linprog
from math import pi, cos, log, sqrt, ceil
rng=np.random.default_rng(20261211)
a=np.array([1,1,-1,-1]); b=np.array([1,-1,1,-1]); ab=a*b

def signs(L):
    s=np.ones(L); s[-1]=-1; return s

def construct(errors, bias):
    """Binary equally likely record; minus-record box is global output flip.
    Returns conditional plus-record boxes in cyclic edge orientation.
    Requires sum(errors)<=1, bias in [0,1]."""
    e=np.array(errors); L=len(e); I=e.sum(); s=signs(L)
    step=2*min(bias,I)*e/I if I>0 else np.zeros(L)
    switch=2*max(0,bias-I)/L
    m=bias; q=[]
    for i in range(L):
        v=m-step[i]
        q.append((1+a*m+b*s[i]*v+ab*s[i]*(1-2*e[i]))/4)
        m=v-switch
    assert abs(m+bias)<1e-12
    return np.array(q)

def metrics(q):
    L=len(q); s=signs(L); u=q@a; v=q@b
    errors=(1-s*(q@ab))/2
    d=abs(u-np.roll(v,1))/2
    return u[0],errors.sum(),d

def lp_opt(e,bias,kind='sum'):
    L=len(e); s=signs(L); n=4*L+(L if kind=='sum' else 1)
    eq=[]; rhs=[]; ineq=[]; irhs=[]
    for i in range(L):
        r=np.zeros(n); r[4*i:4*i+4]=1;eq.append(r);rhs.append(1)
        r=np.zeros(n); r[4*i:4*i+4]=ab;eq.append(r);rhs.append(s[i]*(1-2*e[i]))
    r=np.zeros(n); r[:4]=a;eq.append(r);rhs.append(bias)
    for i in range(L):
        r=np.zeros(n);r[4*i:4*i+4]=a/2;j=(i-1)%L;r[4*j:4*j+4]-=b/2
        for z in [-1,1]:
            rr=z*r;rr[4*L+(i if kind=='sum' else 0)]=-1;ineq.append(rr);irhs.append(0)
    obj=np.r_[np.zeros(4*L),np.ones(n-4*L)]
    ans=linprog(obj,A_ub=ineq,b_ub=irhs,A_eq=eq,b_eq=rhs,bounds=(0,None),method='highs')
    assert ans.success,ans.message
    return ans.fun

err=0; positivity=0; lp_err=0; meanerr=0
for i in range(2000):
    L=2*int(rng.integers(2,17)); e=rng.dirichlet(np.ones(L))*rng.random(); bias=rng.random()
    q=construct(e,bias); bb,I,d=metrics(q); D=max(0,bias-I)
    # actual observed box after averaging R=+ and R=-
    obs=(q+q[:,::-1])/2; target=(1+ab[None,:]*signs(L)[:,None]*(1-2*e[:,None]))/4
    meanerr=max(meanerr,np.max(abs(obs-target)))
    positivity=min(positivity,q.min()); err=max(err,abs(bb-bias),abs(d.sum()-D),np.max(abs(d-D/L)))
    if i<240:
        lp_err=max(lp_err,abs(lp_opt(e,bias)-D),abs(lp_opt(e,bias,'max')-D/L))
assert max(err,meanerr,lp_err)<1e-10 and positivity>-1e-12
print('2000 exact constructions; min probability',positivity,'max construction error',err,'unconditional box error',meanerr)
print('480 independent LP optimizations, max discrepancy',lp_err)
# General conditional record distributions and possibly different setting distributions.
# reference pi is conditional record distribution at target edge 0.
min_margin=np.inf; min_coarse_margin=np.inf; min_leak_margin=np.inf
for i in range(5000):
    L=2*int(rng.integers(2,10)); K=int(rng.integers(2,10)); s=signs(L)
    # Include near-extremal cases, rather than only noisy boxes with I>>1.
    p=[]
    for r in range(K):
        er=rng.dirichlet(np.ones(L))*rng.uniform(0,.9)
        box=construct(er,rng.random())
        if rng.random()<.5: box=box[:,::-1]
        mix=rng.choice([0.,0.,.001,.01,.1])
        p.append((1-mix)*box+mix*rng.dirichlet(np.ones(4),size=L))
    p=np.array(p); pi0=rng.dirichlet(np.ones(K))
    u=p@a;v=p@b;e=(1-s[None,:]*(p@ab))/2
    pred=np.sign(u[:,0]); pred[pred==0]=1
    B=pi0@abs(u[:,0]); I=pi0@e.sum(axis=1); D=pi0@(abs(u-np.roll(v,1,axis=1)).sum(axis=1)/2)
    # Coarse signed readout version uses just R=pred, rather than all K categories.
    U=pi0@(pred[:,None]*u); V=pi0@(pred[:,None]*v); Dc=abs(U-np.roll(V,1)).sum()/2
    min_margin=min(min_margin,I+D-B);min_coarse_margin=min(min_coarse_margin,I+Dc-B)
    pes=(1-.05)*pi0+.05*rng.dirichlet(np.ones(K),size=L);pes[0]=pi0
    Iobs=np.sum(pes.T*e); leak=abs(pes-pi0).sum()/2
    min_leak_margin=min(min_leak_margin,Iobs+leak+D-B)
assert min(min_margin,min_coarse_margin,min_leak_margin)>-1e-12
print('5000 general probability tables: min margins',min_margin,min_coarse_margin,min_leak_margin)
# Deterministic globally contextual selector using a pre-shared uniform seed:
# R assigns Alice first sign; B sign is R times desired sign with independent failure.
# A fully readable exact deterministic model necessarily has conditional signalling.
for m in [2,4,8,16,32,64]:
    I=m*(1-cos(pi/(2*m))); maxG=(1+I)/2; req=max(0,.8-I); per=req/(2*m)
    print('ideal m,I,max G if NS, D required for G=.9, min max junction TV',m,I,maxG,req,per)
print('optimal settings count for a uniform junction TV allowance')
for vis,eps in [(1,0),(.999,.0001),(.99,.001),(.98,.002),(.95,.005),(.9,.01)]:
    if vis==1 and eps==0: print(vis,eps,'infimum as m goes to infinity',.5);continue
    ms=np.arange(2,10001); costs=ms*(1-vis*np.cos(pi/(2*ms))+2*eps); k=np.argmin(costs);m=ms[k]
    print(vis,eps,int(m),costs[k],min(1,(1+costs[k])/2))
print('CHSH-only reference S=2.271, hypothetical uniform-input interpretation',1.5-2.271/4, .5*(1+sqrt(2-2.271**2/4)))
print('all assertions passed')
