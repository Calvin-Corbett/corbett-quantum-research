"""Synthetic weak readout and coherent-choice control, no repository imports."""
import itertools
import math
import sys

import numpy as np
import scipy
import scipy.linalg
import sympy as sp
from scipy.optimize import linprog, brentq, minimize_scalar

if not __debug__:
    raise RuntimeError("Assertions required")

I = np.eye(2)
X = I[::-1]
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
sigma = np.stack((X,Y,Z))
x,z = np.eye(3)[[0,2]]
h = 25/27
signs = [-1,1]
rng = np.random.default_rng(20261211)


def close(a,b,tol=2e-12):
    err = np.max(np.abs(np.subtract(a,b)))
    assert err < tol, (err,a,b)


def effect(v):
    return (I+np.einsum("j,jab->ab",v,sigma))/2


def geometry(k,a,b):
    u = np.sqrt(1-k*k)
    m = u*a*x+b*z
    L,M = np.linalg.norm(h*z+m),np.linalg.norm(h*z-m)
    plus,minus = (h*z+m)/L,(h*z-m)/M
    return m,plus,minus,(L+M)/2-1


def circuit(k,a,b):
    u = np.sqrt(1-k*k)
    m,plus,minus,delta = geometry(k,a,b)
    # State in S,M,W order after copying S to M and rotating the fresh meter W.
    psi = np.zeros((2,2,2))
    for j in range(2):
        co,si = np.sqrt((1+(-1)**j*k)/2),np.sqrt((1-(-1)**j*k)/2)
        rot = np.array([[co,-si],[si,co]])
        close(rot.T@rot,I)
        psi[j,j] = rot[:,0]/np.sqrt(2)
    close(np.linalg.norm(psi),1)
    close(psi[0,0]@psi[1,1]*2,u)
    M = a*x+b*z
    def test(n):
        probs = []
        for w,r,s in itertools.product(signs,repeat=3):
            p = psi[:,:,int(w<0)].ravel()
            actual = np.vdot(p,np.kron(effect(s*n).T,effect(r*M))@p)
            predicted = (1+w*r*k*b+w*s*k*n[2]+s*r*(m@n))/8
            close(actual,predicted)
            probs.append(actual.real)
        close(sum(probs),1)
        return np.array(probs)
    w,r,s = np.array(list(itertools.product(signs,repeat=3))).T
    K = test(z)@(w*s)
    A,B = test(plus),test(minus)
    C,G = (A+B)@(w*s)/2,(A-B)@(r*s)/2
    close(K,k)
    close(h*C-K*(1-G),k*delta)
    for n in rng.normal(size=(6,3)):
        test(n/np.linalg.norm(n))
    # Exact null factorization by summing over e with symmetric noise.
    # Destructive settings plus, minus and Z are taken in separate trials.
    if k <= h:
        lam = k/h
        for n in [z,plus,minus]:
            p0 = [(1+e*r0*h*b+e*s0*h*n[2]+r0*s0*(m@n))/8
                  for e,r0,s0 in itertools.product(signs,repeat=3)]
            recon = np.array([sum((1+w0*e*lam)/2*
                                   (1+e*r0*h*b+e*s0*h*n[2]+r0*s0*(m@n))/8
                                   for e in signs)
                              for w0,r0,s0 in itertools.product(signs,repeat=3)])
            close(recon,test(n))
            if delta <= 1e-13:
                assert min(p0)>-1e-13
    return K,C,G


def pointer_control(k):
    # Compare a meter on S with one on the C arm. The two choice instruments
    # use different workspace rows before the controlled alignment.
    m,plus,minus,_ = geometry(k,1.,0.)
    mu = plus[2]
    for s in signs:
        A = np.vstack([np.linalg.eigh(effect(s*n).T)[1][:,-1].conj()/2
                       for n in [plus,minus,plus,minus]])
        B = np.vstack((np.sqrt(mu)*I[int(s<0)],np.sqrt((1-mu)/2)*I,np.zeros(2)))
        D = np.diag(np.sqrt((1+s*mu*np.array([1,-1]))/2))
        for path in (A,B):
            Q,positive = scipy.linalg.polar(path)
            close(positive,D)
            close(Q.conj().T@Q,I)
            close(Q.conj().T@path,D)
        # After compression, open control basis is |00>,|11> on C,R.
        for on_arm in (False,True):
            psi = np.zeros((2,2,2,2))
            for u,j in itertools.product([0,1],repeat=2):
                bit = u if on_arm else j
                tag = np.sqrt((1+(-1)**bit*k*np.array([1,-1]))/2)
                psi[u,j,j,:] = D[j,j]*tag/2
            for r in signs:
                proj = np.linalg.eigh(effect(r*x))[1][:,-1]
                v = np.einsum("ujmw,m->ujw",psi,proj.conj())
                v /= np.linalg.norm(v)
                rho = np.einsum("ujw,vjw->uv",v,v.conj())
                close(np.trace(rho@X),np.sqrt(1-k*k) if on_arm else 1)
                close(np.sum(abs(v)**2*np.array([1,-1])[:,None,None]*
                             np.array([1,-1])[None,None,:]), k if on_arm else 0)


