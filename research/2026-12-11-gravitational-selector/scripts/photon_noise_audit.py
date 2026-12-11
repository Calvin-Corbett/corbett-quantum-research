"""Sequential coherent optical bus: independent Fock-space check.
Requires NumPy and SciPy. All calculations are toy-model predictions.
"""
import numpy as np
from scipy.special import gammaln

z1=np.array([1,1,-1,-1]); z2=np.array([1,-1,1,-1]); parity=z1*z2
rng=np.random.default_rng(20261211)
N=64; n=np.arange(N)
def coh(a):
    if a==0:
        v=np.zeros(N); v[0]=1; return v
    return np.exp(-a*a/2 + n*np.log(abs(a))-.5*gammaln(n+1))*np.sign(a)**n

def analytic(D,T,eta,c):
    # Discarded field before node 2, collected bus, uncollected output.
    dpre=D*(1-T); dpost=D*T*(1-eta); dacc=D*T*eta
    samez=z1[:,None]==z1[None,:]; samep=parity[:,None]==parity[None,:]
    a=np.where(samez,1,np.exp(-dpre)); b=np.where(samep,1,np.exp(-dpost)); e=np.where(samep,1,np.exp(-dacc)); s=np.where(samep,1,1-c)
    return a*b*e*s/4,a*b*s/4

err=0; normerr=0
for k in range(300):
    D=rng.uniform(0,12); T,eta,c=rng.random(3); a=np.sqrt(D/2)
    lost1=np.array([coh(a*np.sqrt(1-T)*z) for z in z1]); lost2=np.array([coh(a*np.sqrt(T*(1-eta))*p) for p in parity]); acc=np.array([coh(a*np.sqrt(T*eta)*p) for p in parity])
    base=(lost1@lost1.T)*(lost2@lost2.T)*np.where(parity[:,None]==parity[None,:],1,1-c)/4
    raw=base*(acc@acc.T)
    corrected=np.zeros((4,4))
    for m in n:
        u=parity**m; b=acc[:,m]*u
        corrected+=base*np.outer(b,b)
    r,e=analytic(D,T,eta,c)
    err=max(err,np.max(abs(raw-r)),np.max(abs(corrected-e)))
    normerr=max(normerr,abs(np.trace(raw)-1),abs(np.trace(corrected)-1))
    assert np.min(np.linalg.eigvalsh(corrected))>-1e-12
    # BPSK nulling receiver: split equally, null opposite hypotheses.
    aacc=a*np.sqrt(T*eta); bright=np.sqrt(2)*aacc
    p_click=1-coh(bright)[0]**2
    assert abs(p_click+np.expm1(-D*T*eta))<1e-13
assert err<1e-12 and normerr<1e-12
print('300 tests; maximum matrix error',err,'normalization error',normerr)
for c in [0,.01,.1,.5,1]:
    D,T,eta=3,.9,.95
    r,e=analytic(D,T,eta,c)
    print('c, raw C1,C2,B, corrected C1,C2,B',c,*(4*r[i,j] for i,j in [(0,2),(0,1),(0,3)]),*(4*e[i,j] for i,j in [(0,2),(0,1),(0,3)]))
# Gaussian common/differential noise vs common discrete parity kicks.
v=.5
for rho in [-1,0,1]:
    print('Gaussian rho, B+, B-',rho,v**(2*(1+rho)),v**(2*(1-rho)))
print('Common parity kick: B+=B-=1 at local V=.5')
