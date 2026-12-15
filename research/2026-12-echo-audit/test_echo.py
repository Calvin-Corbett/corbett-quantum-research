"""Compare the draft's two trigger channels to ordinary random phases."""
import numpy as np
from itertools import product
from math import pi, erf, sqrt, exp, log, ceil

def rates(eta):
    a = eta/8
    d = (1-sqrt(pi)*erf(sqrt(a))/(2*sqrt(a)))/3
    return d, d*(1-exp(-eta/2))

# Two paths x three flag values (none, transition only, pair).
# Reflect the blank onto the forward amplitude vector. Inverse = same.
rng = np.random.default_rng(15122026)
peak = 0
for eta in [1, .8, .5, .1]:
    d, q = rates(eta)
    v = np.sqrt([1-d, d-q, q])
    w = np.array([1.,0.,0.])-v
    u = np.kron(np.eye(2), np.eye(3)-2*np.outer(w,w)/(w@w))
    assert np.allclose(u@u,np.eye(6))
    for first, p in [(True,d),(False,q)]:
        labels = np.array([0,1 if first else 0,1,0,2 if first else 0,2])
        masks = np.eye(3)[labels].T
        signs = np.array([[1,i,j] for i,j in product([-1,1],repeat=2)])[:,labels]
        for k in range(51):
            psi = rng.normal(size=6)+1j*rng.normal(size=6)
            if k==0:
                psi = np.array([1,0,0,1,0,0])
            psi = u@(psi/np.linalg.norm(psi))
            rho = np.outer(psi,psi.conj())
            projection = sum(rho*np.outer(m,m) for m in masks)
            noise = sum(rho*np.outer(s,s) for s in signs)/4
            peak = max(peak,np.max(abs(u@(projection-noise)@u)))
            assert np.allclose(np.diag(noise),np.diag(rho))
            if k==0:
                C = 2*(u@noise@u)[0,3].real
                assert abs(C-(1-p)**2)<1e-12
                print(f'eta={eta} first={first} p={p:.9f} C={C:.9f} phase_rms={sqrt(-2*log(C)):.6f} rad')
    gap = (1-q)**2-(1-d)**2
    print(f'gap={gap:.9f} half_gap={gap/2:.9f} trials_per_arm={ceil(8*log(80)/gap**2)}')
print('408 channel comparisons, max entry error',float(peak))
assert peak<1e-12

# Flip only the phase of the whole triggered sector. No path access.
for p in rates(1):
    r = (2-p)/(4*(1-p))
    assert 0 <= r <= 1
    # coherent inverse followed by a blank test
    blind = (1-r)+r*(1-2*p)**2
    projected_return = (1-p)**2+p*p
    assert abs(blind-(1-p)**2)<1e-14
    print(f'p={p:.9f} blind_flip={r:.9f} blind_C_and_return={blind:.9f} projected_return={projected_return:.9f} return_gap={p*p:.10f}')
    # loss of coherence with a uniformly random trigger phase
    assert abs((1+(1-2*p)**2)/2-projected_return)<1e-14
