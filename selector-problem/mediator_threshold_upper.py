"""
Computer-assisted proof of the UPPER side of the monitoring threshold for the qutrit
disjoint-transition mediator model (mediator-axioms.md section 4c).

Model: A, B qubits, G qutrit; H = Z_A (x) T01 + T12(phase i) (x) Z_B; input |+>|u>|+>;
G monitored in its level basis at rate gamma: L(rho) = -i[H,rho] + gamma(sum_g P_g rho P_g - rho).
Z_A and Z_B are conserved, so the dynamics splits into 16 exact 9x9 sector generators
(Gaussian-rational entries).

Claim (gamma = 1): rho_AB(t) is separable for ALL t > 0.  Three pieces:
  (0, 1/2]   the exact det(rho_AB^{T_B}) of the order-120 Taylor polynomial; its first nonzero
             coefficient is 4 gamma/135 at t^9; remainder ||rho - S_N||_F <= sum_{n>N} (5t)^n/n!
             (||L|| <= 2||H|| + gamma <= 5); adaptive boxes with exact midpoint values and an
             interval bound on the derivative.
  [1/2, 5]   grid: at each t_j, interval LDL^T certifies PT(t_j) - c_j I > 0 (60-digit mpmath.iv);
             Weyl + Lipschitz (||d rho/dt||_F <= 5) give the next step.
  [5, oo)    the generator is non-expanding in Frobenius norm and rho_inf is a fixed point, so
             ||rho(t) - rho_inf||_F <= ||rho(5) - rho_inf||_F; rho_inf is exact (sector kernels),
             PT(rho_inf) = I/4 + (J - I)/36 (eigenvalues 2/9, 2/9, 2/9, 1/3), certified > I/5 by exact
             Sylvester minors; sqrt3 * (||S_N(5) - rho_inf||_F + tau(5)) = 0.079 < 1/5.
Control: the same certifier at gamma = 3/10 (below the threshold, entangling) must FAIL; it stops
near t ~ 0.753, where the margin vanishes.
Rigour notes: ||L|| <= 4 + gamma is used throughout (tail, grid Lipschitz). The tail uses the
closed bound x^{N+1}/(N+1)! (N+2)/(N+2-x). Scalar margin comparisons use 60-digit mpf
without directed rounding; the margins exceed rounding by tens of orders of magnitude.
Grid-point float eigenvalues only choose c_j; the certificate is the interval LDL^T.
Controls (driver mode): gamma = 3/10 must fail (grid stage); a short window T = 2 must fail the
long-time contraction margin; and the steady-state check with m = 1/4 (> 2/9) must fail.

Run with no argument: certify gamma = 1 (must pass) and run the gamma = 3/10 control (must fail).
"""
import subprocess
import sys as _sys
if len(_sys.argv) == 1:
    ok1 = subprocess.run([_sys.executable, __file__, "1"]).returncode == 0
    r = subprocess.run([_sys.executable, __file__, "3/10"], capture_output=True, text=True)
    ok2 = r.returncode != 0 and "FAILED" in r.stdout
    print("control gamma=3/10:", (r.stdout.strip().splitlines() or ["(no output)"])[-1])
    r3 = subprocess.run([_sys.executable, __file__, "1", "2", "120"], capture_output=True, text=True)
    ok3 = r3.returncode != 0 and "sqrt3 *" in r3.stdout and "CERTIFIED" not in r3.stdout
    print("control window T=2:", [l for l in r3.stdout.splitlines() if "sqrt3 *" in l][-1:] or "(no output)",
          "-> fails as required" if ok3 else "-> DID NOT FAIL")
    allok = ok1 and ok2 and ok3
    print("mediator_threshold_upper:", "ALL PASS" if allok else "FAILURES")
    _sys.exit(0 if allok else 1)

from fractions import Fraction as F
import itertools, time, sys
sys.set_int_max_str_digits(0)   # exact rationals at small gamma exceed the default 4300-digit cap
import mpmath
from mpmath import iv, mpf
import sympy as sp

