"""Verification of known coupled-bath and moment-obstruction mechanisms.
No laboratory data; no claim of novelty. Python 3, NumPy, SciPy.
"""
import json, math
from fractions import Fraction as F
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

out={}
# 1. Closed harmonic bath: all masses one, omega=1, k_B T=1/2.
nu=np.array([0.7,1.4,2.1]); couplings=np.array([0.2,0.35,0.15])
N=len(nu)+1
K=np.zeros((N,N)); K[0,0]=1+sum(couplings**2/nu**2)
K[1:,1:]=np.diag(nu**2); K[0,1:]=-couplings; K[1:,0]=-couplings
G=np.block([[K,np.zeros((N,N))],[np.zeros((N,N)),np.eye(N)]])
J=np.block([[np.zeros((N,N)),np.eye(N)],[-np.eye(N),np.zeros((N,N))]])
L=J@G; Sigma=0.5*np.linalg.inv(G)
assert np.min(np.linalg.eigvalsh(G))>0
assert abs(Sigma[0,0]-0.5)<1e-12
stationarity=np.max(np.abs(L@Sigma+Sigma@L.T))
errs=[float(np.max(np.abs(expm(L*t)@Sigma@expm(L*t).T-Sigma))) for t in [0.1,1,2*np.pi,20]]
# Force covariance from actual coupled equilibrium, not freshly injected kicks.
def force_row(t):
    row=np.zeros(2*N)
    row[0]=-np.sum(couplings**2/nu**2*np.cos(nu*t))
    row[1:N]=couplings*np.cos(nu*t)
    row[N+1:]=couplings/nu*np.sin(nu*t)
    return row
fdr=max(abs(force_row(t)@Sigma@force_row(s)-0.5*np.sum(couplings**2/nu**2*np.cos(nu*(t-s)))) for t,s in [(0,0),(1,.2),(5,3),(10,1)])
assert max(errs+[stationarity,fdr])<1e-11
out['closed_bath']={'position_variance':float(Sigma[0,0]),'max_stationarity_residual':float(stationarity),'max_time_covariance_residual':max(errs),'max_force_covariance_residual':float(fdr)}

# 2. Exact polynomial witness, independently from quadrature moments.
# W1 radial formal moments m_k = (2k+1) k!, but no Wigner
# probability interpretation is assumed in the physical inequality.
m=[F((2*k+1)*math.factorial(k)) for k in range(5)]
poly=[F(676),F(-624),F(196),F(-24),F(1)]
witness=sum(a*b for a,b in zip(m,poly)); assert witness==-28
qmom=[F(math.factorial(2*k+2),2**(2*k+1)*math.factorial(k+1)) for k in range(5)]
angleavg=[F(math.comb(2*k,k),4**k) for k in range(5)]
assert [qmom[k]/angleavg[k] for k in range(5)]==m
integral_err=max(abs(quad(lambda x,k=k:x**(2*k)*2*x*x*np.exp(-x*x)/np.sqrt(np.pi),-np.inf,np.inf,epsabs=1e-10)[0]-float(qmom[k])) for k in range(5))
# Operator-based independent check, basis sufficiently above max reachable level.
a=np.zeros((20,20),complex)
for n in range(1,20): a[n-1,n]=np.sqrt(n)
xhat=(a+a.T.conj())/np.sqrt(2); phat=(a-a.T.conj())/(1j*np.sqrt(2))
operator_err=0.; angles=np.arange(5)*np.pi/5
for theta in angles:
    qhat=xhat*np.cos(theta)+phat*np.sin(theta)
    for k in range(5): operator_err=max(operator_err,abs(np.linalg.matrix_power(qhat,2*k)[1,1]-float(qmom[k])))
# Pointwise finite-angle identity: no rotation-invariant classical law assumed.
rng=np.random.default_rng(20260906); points=rng.normal(size=(200,2)); identity_err=0.
for x,p in points:
    z=x*np.cos(angles)+p*np.sin(angles)
    s=x*x+p*p
    for k in range(1,5):
        recon=np.mean(z**(2*k))/float(angleavg[k])
        identity_err=max(identity_err,abs(recon-s**k)/(1+abs(s**k)))
# Deliberately use four angles: eighth-order identity must fail somewhere.
z=np.cos(np.arange(4)*np.pi/4)
four_angle_error=abs(np.mean(z**8)/float(angleavg[4])-1)
assert four_angle_error>0.01
assert integral_err<1e-9 and operator_err<1e-10 and identity_err<1e-12
# Ground state is a positive phase-space control; no negative witness.
m0=[F(math.factorial(k)) for k in range(5)]
ground=sum(a*b for a,b in zip(m0,poly)); assert ground==324
# Fixed witness for eta|1><1|+(1-eta)|0><0|; threshold only sufficient.
threshold=F(81,88)
assert ground*(1-threshold)+witness*threshold==0
out['finite_angle_witness']={'radial_moments':list(map(int,m)),'quadrature_even_moments':list(map(str,qmom)),'first_excited_value':int(witness),'ground_control_value':int(ground),'fixed_witness_mixture_threshold':str(threshold),'quadrature_integral_error':float(integral_err),'operator_moment_error':float(operator_err),'five_angle_identity_relative_error':float(identity_err),'four_angle_negative_control_error':float(four_angle_error)}

# 3. Coarse projection can create noncommutativity and change second moments.
u=np.array([1.,-1.,0.])/np.sqrt(2); v=np.array([1.,1.,-2.])/np.sqrt(6)
B=np.column_stack([u,v]); Dx=np.diag([1.,-1.,0.]); Dp=np.diag([1.,1.,-2.])
X=B.T@Dx@B; P=B.T@Dp@B
C=X@P-P@X; defect=B.T@Dx@Dx@B-X@X
assert np.max(np.abs(Dx@Dp-Dp@Dx))==0
assert np.allclose(C,[[0,-2/np.sqrt(3)],[2/np.sqrt(3),0]])
assert np.allclose(defect,[[2/3,0],[0,0]])
assert np.allclose(X,[[0,1/np.sqrt(3)],[1/np.sqrt(3),0]])
out['compression']={'commutator':C.tolist(),'second_moment_defect':defect.tolist(),'compressed_X':X.tolist(),'compressed_P':P.tolist()}

# 4. CDF detector escape. F1'=rho1, F0'=rho0. An inverse CDF
# driven by uniform U exactly supplies either declared marginal.
from scipy.special import erf
from scipy.optimize import brentq
def F0(x): return (1+erf(x))/2
def F1(x): return (1+erf(x))/2-x*np.exp(-x*x)/np.sqrt(np.pi)
quantile_err=0.
for target in (F0,F1):
    for u in [.001,.01,.1,.3,.7,.9,.99,.999]:
        x=brentq(lambda z:target(z)-u,-10,10,xtol=1e-13)
        quantile_err=max(quantile_err,abs(target(x)-u))
assert quantile_err<1e-12
out['cdf_lookup_escape']={'max_inversion_residual':float(quantile_err),'scope':'target marginal supplied, not derived; single-time sampling only'}
out['status']='all verification checks passed; known mechanisms, not new physics'
print(json.dumps(out,indent=2))
