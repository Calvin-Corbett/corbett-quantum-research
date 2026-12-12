"""Two weak probes. All circuits and trials here are synthetic."""
from itertools import product
import sys

import numpy as np
import scipy
from scipy.optimize import linprog, brentq
from scipy.sparse import lil_matrix
import mpmath as mp

if not __debug__:
    raise RuntimeError("Assertions required")
seed = 20261211
rng = np.random.default_rng(seed)
h = 25/27
x0, z0 = (1-h*h)/(1+h*h), 2*h/(1+h*h)
signs = (-1, 1)
I = np.eye(2)
X, Y, Z = I[::-1], np.array([[0,-1j],[1j,0]]), np.diag([1,-1])
P = np.stack([X,Y,Z])
H = np.array([[1,1],[1,-1]])/np.sqrt(2)
u = lambda k: np.sqrt(1-k*k)


def close(a,b,tol=4e-12):
    gap = np.max(np.abs(np.subtract(a,b)))
    assert gap < tol, (gap,a,b)


def gate(state, matrix, slot):
    return np.moveaxis(np.tensordot(matrix,state,axes=(1,slot)),0,slot)


def controlled(state, matrices, slot, control=0):
    out = np.moveaxis(state, control, 0).copy()
    for j in (0,1):
        out[j] = gate(out[j],matrices[j],slot-(slot>control))
    return np.moveaxis(out,0,control)


def rotations(k):
    a,b = np.sqrt((1+k)/2),np.sqrt((1-k)/2)
    return [np.array([[a,-b],[b,a]]),np.array([[b,-a],[a,b]])]


def write(ks):
    # Signal, marker, two independent probe blanks, backup blank.
    state = np.zeros((2,)*5,complex)
    state[0,0,0,0,0] = state[1,1,0,0,0] = 1/np.sqrt(2)
    for i in (0,1):
        state = controlled(state,rotations(ks[i]),2+i)
    close(np.linalg.norm(state),1)
    return state


def echo(state,ks,i):
    return controlled(state,[a.T for a in rotations(ks[i])],i+2)


def observe(state,mats):
    v = state
    for slot,A in mats.items():
        v = gate(v,A,slot)
    return np.vdot(state,v).real


def circuit(ks):
    state = write(ks)
    k1,k2 = ks
    close(observe(state,{2:Z,3:Z}),k1*k2)
    close(observe(state,{0:X,1:X}),u(k1)*u(k2))
    for i in [0,1]:
        j = 1-i
        # Compare exact undo, remote phase erasure, destruction of a copy,
        # and partial or complete reversal in the presence of a backup.
        inv = echo(state,ks,i)
        phase = controlled(gate(state,H,i+2),[I,Z],0,control=i+2)
        copied = controlled(state,[I,X],4,control=i+2)
        partial = echo(copied,ks,i)
        restored = echo(controlled(copied,[I,X],4,control=i+2),ks,i)
        close(inv,restored)
        close(np.take(inv,1,axis=i+2),0)
        for arm,expected in [(inv,u(ks[j])),(phase,u(ks[j])),
                             (copied,u(k1)*u(k2)),(partial,u(ks[j])*u(ks[i])**2)]:
            close(observe(arm,{0:X,1:X}),expected)
            close(observe(arm,{0:Z,2+j:Z}),ks[j])
        for bit in (0,1):
            q = np.take(phase,bit,axis=i+2)
            p = (1+(-1)**bit*u(ks[i]))/2
            close(np.linalg.norm(q)**2,p)
            if p > 1e-10:
                close(abs(np.vdot(q/np.sqrt(p),np.take(inv,0,axis=i+2))),1)
    n = rng.normal(size=3)
    n /= np.linalg.norm(n)
    N = np.einsum("i,ijk->jk",n,P)
    eig,vec = np.linalg.eigh(N)
    measured = gate(gate(state,H,1),vec.conj().T,0)
    for si,ri,ai,bi in product([0,1],repeat=4):
        s,r,a,b = eig[si],(-1)**ri,(-1)**ai,(-1)**bi
        p = (1+k1*k2*a*b+s*n[2]*(k1*a+k2*b)+s*r*n[0]*u(k1)*u(k2))/16
        close(np.linalg.norm(measured[si,ri,ai,bi])**2,p)


def random_trials(ks,N=240000):
    # No outcomes are sampled before the independent delayed coin.
    state = write(ks)
    erased = rng.integers(0,2,N)
    basis = rng.integers(0,2,N)
    draws = rng.random(N)
    print("strengths",ks,"trials",N,"both kept XX %.9f"%(u(ks[0])*u(ks[1])))
    for i in (0,1):
        j = 1-i
        trial = echo(state,ks,i)
        for setting in (0,1):
            choose = (erased==i)&(basis==setting)
            if setting:
                final = gate(gate(trial,H,0),H,1)
                compare = 1
                target = u(ks[j])
            else:
                final = trial
                compare = 2+j
                target = ks[j]
            probs = abs(final.ravel())**2
            close(probs.sum(),1)
            idx = np.searchsorted(np.cumsum(probs),draws[choose])
            bits = np.unravel_index(idx,trial.shape)
            assert not bits[2+i].any()
            val = (1-2*(bits[0]^bits[compare])).mean()
            err = np.sqrt((1-target**2)/len(idx))
            assert abs(val-target) < 6*err+1e-10
            print("  erased",i+1,"kept",j+1,"XX" if setting else "Z*W",
                  "n",len(idx),"estimate %.7f target %.7f SE %.7f"%(val,target,err))


