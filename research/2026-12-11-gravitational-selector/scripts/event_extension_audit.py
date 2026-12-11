"""Finite event extension checks. No input files, experiments or external solver."""
from itertools import combinations, product
import sys

import numpy as np
import scipy
import sympy as sp
from scipy.optimize import minimize

if not __debug__:
    raise RuntimeError("Enable assertions")
R = sp.Rational
a, b, h = R(1, 3), R(1, 2), R(25, 27)
d = 1 - a*a - b*b
t = sp.sqrt(d / (1-b*b))
L2 = d*(1-a*a/4)/(1-a*a/4-b*b)
assert t*t < h*h < L2 < 1-a*a
z = sp.Matrix([0, 0, 1])
ex = [sp.Matrix([1, 0, 0]), sp.Matrix([-1, sp.sqrt(3), 0])/2,
      sp.Matrix([-1, -sp.sqrt(3), 0])/2]
m = [a*e+b*z for e in ex]
signs = [-1, 1]


def slack(q, n):
    return sp.simplify(1-q.dot(q)-n.dot(n)+q.dot(n)**2)


def joint(q, n):
    """Return exact effect coefficients (weight, vector) in the I, sigma basis."""
    out = {}
    for u, r in product(signs, repeat=2):
        w = (1+u*r*q.dot(n))/4
        v = (u*q+r*n)/4
        assert w >= 0 and sp.simplify(w*w-v.dot(v)) >= 0
        out[u, r] = w, v
    for u in signs:
        for group, target in [([(u,r) for r in signs], q), ([(r,u) for r in signs], n)]:
            assert sp.simplify(sum(out[k][0] for k in group)-R(1,2)) == 0
            assert sum((out[k][1] for k in group), sp.zeros(3,1)) == u*target/2
    return out


print("python", sys.version.split()[0], "numpy", np.__version__,
      "scipy", scipy.__version__, "sympy", sp.__version__)
print("squared thresholds 1,2,3 and test", 1-a*a, L2, t*t, h*h)
pairs = list(combinations(range(3), 2))
for i, j in pairs:
    q = h*z + a*b*h/(2*(1-a*a/4))*(ex[i]+ex[j])
    for k in (i, j):
        joint(q, m[k])
    assert slack(q, m[3-i-j]) < 0
    print("pair", i, j, "slack", slack(q, m[i]), "omitted", slack(q, m[3-i-j]))
assert slack(h*z, m[0]) < 0
rmin = sp.simplify((a*b*h-sp.sqrt(d*(1-a*a-h*h)))/(1-a*a))
assert rmin == R(1,72)
for n, e in zip(m, ex):
    joint(t*z, n)
    joint(h*z+rmin*e, n)
    assert slack(h*z+rmin*e, n) == 0
# Linear witness. Each (u E + v r) has norm 1, so no hidden state can beat 1.
us, vs = [], []
for n in m:
    w1, w2 = (t*z+n)/(1+t*b), (t*z-n)/(1-t*b)
    u, v = (w1+w2)/2, (w1-w2)/2
    for l, r in product(signs, repeat=2):
        w = l*u+r*v
        assert sp.simplify(w.dot(w)-1) == 0
    us.append(u)
    vs.append(v)
uavg = sp.simplify(sum(us, sp.zeros(3,1))/3)
assert uavg == 9*sp.sqrt(69)/85*z
assert all(sp.simplify(v-(36*e+8*z)/85) == sp.zeros(3,1) for v,e in zip(vs,ex))
score = lambda eta: sp.simplify(uavg.dot(eta*z)+sum(v.dot(n) for v,n in zip(vs,m))/3)
assert score(t) == 1 and score(h) > 1
print("witness threshold", score(t), "test", score(h), float(score(h)))
print("min radial shift", rmin, "min pair trace distance", sp.sqrt(3)*rmin/2)
# Ordinary eight-outcome parent. Outcome identifies coin, axis and sign.
parent = []
for r in signs:
    parent.append((R(1,4), r*z/4, [r]*3))
    for j,e in enumerate(ex):
        parent.append((R(1,12), r*e/12, [r if i==j else -r for i in range(3)]))
for w,v,_ in parent:
    assert w > 0 and sp.simplify(w*w-v.dot(v)) == 0
for i in range(3):
    for r in signs:
        terms = [(w,v) for w,v,labels in parent if labels[i]==r]
        assert sum(w for w,_ in terms)==R(1,2)
        assert sum((v for _,v in terms),sp.zeros(3,1))==r*m[i]/2