def extrema(k,frozen):
    # LP variables per setting are the sixteen sign probabilities (E,W,r,s).
    # No product form imposed. One E,W law for every late choice.
    u = np.sqrt(1-k*k)
    gamma = 1. if frozen else u
    axes = [z,x,(x+k*z)/np.hypot(1,k),(gamma*x+h*z)/np.hypot(gamma,h)]
    N = len(axes)
    e,w,r,s = np.array(list(itertools.product(signs,repeat=4))).T
    rows,values = [],[]
    for i,n in enumerate(axes):
        f = min(h*n[2],1-gamma*abs(n[0]))
        for group,gain in [(e,f),(w,k*n[2])]:
            for t,l,j in itertools.product(signs,repeat=3):
                row = np.zeros((N,16))
                row[i] = (group==t)&(r==l)&(s==j)
                rows.append(row.ravel())
                values.append((1+t*j*gain+l*j*u*n[0])/8)
        if i:
            row = np.zeros((N,16))
            row[i],row[0] = e*w,-e*w
            rows.append(row.ravel())
            values.append(0)
    obj = np.zeros((N,16))
    obj[0] = e*w
    lower = h+k-1
    upper = 1-max(h-k,np.hypot(1,k)-1 if frozen else 0)
    for scale,bound in [(1,lower),(-1,upper)]:
        sol = linprog(scale*obj.ravel(),A_eq=rows,b_eq=values,method="highs")
        if lower>upper+1e-9:
            assert sol.status==2
        else:
            assert sol.success
            close(sol.fun*scale,bound,1e-8)
    return lower,upper


def coupling(k,frozen,lam):
    u = np.sqrt(1-k*k)
    gamma = 1. if frozen else u
    axes = rng.normal(size=(1500,3))
    axes /= np.linalg.norm(axes,axis=1)[:,None]
    axes[:4] = z,x,(x+k*z)/np.hypot(1,k),(gamma*x+h*z)/np.hypot(gamma,h)
    g = u*axes[:,0]
    f = np.clip(h*axes[:,2],-1+gamma*abs(axes[:,0]),1-gamma*abs(axes[:,0]))
    q = k*axes[:,2]
    low,high = abs(f+q)-1,1-abs(f-q)
    assert np.all(low<=lam+1e-12) and np.all(high>=lam-1e-12)
    mix = np.divide(lam-low,high-low,out=np.zeros_like(low),where=high-low>1e-13)
    # Joint at fixed r,s: unnormalized E,W moments are s*f/4, s*q/4.
    # Interpolate the two Frechet endpoints using the same mix in each cell.
    total_ew = np.zeros_like(g)
    for r,s in itertools.product(signs,repeat=2):
        base = 1+r*s*g
        ew = (1-mix)*(abs(f+q)-base)+mix*(base-abs(f-q))
        parts = {(e,w):(base+e*s*f+w*s*q+e*w*ew)/16
                 for e,w in itertools.product(signs,repeat=2)}
        assert min(p.min() for p in parts.values()) > -1e-12
        for t in signs:
            close(parts[t,-1]+parts[t,1],(base+t*s*f)/8)
            close(parts[-1,t]+parts[1,t],(base+t*s*q)/8)
        total_ew += ew/4
    close(total_ew,lam)


def feasible(k,a,b,eta):
    # Completely free E,r,s law per sampled direction with a single E,r marginal.
    # BSC gain is forced by the Z trial if the proposed calibration is eta.
    if eta < k:
        return False
    lam = k/eta
    m = a*np.sqrt(1-k*k)*x+b*z
    axes = [z]+[(eta*z+t*m)/np.linalg.norm(eta*z+t*m) for t in signs]
    e,r,s = np.array(list(itertools.product(signs,repeat=3))).T
    mat,out = [],[]
    for i,n in enumerate(axes):
        for w,j,l in itertools.product(signs,repeat=3):
            row = np.zeros((3,8))
            row[i] = (1+w*e*lam)/2*(r==j)*(s==l)
            mat.append(row.ravel())
            out.append((1+w*j*k*b+w*l*k*n[2]+j*l*(m@n))/8)
        if i:
            for event,marker in itertools.product(signs,repeat=2):
                row = np.zeros((3,8))
                row[i] = (e==event)&(r==marker)
                row[0] = -row[i]
                mat.append(row.ravel())
                out.append(0.)
    result = linprog(np.zeros(24),A_eq=mat,b_eq=out,method="highs")
    assert result.status in (0,2)
    return result.success