# Frozen scalar model with a sharp X marker. n_y may be nonzero.
def bounds(k):
    d = (1-k*k)/2
    x = min(x0,d/np.hypot(h+k,d))
    L = (h+k)*np.sqrt(1-x*x)+d*x-1
    U = 2-np.hypot(k,1+d)
    return L,U


def opt(k,independent=False):
    L,U = bounds(k)
    ell = k if independent else min(k,max(h+k-1,(L+U)/2))
    return ell,max(0,L-ell,ell-U)


def axes(k):
    d = (1-k*k)/2
    x = min(x0,d/np.hypot(h+k,d))
    R = np.hypot(1+d,k)
    return np.array([[0,1],[1,0],[x,np.sqrt(1-x*x)],[(1+d)/R,k/R],
                     [x0,z0],[1/np.hypot(1,k),k/np.hypot(1,k)]])


def frozen(x,z):
    return np.sign(z)*np.minimum(h*abs(z),1-abs(x))


def analytic_check(k,independent):
    ell,target = opt(k,independent)
    d = (1-k*k)/2
    n = rng.normal(size=(1500,3))
    n /= np.linalg.norm(n,axis=1,keepdims=True)
    x,z = np.vstack([axes(k),n[:,[0,2]]]).T
    f0 = frozen(x,z)
    lower = np.maximum(0,k*abs(z)+d*abs(x)+ell-1)
    upper = np.minimum(1-u(k)*abs(x),1-d*abs(x)-abs(ell-k*abs(z)))
    assert (lower<=upper+1e-12).all()
    f = np.sign(z)*np.clip(abs(f0),lower,upper)
    close(np.max(abs(f-f0)),target)
    close(f[0],h)
    # Sample the same prior before the erasure and before choosing n.
    # Build the extremal binary couplings for each retained record cell.
    for mode in ("both","one","two"):
        cells = []
        for a,b,r in product(signs,repeat=3):
            if mode=="both":
                p = (1+k*k*a*b)/8
                A = ell*(a+b)/(1+k*k*a*b)
                B = (k*(a+b)*z+2*d*r*x)/(1+k*k*a*b)
            else:
                if b<0:
                    continue
                p,A,B = .25,ell*a,k*a*z+u(k)*r*x
            cells.append((p,A,B,r))
        low = sum(p*(abs(A+B)-1) for p,A,B,r in cells)
        high = sum(p*(1-abs(A-B)) for p,A,B,r in cells)
        assert min(np.min(f-low),np.min(high-f))>=-1e-12
        frac = np.divide(f-low,high-low,out=np.zeros_like(f),where=high-low>1e-13)
        frac = np.clip(frac,0,1)
        moments = np.zeros((4,len(f)))
        for p,A,B,r in cells:
            J = (1-frac)*(abs(A+B)-1)+frac*(1-abs(A-B))
            for e,s in product(signs,repeat=2):
                t = p*(1+e*A+s*B+e*s*J)/4
                assert t.min() > -1e-12
                moments += np.array([1,e*s,r*s,e*r])[:,None]*t
        close(moments[0],1)
        close(moments[1],f)
        close(moments[2],x*(2*d if mode=="both" else u(k)))
        close(moments[3],0)


