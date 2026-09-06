"""Fresh-collision repair and thermal realization audit. Invented models, not data."""
import json
from pathlib import Path
import numpy as np
from scipy.special import betainc, expit
from scipy.integrate import solve_bvp

rng = np.random.default_rng(2026090505)


def collision_run(p0, a, b, n, nu=1.):
    # Initial fresh contact precedes activation. Independent reservoir bits.
    p = np.full(n,p0)
    s = np.where(rng.random(n)<b,1.,-1.)
    for _ in range(10000):
        idx=np.flatnonzero((p>0)&(p<1))
        if not len(idx): return p
        pi,si=p[idx],s[idx]
        hit=np.where(si>0,-np.log(pi),-np.log1p(-pi))/(a*nu)
        collision=rng.exponential(1/nu,len(idx))
        ends=hit<=collision
        dt=np.minimum(hit,collision)
        new=np.where(si>0,pi*np.exp(a*nu*dt),1-(1-pi)*np.exp(a*nu*dt))
        new=np.where(ends,(si+1)/2,new)
        assert new.min()>-1e-12 and new.max()<1+1e-12
        p[idx]=np.clip(new,0,1)
        # Replacement can retain the sign. Do not confuse collision and flip rates.
        s[idx[~ends]]=np.where(rng.random(np.sum(~ends))<b,1.,-1.)
    raise AssertionError('Not absorbed')


def compare(out, predicted):
    mean=float(out.mean()); se=float(out.std(ddof=1)/np.sqrt(len(out)))
    z=abs(mean-predicted)/se
    assert z<5, (mean,predicted,z)
    return dict(mean=mean, predicted=float(predicted), standard_error=se,z=z)


def thermal_solution(eps, nodes):
    def fun(x,y):
        lp=2*expit(-2*eps*x); lm=2*expit(2*eps*x)
        return np.vstack((y[2],y[3],
            -eps*((x+1)*y[2]+lp*(y[1]-y[0])),
            -eps*((x-1)*y[3]+lm*(y[0]-y[1]))))
    def bc(l,r):return np.array([l[0],l[1],r[0]-1,r[1]-1])
    x=np.linspace(-1,1,nodes)
    y=np.vstack(((x+1)/2,(x+1)/2,np.full_like(x,.5),np.full_like(x,.5)))
    sol=solve_bvp(fun,bc,x,y,tol=1e-9,max_nodes=20000)
    assert sol.success,sol.message
    xx=np.linspace(-1,1,1001); h=sol.sol(xx)[:2]
    assert h.min()>-1e-9 and h.max()<1+1e-9
    assert np.max(abs(h[0]+h[1,::-1]-1))<1e-8
    return sol


result={'status':'checks passed; model calculations only','collision_cases':[],
        'fresh_trials':[], 'thermal_cases':[]}
n=30000
for a in [.25,.5,1.]:
    for b in [.4,.5,.6]:
        p0=.2
        predicted=betainc((1-b)/a,b/a,p0)
        out=collision_run(p0,a,b,n)
        result['collision_cases'].append(dict(a=a,b=b,frequency=compare(out,predicted)))
previous=None
for trial in range(1,5):
    out=collision_run(.2,.5,.5,60000)
    row={'trial':trial,'frequency':compare(out,.2)}
    if previous is not None:
        for y in [0,1]:row['given_previous_'+str(y)]=compare(out[previous==y],.2)
    previous=out.copy()
    result['fresh_trials'].append(row)

grid=np.linspace(.001,.999,501); d=grid*(1-grid)
res=0.
for a,b in [(.25,.4),(.5,.5),(1.,.6)]:
    for s in [-1,1]:
        q=grid+s*d
        direct=a*(grid-(1-s)/2)*(1+s*(1-2*grid))+(grid+(2*b-1)*d-q)
        expected=d*((2*a-1)*s+2*b-1)
        res=max(res,float(np.max(abs(direct-expected))))
assert res<1e-12
result['collision_generator_residual']=res
for eps in [.01,.1,1.,10.]:
    sol=thermal_solution(eps,101)
    second=thermal_solution(eps,151)
    grid=np.linspace(-1,1,1001)
    agreement=float(np.max(abs(sol.sol(grid)-second.sol(grid))))
    assert agreement<1e-7
    result['thermal_cases'].append({'epsilon_K_over_kBT':eps,'diffusion_over_gain':1/eps,
        'conditional_upper_probabilities_at_p_0_2':sol.sol(-.6)[:2].tolist(),
        'fair_initial_sign_upper_probability_at_p_0_2':float(sol.sol(-.6)[:2].mean()),
        'solver_max_residual':float(np.max(sol.rms_residuals)),
        'different_initial_mesh_agreement':agreement})
Path(__file__).with_name('reservoir_checks.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
