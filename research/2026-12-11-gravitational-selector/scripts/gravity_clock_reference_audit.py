"""Clock-record audit: finite energy ladders, invariant discrimination, and weak gravity.
Run with Python 3, numpy, scipy. No physical collapse is assumed.
"""
import numpy as np
from scipy.optimize import linprog
from scipy.constants import G, c, h, hbar, Julian_year


def twirl(rho, energy):
    return rho * (energy[:, None] == energy[None, :])


def trace_norm(a):
    return np.abs(np.linalg.eigvalsh(a)).sum()


def states(ref, phi):
    dim = len(ref)
    energies = np.r_[np.arange(dim), 1+np.arange(dim)]
    rhos = [twirl(np.kron(np.outer(v, v.conj()), ref), energies)
            for v in [np.array([1, 1])/np.sqrt(2),
                      np.array([1, np.exp(-1j*phi)])/np.sqrt(2)]]
    return rhos, energies


def helstrom(ref, phi):
    (a,b), _ = states(ref,phi)
    return .5 + .25*trace_norm(a-b)


def usd_pure(refvec, phi):
    # Build reciprocal-vector optimal equal-prior POVM separately in each
    # total-energy sector. The end sectors contain indistinguishable states.
    ref = np.outer(refvec,refvec.conj())
    (a,b), en = states(ref,phi)
    succ = err = 0.
    for e in np.unique(en):
        ix = np.flatnonzero(en == e)
        if len(ix) != 2: continue
        A=a[np.ix_(ix,ix)]; B=b[np.ix_(ix,ix)]
        w = np.trace(A).real
        if w < 1e-14: continue
        _,u = np.linalg.eigh(A); _,v = np.linalg.eigh(B)
        overlap=abs(np.vdot(u[:,1],v[:,1]))
        if 1-overlap < 1e-12: continue
        E0=np.outer(v[:,0],v[:,0].conj())/(1+overlap)
        E1=np.outer(u[:,0],u[:,0].conj())/(1+overlap)
        assert np.linalg.eigvalsh(np.eye(2)-E0-E1).min() > -1e-12
        succ+=.5*np.trace(E0@A+E1@B).real
        err+=.5*np.trace(E0@B+E1@A).real
    return succ,err


def usd_formula(p,phi):
    a,b=p[1:],p[:-1]
    return .5*np.sum(a+b-abs(a+b*np.exp(1j*phi)))


def lp_max_usd(N,mean_cap=None):
    # max sum x_n, x_n <= p_n and x_n <= p_(n-1), sum p_n=1.
    n=N+1; a=[]; b=[]
    for j in range(N):
        for k in [j,j+1]:
            row=np.zeros(n+N);row[n+j]=1;row[k]=-1;a.append(row);b.append(0)
    if mean_cap is not None:
        a.append(np.r_[np.arange(n),np.zeros(N)]);b.append(mean_cap)
    return -linprog(np.r_[np.zeros(n),-np.ones(N)], A_ub=np.array(a),b_ub=b,
        A_eq=[np.r_[np.ones(n),np.zeros(N)]],b_eq=[1],bounds=(0,None),method='highs').fun


