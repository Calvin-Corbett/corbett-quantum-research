import numpy as np
from scipy.integrate import quad
from scipy.special import erf, spherical_jn
from scipy.constants import G,hbar, atomic_mass
# dimensionless Gamma/lambda, Gaussian spectrum e^-u^2
for x in [0.01,0.1,1,2,10,100]:
    a=1-np.sqrt(np.pi)/x*erf(x/2)
    b=quad(lambda u: np.exp(-u*u)*(1-np.sinc(u*x/np.pi)),0,12,epsabs=1e-14)[0]*2/np.sqrt(np.pi)
    print('Gaussian',x,a,b,'ratio to heat bound',12*a/x**2)
# Gaussian heating from radial moment
print('Gaussian moment',quad(lambda u:u*u*np.exp(-u*u),0,12)[0],np.sqrt(np.pi)/4)
# uniform sphere: Gamma a hbar/(GM^2), and trace moment
for x in [.1,.25,1,2,3]:
    form=lambda u: 3*spherical_jn(1,u)/u if u else 1.
    n=2/np.pi*quad(lambda u:form(u)**2*(1-np.sinc(u*x/np.pi)),0,1000,limit=3000,epsabs=1e-10)[0]
    a=x*x/2-3*x**3/16+x**5/160 if x<=2 else 6/5-1/x
    print('sphere',x,a,n)
for R in [5e-12,5.4e-11,2.54e-10,4.5e-10,4.9e-10,1e-7]:
    print('specific heating',R,G*hbar/(4*np.sqrt(np.pi)*R**3))
for m,R,d in [(atomic_mass,4.9e-10,1e-7),(1e9*atomic_mass,1e-7,1e-7),(1e-17,1e-7,1e-7)]:
    gam=G*m*m/hbar*(1/(np.sqrt(np.pi)*R)-erf(d/(2*R))/d)
    H=G*hbar*m/(12*np.sqrt(np.pi)*R**3)
    bound=np.pi**2*hbar*hbar/(4*m*d*d*H)
    print('gaussian SI',m,R,d,gam,1/gam,H,bound,1/gam*0.98*np.log(99)/4)
M=1e-14; rho=2200.; a=(3*M/(4*np.pi*rho))**(1/3); d=250e-9; x=d/a
H=G*hbar*M/(2*a**3); gam=G*M*M/(hbar*a)*(x*x/2-3*x**3/16+x**5/160)
print('sphere SI',M,a,d,H,gam,1/gam,np.pi**2*hbar*hbar/(4*M*d*d*H),.98*np.log(99)/(4*gam))
# threshold first passage exact integral and simulation via log odds, Gamma=1
for e in [.1,.01,.001]:
    exact=(1-2*e)*np.log((1-e)/e)/4
    n=quad(lambda p:(p-e)/(4*p*p*(1-p)**2),e,.5)[0]
    print('threshold',e,exact,n)
rng=np.random.default_rng(20261211)
for dt in [.002,.0005]:
    N=60000; x=np.zeros(N); times=np.zeros(N); active=np.arange(N); L=np.log(99.)
    while len(active):
        y=x[active]; y+=4*np.tanh(y/2)*dt+np.sqrt(8*dt)*rng.standard_normal(len(active)); x[active]=y; times[active]+=dt; active=active[np.abs(y)<L]
    print('MC epsilon .01',dt,N,times.mean(),times.std(ddof=1)/np.sqrt(N),np.mean(x>0))