print("visible common parent: eight effects and six marginals exact")

# Direct unitary marking, copying, erasing and ordinary instrument with reference.
I = np.eye(2)
X = I[::-1]
Y = np.array([[0,-1j],[1j,0]])
Z = np.diag([1,-1])
pauli = np.array([X,Y,Z])
sigma = lambda v: np.einsum("a,aij->ij", np.array(v,dtype=float).reshape(3), pauli)
dag = lambda A: A.conj().T
trnorm = lambda A: np.linalg.svd(A, compute_uv=False).sum()
def close(x,y):
    assert np.max(np.abs(np.subtract(x,y))) < 2e-12

V = np.eye(4)[:,[0,3]]
cnot = np.eye(4)[[0,1,3,2]]
copy = np.kron(I, cnot)
W = np.kron(V,I)
plus = np.ones(2)/np.sqrt(2)
marked = V@plus
close(cnot@marked, np.kron(plus,I[:,0]))
close(copy@np.kron(marked,I[:,0]),np.eye(8)[:,[0,7]]@plus)
close(np.vdot(marked,np.kron(X,I)@marked),0)
close(np.vdot(marked,np.kron(X,X)@marked),1)
# Direct Z read fixes off-diagonal to zero. Coherent undo has rank-one Choi.
choi_id = np.outer(I.ravel(),I.ravel())
assert np.linalg.matrix_rank(choi_id)==1
print("X mean: marker ignored 0, undo 1; mismatch of copied Z bits 0")
rng = np.random.default_rng(20261211)
checks = 0
def apply(B, rho):
    return (B.T[:,None,:,None]*rho.reshape(2,2,2,2)).reshape(4,4)
tables = {}
for trial in range(32):
    A = rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    rho = A@dag(A)
    rho /= np.trace(rho)
    out = W@rho@dag(W)
    for i,j in pairs:
        q = h*z+R(5,63)*(ex[i]+ex[j])
        for k in [i,j]:
            if trial==0:
                tables[i,j,k] = joint(q,m[k])
            model = tables[i,j,k]
            parts = {key: apply(float(w)*I+sigma(v),rho) for key,(w,v) in model.items()}
            for part in parts.values():
                assert np.linalg.eigvalsh(part).min() > -1e-12
            for r in signs:
                B = (I+r*sigma(m[k]))/2
                ev,U = np.linalg.eigh(B)
                K = np.kron(I,np.kron((U*np.sqrt(ev))@dag(U),I))
                arm = (K@out@dag(K)).reshape(2,2,2,2,2,2)
                direct = np.trace(arm,axis1=1,axis2=4).reshape(4,4)
                close(parts[-1,r]+parts[1,r],direct)
                close(parts[r,-1]+parts[r,1],apply((I+r*sigma(q))/2,rho))
            # Independent erasure flag on the recorded result. Keep the residual S.
            null = .07*sum(parts.values())
            close(null,.07*apply(I,rho))
            for u in signs:
                null_u = .07*(parts[u,1]+parts[u,-1])
                close(null_u+sum(.93*parts[u,r] for r in signs),
                      apply((I+u*sigma(q))/2,rho))
                checks += 1
    # Context dispersion. Check the upper bound on entangled inputs.
    D = float(rmin)*sigma(ex[0]-ex[1])/2
    assert trnorm(apply(D,rho)) <= float(sp.sqrt(3)*rmin/2)+1e-12
close(trnorm(apply(D,np.kron(np.outer(plus,plus),I/2))),float(sp.sqrt(3)*rmin/2))
print("ancilla instrument checks",checks,"seed 20261211; distance attained")
# A classical contextual label can always be paired with a visible distribution.
# On + input the independent pairing has zero Z correlation, failing calibration.
p = np.array([float((1+u*h)/2) for u in signs])
for prob in [[.13,.22,.65],[1,0,0]]:
    close(np.outer(p,prob).sum(axis=0),prob)
    close(np.outer(p,prob).sum(axis=1),p)