def shot_plan(k,cal=None):
    # Independent calibration run at either the same or a different strength.
    # For two strengths the score is k0*w*s + w0*s0*(t*r*s-1),
    # where k0 denotes the measured sign product at the stronger strength.
    u = np.sqrt(1-k*k)
    eta = h if cal is None else cal
    m = u*x
    length = np.hypot(eta,u)
    plus,minus = (eta*z+m)/length,(eta*z-m)/length
    margin = k*(length-1)
    radius = h+2 if cal is None else 3
    N = math.ceil(8*radius**2*math.log(20)/margin**2)
    cutoff = margin/2
    assert math.exp(-N*cutoff**2/(2*radius**2)) <= .05
    score,prob = [],[]
    for t,w,r,s,k0 in itertools.product(signs,repeat=5):
        n = plus if t==1 else minus
        for gain,weight in ([(h,1.)] if cal is None else [(v,(1+v*cal)/2) for v in signs]):
            prob.append(.5*(1+w*s*k*n[2]+r*s*(m@n))/8*(1+k0*k)/2*weight)
            score.append(gain*w*s+k0*(t*r*s-1))
    close(np.sum(prob),1)
    close(np.dot(score,prob),margin)
    sims = rng.multinomial(N,prob,size=2000)@score/N
    print("plan k",k,"second strength",cal,"margin",margin,"blocks",N,"cutoff",cutoff,
          "mean",sims.mean(),"synthetic rejections",sum(sims>cutoff),"of",len(sims))


print("Python",sys.version.split()[0],"numpy",np.__version__,"scipy",scipy.__version__,
      "sympy",sp.__version__,"seed 20261211")
H = sp.Rational(25,27)
for a,b in [(sp.Rational(1,3),sp.Rational(1,2)),(sp.Integer(1),sp.Integer(0))]:
    threshold2 = sp.simplify(1-(1-H*H)*(1-b*b)/(a*a))
    assert threshold2 in (sp.Rational(1,27),H*H)
    print("marker",a,b,"squared threshold",threshold2)
    a,b = float(a),float(b)
    opt = minimize_scalar(lambda k:-k*geometry(k,a,b)[-1],
                          bounds=(0,float(sp.sqrt(threshold2))),method="bounded",
                          options={"xatol":1e-13})
    assert opt.success
    print("ideal margin optimizer",opt.x,-opt.fun)
    for k in [0,.01,.05,.1,.2,.6,h,1.]:
        K,C,G = circuit(k,a,b)
        print("k=%.6f coherence=%.9f paired margin=%+.10f"%(k,np.sqrt(1-k*k),h*C-K*(1-G)))
    for k in np.linspace(.001,.999,32):
        circuit(k,a,b)
for k in [0,.01,.05,.1,.2,.6,.8,h,1.]:
    pointer_control(k)
print("80 circuit cases and 9 control strengths passed")
for frozen in [False,True]:
    print("frozen",frozen)
    for k in [0,.01,.05,.1,.2,.6,.75,.8,.9,h]:
        lo,hi = extrema(k,frozen)
        print("k=%.6f interval [%+.8f,%+.8f]"%(k,lo,hi) if hi>=lo-1e-10 else f"k={k:.6f} infeasible")
        if hi>=lo-1e-10:
            for lam in [lo,hi,(lo+hi)/2]:
                coupling(k,frozen,lam)
            if lo<=k/h<=hi:
                coupling(k,frozen,k/h)
froot = brentq(lambda k:2-np.hypot(1,k)-k/h,.5,.9)
limit = ((3-H)**2-1)/(2*(3-H))
print("frozen nominal gain cutoff",froot,"any coupling cutoff",limit,float(limit))
for a,b in [(1/3,.5),(1.,0.)]:
    for k in [.03,.1,.2,.35,.6,.8,.9]:
        top = k if a == 1. else np.sqrt(1-a*a*(1-k*k)/(1-b*b))
        for eta in [k,top,(top+1)/2,h]:
            assert feasible(k,a,b,eta) == (eta <= top+1e-12)
print("56 fixed-gain feasibility LPs passed (including threshold equality)")
for k in [.1,.6]:
    shot_plan(k)
for k,cal in [(.1,.6),(.4,.9)]:
    shot_plan(k,cal)
print("all checks passed")