def main():
    rng=np.random.default_rng(2189); errors=np.zeros(4)
    for _ in range(200):
        n=int(rng.integers(2,25)); p=rng.dirichlet(np.ones(n));phi=rng.uniform(0,2*np.pi)
        v=np.sqrt(p)*np.exp(1j*rng.uniform(0,2*np.pi,n)); r=np.outer(v,v.conj())
        prob=helstrom(r,phi)
        exact=.5+.5*abs(np.sin(phi/2))*np.sum(np.sqrt(p[1:]*p[:-1]))
        usd,err=usd_pure(v,phi)
        errors=np.maximum(errors,[abs(prob-exact),abs(usd-usd_formula(p,phi)),abs(err),max(0,1/(2*np.dot(p,np.arange(n))+1)-(1-usd))])
        # Directly test general reference asymmetry bound with mixed states.
        z=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));s=z@z.conj().T;s/=np.trace(s)
        phase=np.exp(-1j*np.arange(n)*phi)
        assert helstrom(s,phi) <= .5+.25*trace_norm(s-s*phase[:,None]*phase.conj()[None,:])+1e-12
        assert abs(helstrom(np.diag(np.diag(s)),phi)-.5)<1e-12
    print('max errors, 200 random trials [Helstrom, USD, wrong conclusive result, energy-bound violation]:',errors)
    print('N | uniform minimum-error success | optimal minimum-error success | uniform USD | LP max USD')
    for N in [0,1,2,4,9,19,99]:
        v=np.ones(N+1)/np.sqrt(N+1); r=np.outer(v,v)
        sine=np.sin(np.pi*(np.arange(N+1)+1)/(N+2));sine/=np.linalg.norm(sine)
        assert abs(helstrom(np.outer(sine,sine),np.pi)-(.5+.5*np.cos(np.pi/(N+2))))<1e-12
        usd,err=usd_pure(v,np.pi)
        opt=lp_max_usd(N) if N else 0.
        print(N, helstrom(r,np.pi),helstrom(np.outer(sine,sine),np.pi),usd,opt)
    for E in [.1,.5,1,2.3,4.5,10,49.5]:
        pmax=lp_max_usd(100,E)
        assert 1-pmax+1e-10 >= 1/(2*E+1)
        print('mean excitation cap:', E,'best USD:',pmax,'energy bound:',1-1/(2*E+1))
    # Correlated stationary clock/reference pair: a counterexample to any
    # claim that *all* energy-invariant preparations are unreadable.
    H=np.diag([0,1,1,2]); HR=np.diag([0,0,1,1]);
    plus=np.array([0,1,1,0])/np.sqrt(2); minus=np.array([0,1,-1,0])/np.sqrt(2)
    P=np.outer(plus,plus); Q=np.outer(minus,minus)
    assert np.linalg.norm(H@P-P@H)<1e-12
    assert np.linalg.norm(H@Q-Q@H)<1e-12
    for phi in [0,.2,1,np.pi/2,np.pi]:
        v=np.exp(-1j*phi*np.diag(HR))*plus
        prob=np.vdot(v,Q@v).real
        assert abs(prob-np.sin(phi/2)**2)<1e-12
        print('correlated clock phase',phi,'minus result prob',prob,'total energy',np.vdot(v,H@v).real)
    # Same-density ensembles in the relative-clock subspace. An objective
    # rule activated only by pure-state record distinguishability is nonlinear.
    I=np.eye(2); Z=np.diag([1,-1]); p0=np.diag([1,0]);p1=np.diag([0,1]);
    xplus=np.array([1,1])/np.sqrt(2);xminus=np.array([1,-1])/np.sqrt(2)
    source=np.outer(xplus,xplus); Xminus=np.outer(xminus,xminus)
    U=np.kron(p0,I)+np.kron(p1,Z); E=[np.kron(I,np.outer(x,x)) for x in [xplus,xminus]]
    energy_basis=[np.array([1,0]),np.array([0,1])]; phase_basis=[xplus,xminus]
    print('same density difference',np.linalg.norm(sum(np.outer(x,x) for x in energy_basis)/2-sum(np.outer(x,x) for x in phase_basis)/2))
    for probability in [0,.25,.5,1]:
        outcomes=[]
        for basis,activate in [(energy_basis,False),(phase_basis,True)]:
            minusprob=0.
            for x in basis:
                rho=U@np.kron(source,np.outer(x,x))@U.conj().T
                if activate: rho=(1-probability)*rho+probability*sum(k@rho@k for k in E)
                rho=U.conj().T@rho@U
                minusprob+=.5*np.trace(np.kron(Xminus,I)@rho).real
            outcomes.append(minusprob)
        assert np.allclose(outcomes,[0,probability/2],atol=1e-12)
        print('record-trigger probability',probability,'echo minus probabilities',outcomes)
    f=429.228e12;M=1e-14;rA=10e-6;rB=10.25e-6
    redshift=G*M*abs(1/rA-1/rB)/c**2;omega=2*np.pi*f*redshift
    print('redshift',redshift,'phase rate rad/s',omega,'pi phase years',np.pi/omega/Julian_year)
    for T in [1,100,1000]:
        print('minimum gap for orthogonality J',np.pi*hbar/(redshift*T),'equiv kg',np.pi*hbar/(redshift*T*c*c))
        phi=omega*T
        print('t',T,'single ideal guessing advantage',.5*abs(np.sin(phi/2)), 'single ideal USD (stable formula)',2*np.sin(phi/4)**2)
    for target in [.9,.99,.999]:
        Ebar=h*f*target/(2*(1-target))
        print('target USD',target,'minimum mean ref energy J',Ebar,'in gap units',Ebar/(h*f))

if __name__=='__main__': main()