close(np.array(signs)@np.outer([.5,.5],[.5,.5])@np.array(signs),0)
# Independent numerical optimization using the norm-sum form, free transverse q.
def threshold(normals):
    def margins(q):
        return [2-np.linalg.norm(q+n)-np.linalg.norm(q-n) for n in normals]
    def jac(q):
        return [-(q+n)/np.linalg.norm(q+n)-(q-n)/np.linalg.norm(q-n) for n in normals]
    start = np.zeros(3)
    for attempt in range(4):
        res = minimize(lambda q:-q[2], start, jac=lambda q:np.array([0.,0.,-1.]),
                       method="SLSQP", constraints={"type":"ineq","fun":margins,"jac":jac},
                       options={"ftol":1e-10,"maxiter":400})
        if res.success and min(margins(res.x)) > -1e-8:
            break
        retries.append((res.status, min(margins(res.x))))
        start = (.98-.1*attempt)*res.x
    assert min(margins(res.x)) > -1e-8 and res.success, res.message
    return res.x[2]
E = np.array(ex,dtype=float).reshape(3,3)
retries = []
worst = 0.
for A,B in [(float(a),float(b))]+list(rng.uniform(.05,.65,(30,2))):
    M = A*E+np.array([0,0,B])
    D0 = 1-A*A-B*B
    for size,expected in enumerate([np.sqrt(1-A*A),np.sqrt(D0*(1-A*A/4)/(1-A*A/4-B*B)),
                                     np.sqrt(D0/(1-B*B))],1):
        for ids in combinations(range(3),size):
            worst = max(worst,abs(threshold(M[list(ids)])-expected))
assert worst < 1e-7
print("interior restarts",len(retries), "status codes", sorted(set(x[0] for x in retries)))
print("217 norm-sum optimizations, max threshold gap",worst)
# Contextual probability tables for |+>, all projective directions on S.
# Separate seed to make previous optimizer cases invariant under this check.
lp, lm = (sp.sqrt(a*a+(h+u*b)**2) for u in (1,-1))
cstar, error = (lp-lm)/2, (lp+lm)/2-1
assert h+b-1 < cstar < 1-h+b and 0 < cstar < R(1,2)
assert error > 0 and sp.sqrt(3)*a < 2*(1-cstar)
c = float(cstar)
M = float(a)*E+float(b)*np.array([0,0,1])
assert np.sqrt(3)*float(a) < 2*(1-c)
def table(n):
    g = M@n
    lower = max(max(-1-c-g),max(-1+c+g))
    upper = min(min(1+c-g),min(1-c+g))
    assert lower <= upper+1e-14
    f = np.clip(float(h)*n[2], lower, upper)
    u,r,s = np.meshgrid(signs,signs,signs,indexing="ij")
    P = (1+c*u*r+f*u*s+g[:,None,None,None]*r*s)/8
    assert P.min() >= -1e-14
    close(P.sum(axis=1),(1+g[:,None,None]*r[0]*s[0])/4)
    close(P.sum(axis=2),(1+f*u[:,0]*s[:,0])/4)
    close(P.sum(axis=3),(1+c*u[:,:,0]*r[:,:,0])/4)
    assert abs(f-float(h)*n[2]) <= float(error)+1e-14
    return f
nrng = np.random.default_rng(731)
directions = nrng.normal(size=(2000,3))
directions /= np.linalg.norm(directions,axis=1,keepdims=True)
for n in directions:
    table(n)
close([table(n) for n in np.eye(3)],[0.,0.,float(h)])
normal = float(h)*np.array([0,0,1])-M[0]
normal /= np.linalg.norm(normal)
delta = abs(table(normal)-float(h)*normal[2])
close(delta,float(error))
print("optimal scalar c",float(cstar),"uniform deviation",float(error))
print("scalar control: 2000 directions seed 731 + axes and witness; nonlinearity",delta)
# Two coarse outcomes of a single destructive, randomized S instrument.
dirs = [(h*z+s*m[i])/(lp if s==1 else lm) for i,s in product(range(3),signs)]
avg = sum(dirs,sp.zeros(3,1))/6
mu = ((h+b)/lp+(h-b)/lm)/2
assert sp.simplify(avg-mu*z)==sp.zeros(3,1) and 0<mu<1
signed_g = sum(s*m[i].dot((h*z+s*m[i])/(lp if s==1 else lm))
               for i,s in product(range(3),signs))/6
assert sp.simplify(mu*h+signed_g-1-error)==0
fbar = np.mean([table(np.array(v,dtype=float).ravel()) for v in dirs])
close(float(mu*h)-fbar,float(error))
# The two + effects include equal branch weights one half.
effect_A = sum((I+sigma(n))/24 for n in dirs)
effect_B = (I+float(mu)*Z)/4
close(effect_A,effect_B)
print("one-circuit mu",float(mu),"minimum P(E=+,B+) minus P(E=+,A+)",float(error/8))
print("all checks passed")