T0 = time.time()
GAM = F(sys.argv[1]) if len(sys.argv) > 1 else F(1)
N = int(sys.argv[3]) if len(sys.argv) > 3 else 120
TMAX = F(sys.argv[2]) if len(sys.argv) > 2 else F(5)


def add(a, b): return (a[0] + b[0], a[1] + b[1])
def sub(a, b): return (a[0] - b[0], a[1] - b[1])
def mul(a, b): return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


Z0 = (F(0), F(0))
ONE = (F(1), F(0))
I_ = (F(0), F(1))
T01 = [[Z0, ONE, Z0], [ONE, Z0, Z0], [Z0, Z0, Z0]]
T12 = [[Z0, Z0, Z0], [Z0, Z0, I_], [Z0, (F(0), F(-1)), Z0]]


def Hs(za, zb):
    return [[add((F(za) * T01[i][j][0], F(za) * T01[i][j][1]),
                 (F(zb) * T12[i][j][0], F(zb) * T12[i][j][1])) for j in range(3)] for i in range(3)]


def sector_apply(H1, H2, X):
    """X (3x3) -> -i(H1 X - X H2) + GAM (diag(X) - X)"""
    out = [[Z0] * 3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            s = Z0
            for k in range(3):
                s = add(s, mul(H1[i][k], X[k][j]))
                s = sub(s, mul(X[i][k], H2[k][j]))
            s = mul((F(0), F(-1)), s)
            if i != j:
                s = sub(s, (GAM * X[i][j][0], GAM * X[i][j][1]))
            out[i][j] = s
    return out


keys = list(itertools.product([1, -1], repeat=4))     # (za, zb, za', zb')
X0 = [[(F(1, 12), F(0))] * 3 for _ in range(3)]
coef, CT = {}, {}
for key in keys:
    H1, H2 = Hs(key[0], key[1]), Hs(key[2], key[3])
    X = X0
    cs, terms = [], []
    for n in range(N + 1):
        if n > 0:
            X = sector_apply(H1, H2, X)
            X = [[(x[0] / n, x[1] / n) for x in row] for row in X]
        cs.append(add(add(X[0][0], X[1][1]), X[2][2]))
        terms.append(X)
    coef[key] = cs
    CT[key] = terms
print("series built %.1fs" % (time.time() - T0))

zval = {0: 1, 1: -1}


def rhoAB_poly(a, b, a2, b2):
    return coef[(zval[a], zval[b], zval[a2], zval[b2])]


PT = [[rhoAB_poly(i // 2, j % 2, j // 2, i % 2) for j in range(4)] for i in range(4)]


def padd(p, q):
    n = max(len(p), len(q))
    return [add(p[i] if i < len(p) else Z0, q[i] if i < len(q) else Z0) for i in range(n)]


def pmul(p, q):
    out = [Z0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        if x == Z0:
            continue
        for j, y in enumerate(q):
            if y == Z0:
                continue
            out[i + j] = add(out[i + j], mul(x, y))
    return out


def pneg(p): return [(-x[0], -x[1]) for x in p]


def pdet(M):
    if len(M) == 1:
        return M[0][0]
    tot = [Z0]
    for j in range(len(M)):
        minor = [row[:j] + row[j + 1:] for row in M[1:]]
        t_ = pmul(M[0][j], pdet(minor))
        tot = padd(tot, pneg(t_) if j % 2 else t_)
    return tot


d = pdet(PT)
print("det polynomial degree %d built %.1fs" % (len(d) - 1, time.time() - T0))
assert all(x[1] == 0 for x in d), "det not real"
d = [x[0] for x in d]
assert all(x == 0 for x in d[:9]) and d[9] == 4 * GAM / 135, d[:10]
q = d[9:]                                  # d(t) = t^9 q(t)

mpmath.mp.dps = 60
iv.dps = 60


LB = mpf(4) + mpf(GAM.numerator) / GAM.denominator   # ||L||_{F->F} <= 2||H||_op + gamma, ||H||_op <= 2


def tau(t):
    """||rho(t) - S_N(t)||_F <= sum_{n>N} x^n/n!, x = LB t (||rho0||_F = 1).
    Closed upper bound: x^{N+1}/(N+1)! * (N+2)/(N+2-x), valid for x < N+2."""
    x = LB * t
    assert x < N + 2, "series order too small for this window"
    return x ** (N + 1) / mpmath.factorial(N + 1) * (N + 2) / (N + 2 - x)


def ddet_bound(t):
    """|det PT(t) - d(t)| <= (1 + 2 eps)^4 - 1, eps = sqrt3 tau(t)  (||PT||_F <= 1 + eps)."""
    eps = mpmath.sqrt(3) * tau(t)
    return (1 + 2 * eps) ** 4 - 1


def q_exact(t):
    s = F(0)
    for c in reversed(q):
        s = s * t + c
    return s


qp_iv = [iv.mpf(str(c.numerator)) / iv.mpf(str(c.denominator))
         for c in [c * i for i, c in enumerate(q)][1:]]


def qp_sup(lo, hi):
    x = iv.mpf([str(lo.numerator) + "/" + str(lo.denominator) if False else mpf(lo.numerator) / lo.denominator,
                mpf(hi.numerator) / hi.denominator])
    s = iv.mpf(0)
    for c in reversed(qp_iv):
        s = s * x + c
    return max(abs(mpf(s.a)), abs(mpf(s.b))) * (1 + mpf(10) ** -40)


def fr(x): return mpf(x.numerator) / x.denominator


DELTA = F(1, 2)
stack = [(F(0), DELTA)]
boxes = 0
while stack:
    lo, hi = stack.pop()
    boxes += 1
    mid, r = (lo + hi) / 2, (hi - lo) / 2
    qm = q_exact(mid)
    qmin = fr(qm) - qp_sup(lo, hi) * fr(r) * (1 + mpf(10) ** -40)
    if qmin > 0 and qmin > ddet_bound(fr(hi)) / fr(hi) ** 9:
        continue
    if hi - lo < F(1, 10 ** 6):
        print("FAILED near t =", float(lo))
        sys.exit(1)
    stack += [(lo, mid), (mid, hi)]
print("(0,%s] certified by det method with %d boxes, %.1fs" % (DELTA, boxes, time.time() - T0))

# [DELTA, TMAX]: grid with exact Sylvester certificates + Weyl + Lipschitz (||d rho/dt||_F <= 5)
import numpy as np
SQ3 = mpmath.sqrt(3)


coef_iv = {key: [(iv.mpf(str(c[0].numerator)) / iv.mpf(str(c[0].denominator)),
                  iv.mpf(str(c[1].numerator)) / iv.mpf(str(c[1].denominator))) for c in coef[key]]
           for key in keys}


def entry_iv(key, tt):
    re, im = iv.mpf(0), iv.mpf(0)
    for cr, ci in reversed(coef_iv[key]):
        re, im = re * tt + cr, im * tt + ci
    return re, im


def PT_iv(tt):
    R = {}
    for a_ in range(2):
        for b_ in range(2):
            for a2 in range(2):
                for b2 in range(2):
                    R[(a_, b_, a2, b2)] = entry_iv((zval[a_], zval[b_], zval[a2], zval[b2]), tt)
    return [[R[(i // 2, j % 2, j // 2, i % 2)] for j in range(4)] for i in range(4)]


def is_pd_iv(P, c):
    """8x8 real embedding of P - cI; interval LDL^T, every pivot's lower end > 0."""
    A = [[iv.mpf(0)] * 8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            re, im = P[i][j]
            if i == j:
                re = re - c
            A[i][j] = re; A[i + 4][j + 4] = re
            A[i][j + 4] = -im; A[i + 4][j] = im
    for k in range(8):
        if not A[k][k].a > 0:
            return False
        for i in range(k + 1, 8):
            f = A[i][k] / A[k][k]
            for j in range(k, 8):
                A[i][j] = A[i][j] - f * A[k][j]
    return True


TAU5 = tau(fr(TMAX))   # tau is increasing in t, so tau(t) <= tau(T) on the grid
print('tau(T) =', mpmath.nstr(TAU5, 5))
t = fr(DELTA)
pts = 0
while t < fr(TMAX):
    tt = iv.mpf(t)
    P = PT_iv(tt)
    Pf = np.array([[float(mpf(x[0].mid)) + 1j * float(mpf(x[1].mid)) for x in row] for row in P])
    lam = np.linalg.eigvalsh((Pf + Pf.conj().T) / 2)[0]
    c = mpf(lam) * mpf("0.9")
    if c <= 0 or not is_pd_iv(P, iv.mpf(c)):
        print("FAILED at t =", float(t), "lam_float", lam)
        sys.exit(1)
    slack = c - SQ3 * TAU5
    h = slack / (SQ3 * LB) * mpf("0.999")
    if h < mpf("1e-6"):
        print("FAILED: margin vanishes near t =", float(t), "lam", lam); sys.exit(1)
    t = t + h
    pts += 1
print("[%s,%s] certified with %d grid points, %.1fs" % (DELTA, TMAX, pts, time.time() - T0))


def sec_matrix(key):
    H1, H2 = Hs(key[0], key[1]), Hs(key[2], key[3])
    M = sp.zeros(9, 9)
    for k in range(9):
        E = [[Z0] * 3 for _ in range(3)]
        E[k // 3][k % 3] = ONE
        out = sector_apply(H1, H2, E)
        for j in range(9):
            x = out[j // 3][j % 3]
            M[j, k] = sp.Rational(x[0].numerator, x[0].denominator) + sp.I * sp.Rational(x[1].numerator, x[1].denominator)
    return M


Xinf = {}
for key in keys:
    M = sec_matrix(key)
    rv, lv = M.nullspace(), M.H.nullspace()
    assert len(rv) == 1 and len(lv) == 1
    rv, lv = rv[0], lv[0]
    x0 = sp.Matrix([sp.Rational(1, 12)] * 9)
    Xinf[key] = (rv * ((lv.H * x0)[0] / (lv.H * rv)[0])).applyfunc(sp.nsimplify)


def trace9(v): return sp.nsimplify(v[0] + v[4] + v[8])


RABinf = sp.Matrix(4, 4, lambda i, j: trace9(Xinf[(zval[i // 2], zval[i % 2], zval[j // 2], zval[j % 2])]))
PTinf = sp.Matrix(4, 4, lambda i, j: RABinf[(i // 2) * 2 + (j % 2), (j // 2) * 2 + (i % 2)])
m = sp.Rational(1, 5)
Msh = PTinf - m * sp.eye(4)
minors = [sp.nsimplify(sp.simplify(Msh[:k, :k].det())) for k in range(1, 5)]
print("PT_inf:", PTinf.tolist())
print("leading minors of PT_inf - I/5:", minors)
assert all(sp.im(mn) == 0 and mn > 0 for mn in minors)
minors_ctrl = [sp.nsimplify(sp.simplify((PTinf - sp.Rational(1, 4) * sp.eye(4))[:k, :k].det())) for k in range(1, 5)]
assert not all(sp.im(mn) == 0 and mn > 0 for mn in minors_ctrl), "control m = 1/4 should fail"
print("control: PT_inf - I/4 not positive definite (minors %s)" % minors_ctrl)

diff2 = F(0)
for key in keys:
    terms = CT[key]
    for idx in range(9):
        s = Z0
        p = F(1)
        for n in range(N + 1):
            x = terms[n][idx // 3][idx % 3]
            s = add(s, (x[0] * p, x[1] * p))
            p *= TMAX
        xi = sp.nsimplify(Xinf[key][idx])
        re_i, im_i = sp.Rational(sp.re(xi)), sp.Rational(sp.im(xi))
        dd = sub(s, (F(int(re_i.p), int(re_i.q)), F(int(im_i.p), int(im_i.q))))
        diff2 += dd[0] ** 2 + dd[1] ** 2
dist = mpmath.sqrt(fr(diff2)) + tau(fr(TMAX))
lhs = mpmath.sqrt(3) * dist
print("sqrt3 * (||S_N(T) - rho_inf||_F + tau(T)) = %s  vs m = 1/5  (T = %s)" % (mpmath.nstr(lhs, 6), TMAX))
assert lhs < mpf(1) / 5
print("CERTIFIED: separable for all t > 0 at gamma = %s.  total %.1fs" % (GAM, time.time() - T0))
