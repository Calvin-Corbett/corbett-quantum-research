import numpy as np
from scipy.integrate import quad
from scipy.special import spherical_jn, erf
from scipy.optimize import brentq
import sympy as sp
G=6.67430e-11; hbar=1.054571817e-34
C=25/8; A=4*np.pi/C
r,z=sp.symbols('r z', real=True)
a=1-z*z; b=1-(z-r)**2
c=sp.expand(2*sp.pi*(15/(8*sp.pi))**2*sp.integrate(a*a*b/2-a**3/6,(z,r/2,1)))
print('autocorrelation',sp.factor(c), 'expanded',c)
cf=sp.lambdify(r,c,'numpy'); c0=float(c.subs(r,0))
# all rates in units GM^2/(hbar ell), energy in G hbar M/ell^3
lam=A*c0

def K(x): return A*quad(lambda u: cf(x*u),0,min(1,2/x) if x>0 else 1,epsabs=1e-12)[0]
def decay(x): return lam-K(x)
def exclusive_at_scale(x):
    if x<=0:return 0.
    if x>=2:return c0
    def integrand(t):
        fraction=(1+np.clip((t*t+x*x-1)/(2*t*x),-1,1))/2
        return 4*np.pi*t*t*(15/(8*np.pi)*(1-t*t))**2*fraction
    return quad(integrand,0,1,points=[abs(1-x)],epsabs=1e-12)[0]
def exact(x):return A*quad(lambda u:exclusive_at_scale(x*u),0,1,points=[min(1,1/x),min(1,2/x)] if x>0 else None,epsabs=1e-10)[0]
R=(1/(4*np.sqrt(np.pi)*2.4))**(1/3)
def dp(x):return 1/(np.sqrt(np.pi)*R)-erf(x/(2*R))/x
# independent direct Fourier test: spectral K(s) from integrating compact form factor
# use integration order identity for the point case: integrate scale via u, then k via z=k*s.
def ghat(z):return 15*spherical_jn(2,z)/z**2 if z else 1.
print('C numerical',quad(lambda z:z*ghat(z)**2,0,500,epsabs=1e-10,limit=500)[0])
print('lambda',lam,'heat-matched R/ell',R)
print('x, gamma, exact hazard, DP heat matched, ratio')
for x in [.1,.25,.5,1,2,4,10]:
    print(x,decay(x),exact(x),dp(x),decay(x)/dp(x))
# independent overlap via Fourier for a single scale
for x in [.5,1,2,3]:
    f=quad(lambda z:z*z*ghat(z)**2*np.sinc(z*x/np.pi)/(2*np.pi**2),0,500,limit=1000,epsabs=1e-10)[0]
    print('overlap check',x,f,cf(x) if x<2 else 0.)
# exact sphere rate via real-space pair-distance distribution for uniform sphere
# D between two random points radius a: density 3 D^2/a^3*(1-3D/(4a)+D^3/(16a^3))
def sphere_decay(x,a):
    def pd(t):return 3*t*t/a**3*(1-3*t/(4*a)+t**3/(16*a**3))
    def avg(t):return quad(lambda v:K(np.sqrt(x*x+t*t+2*x*t*v)), -1,1,epsabs=1e-9)[0]/2
    return quad(lambda t:pd(t)*(K(t)-avg(t)),0,2*a,epsabs=1e-8)[0]
def sphere_dp(x,a):
    def k(x):return erf(x/(2*R))/x if x else 1/(np.sqrt(np.pi)*R)
    def pd(t):return 3*t*t/a**3*(1-3*t/(4*a)+t**3/(16*a**3))
    return quad(lambda t:pd(t)*(k(t)-quad(lambda v:k(np.sqrt(x*x+t*t+2*x*t*v)),-1,1)[0]/2),0,2*a)[0]
ell=5e-6; radius=.5e-6; M=4*np.pi/3*radius**3*2200; factor=G*M*M/(hbar*ell)
print('sphere M',M,'rate unit',factor,'specific heating',2.4*G*hbar/ell**3)
for x in [1,2,4]:print('sphere',x,'gamma',factor*sphere_decay(x,radius/ell),'dp',factor*sphere_dp(x,radius/ell))
# disjoint-support lower bound for exact hazard (Cauchy-Schwarz)
x=4.; a=radius/ell
lower=A*3/(4*np.pi)*quad(lambda s:s/(s+a)**3,1,x/2-a)[0]*factor
print('sphere disjoint hazard lower',lower,'mean upper',1/lower)