def minimax_lp(k,independent,keep_both=True):
    # A full prior plus a free E-resolved distribution per setting and branch.
    # No functional form, swap symmetry or outcome symmetry for the late tables.
    e,a,b,r = np.array(list(product(signs,repeat=4))).T
    E,A,B,R,S = np.array(list(product(signs,repeat=5))).T
    tasks = [(mode,x,z) for mode in range(3 if keep_both else 2) for x,z in np.vstack((axes(k),axes(k)[1:]*[-1,1]))]
    width = 16+32*len(tasks)+1
    eq = []
    ub = []
    def row():
        return np.zeros(width)
    def early(c,y):
        v = row()
        v[:16] = c
        eq.append((v,y))
    early(1,1)
    early(e,0)
    if independent:
        early(e*a,k)
        early(e*b,k)
        early(e*a*b,0)
        early(a*b,k*k)
    for t,(mode,x,z) in enumerate(tasks):
        segment = slice(16+32*t,16+32*(t+1))
        def late(c,y):
            v = row()
            v[segment] = c
            eq.append((v,y))
        # Couple to the same prior. The unused sign is unconstrained in the
        # visible probabilities and may always be summed out.
        for i in range(16):
            v = row()
            v[16+32*t+2*i:16+32*t+2*i+2] = 1
            v[i] = -1
            eq.append((v,0))
        if mode==2:
            for j,l,p,q in product(signs,repeat=4):
                late((A==j)&(B==l)&(R==p)&(S==q),
                     (1+k*k*j*l+q*z*k*(j+l)+p*q*x*(1-k*k))/16)
        else:
            W = A if mode==0 else B
            for j,p,q in product(signs,repeat=3):
                late((W==j)&(R==p)&(S==q),(1+q*z*k*j+p*q*x*u(k))/8)
        if z==1:
            late(E*S,h)
        for sgn in signs:
            v = row()
            v[segment] = sgn*E*S
            v[-1] = -1
            ub.append((v,sgn*frozen(x,z)))
    def split(rows):
        rows,values = zip(*rows)
        return lil_matrix(np.stack(rows)).tocsr(),values
    c = row()
    c[-1] = 1
    res = linprog(c,*split(ub),*split(eq),method="highs", options={'presolve':False,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    assert res.success,(k,independent, res.message)
    assert np.min(res.x) >= -1e-9
    assert np.max(abs(res.eqlin.residual)) < 1e-9
    assert np.min(res.ineqlin.residual) >= -1e-9
    return res.fun


print("python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__,
      "mpmath",mp.__version__,"seed",seed)
for ks in [(0.,0.),(1.,1.),(.7,.7),(.1,.6),(.4,.9)]+list(rng.random((96,2))):
    circuit(ks)
print("101 exact-state numerical checks: echo, complementary read, copy, partial and full reversal")
for ks in [(.1,.6),(.7,.7),(.4,.9)]:
    random_trials(ks)
mp.mp.dps = 60
hh = mp.mpf(25)/27
xx,zz = (1-hh**2)/(1+hh**2),2*hh/(1+hh**2)
left = lambda k:(hh+k)*zz+(1-k*k)*xx/2-1
right = lambda k:2-mp.sqrt(k*k+((3-k*k)/2)**2)
ki = mp.findroot(lambda k:k-right(k),(.5,.6))
kc = mp.findroot(lambda k:left(k)-right(k),(.6,.7))
print("product threshold",mp.nstr(ki,30),"general threshold",mp.nstr(kc,30))
close(float(ki),brentq(lambda k:k-bounds(k)[1],.5,.6))
close(float(kc),brentq(lambda k:bounds(k)[0]-bounds(k)[1],.6,.7))
print("k L U min_error_free min_error_product")
grid = [0.,.05,.1,.4,.5,float(ki),.55,.6,float(kc),.61,.65,.7,.75,.8,.9,h]
worst = 0
for k in grid:
    vals = []
    for indep in (False,True):
        analytic_check(k,indep)
        value = minimax_lp(k,indep)
        worst = max(worst,abs(value-opt(k,indep)[1]))
        vals.append(value)
    print(" ".join("%.10f"%v for v in (k,*bounds(k),*vals)))
for k in rng.uniform(0,h,24):
    for indep in (False,True):
        analytic_check(k,indep)
        worst = max(worst,abs(minimax_lp(k,indep)-opt(k,indep)[1]))
assert worst<1e-8
print("80 LP comparisons maximum error",worst)
for k in [.4,.6,.7,.75,.8]:
    free,prod = [minimax_lp(k,flag,False) for flag in (False,True)]
    print("erase-only k",k,"minimum errors free, product",free,prod)
    if k<=.75:
        close(prod,0,1e-8)
    else:
        assert free>.001
def asymmetric_product(k1,k2):
    # Independent conditional errors with equal path and event gains per probe.
    # The same f0 must fit all three menus here. Test the sharp locations.
    K,M,d = max(k1,k2),(k1+k2)/2,u(k1)*u(k2)/2
    expected = max(0,K+np.hypot(1,K)-2,M+np.hypot(1+d,M)-2)
    theta = np.linspace(0,np.pi/2,2001)
    theta = np.r_[theta,np.arctan2(1,K),np.arctan2(1+d,M)]
    x,z = np.sin(theta),np.cos(theta)
    f = frozen(x,z)
    err = 0.
    for v,w in [(k1,k2),(k1,0),(0,k2)]:
        lower = np.zeros_like(x)
        upper = lower.copy()
        for a,b,r in product(signs,repeat=3):
            p = (1+v*w*a*b)/8
            A = (v*a+w*b)/(1+v*w*a*b)
            B = ((v*a+w*b)*z+u(v)*u(w)*r*x)/(1+v*w*a*b)
            lower += p*(abs(A+B)-1)
            upper += p*(1-abs(A-B))
        err = max(err,max(lower-f),max(f-upper))
    close(err,expected)
    return expected


for ks in [(.1,.6),(.7,.7),(.4,.9)]:
    print("fixed gains",ks,"max frozen interval deficit",asymmetric_product(*ks))
for ks in rng.uniform(0,h,(200,2)):
    asymmetric_product(*ks)
print("203 fixed-gain designs checked")
print("all checks passed")
