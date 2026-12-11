"""Adversarial audit: compact mass-value jumps, dimensionless point-mass rates.
All rates normalized by G M^2/(hbar ell). Independent Gauss and Sobol integration.
"""
import numpy as np
from scipy.special import roots_legendre
from scipy.integrate import quad
from scipy.stats import qmc
G=6.67430e-11; H=1.054571817e-34
A=32*np.pi/25; c=15/(8*np.pi); D=np.pi**2/4

def deco(z):
    z=np.minimum(np.abs(z),2.)
    return 1-((1-z/2)*np.cos(np.pi*z/2)+np.sin(np.pi*z/2)/np.pi)

def excl(z):
    z=np.minimum(np.abs(z),2.)
    return z/2-np.sin(np.pi*z)/(2*np.pi)

def old(x):
    if x>=2: return 48/35-1/x
    return 4*x*x/5-3*x**3/8+x**5/40-9*x**7/8960

def gauss(x,ratio,n=50):
    # u=ell/s; y in units s; half of union about point A, mirrored.
    z,w=roots_legendre(n); z=(z+1)/2; w=w/2
    ans=np.zeros(2)
    # split u when separation reaches 1 or 2
    ue=sorted(set([0.,1.,min(1.,1/x),min(1.,2/x)]))
    for ua,ub in zip(ue[:-1],ue[1:]):
        for u,wu in zip(ua+(ub-ua)*z,(ub-ua)*w):
            d=x*u
            re=sorted(set([0.,1.,min(1.,abs(1-d)),min(1.,d/2)]))
            for ra,rb in zip(re[:-1],re[1:]):
                r=ra+(rb-ra)*z; wr=(rb-ra)*w
                top=np.minimum(1.,d/(2*r))
                cross=np.clip((r*r+d*d-1)/(2*r*d),-1,top)
                for lo,hi in [(-np.ones_like(r),cross),(cross,top)]:
                    mu=lo[:,None]+(hi-lo)[:,None]*z
                    wm=(hi-lo)[:,None]*w
                    ha=1-r*r; hb=np.maximum(0,1-r[:,None]**2-d*d+2*r[:,None]*d*mu)
                    val=ratio*np.maximum(0,ha[:,None]-hb)
                    weight=wu*4*np.pi*(wr*r*r)[:,None]*wm
                    ans += [np.sum(weight*deco(val)),np.sum(weight*excl(val))]
    return ans*A*c*c/(D*ratio**2)

def sobol(x,ratio,p=20):
    u,r,mu=qmc.Sobol(3,scramble=True,seed=20261211).random_base2(p).T
    r=r**(1/3); mu=2*mu-1; d=x*u
    a=1-r*r; b=np.maximum(0,1-r*r-d*d+2*r*d*mu)
    val=ratio*np.abs(a-b); sel=r*mu<=d/2
    return 8*np.pi/3*A*c*c/(D*ratio**2)*np.array([np.mean(sel*deco(val)),np.mean(sel*excl(val))])

if __name__=='__main__':
    print('x M/m* old_gamma repaired_gamma exact_hazard sobol_gamma sobol_hazard')
    for x,r in [(0.1,1),(.5,1),(1,1),(2,1),(4,1),(1,.01),(1,.1),(1,10),(1,100)]:
        v=gauss(x,r); v2=sobol(x,r); print(x,r,old(x),*v,*v2)
        assert v[0]<=old(x)+1e-8 and v[1]<=v[0]+1e-8
        assert np.max(abs(v-v2))<2e-4
    # exact overlap, exclusive probability and Fisher/heat checks
    f=lambda t: np.cos(np.pi*t/2) if abs(t)<1 else 0.
    for z in [.01,.25,1.,1.5,2.]:
        overlap=quad(lambda t:f(t)*f(t-z),-1,1,points=[max(-1,z-1)])[0]
        q=quad(lambda t:f(t)**2,-1,min(1,z-1))[0]
        assert abs(1-overlap-deco(z))<1e-10 and abs(q-excl(z))<1e-10
    print('profile gradient integral',quad(lambda t:(np.pi/2*np.sin(np.pi*t/2))**2,-1,1)[0])
    # heat-normalized example and experimental upper bound (smooth LISA mass)
    ell=5e-6; M=4*np.pi/3*(.5e-6)**3*2200; rate=G*M*M/(H*ell)
    g,h=gauss(1,1); print('point benchmark: rate unit',rate,'visibility 10s',np.exp(-10*g*rate),'mean exact time',1/(h*rate))
    heat=2.4*G*H/ell**3
    print('specific heating',heat,'1.4 solar mass power',heat*1.4*1.98847e30)
    # continuum mass bound: S_a_rel <= 8*4pi G hbar rho/M for two identical masses
    print('LISA conservative smooth continuum acceleration ASD upper',np.sqrt(8*4*np.pi*G*H*19800/1.93))
    # Compact-core lower bound for disjoint extended spheres (d >= 2R+4ell).
    mstar=M; R=50e-6; rho=2200; core=4*np.pi/3*(R-2*ell)**3
    bmax=c*mstar/ell**3
    assert rho/bmax>=2
    lower=2*core*A*G/H*c*c*mstar*mstar/D*(1-1/16)/(4*ell**4)
    print('50um radius disjoint sphere hazard lower',lower,'mean upper',1/lower)
    cap=A*c*c/D*(4*np.pi/3+np.pi/2-np.pi/48)
    print('large-M limit x=1 in G mstar^2/(H ell)',cap)
    print('max decay 170kDa (per sec)',48/35*G*(170000*1.66053906660e-27)**2/(H*ell))
    print('energy injection 1.16 tonne year eV',heat*1160*365.25*86400/1.602176634e-19)
    print('all tests passed')
