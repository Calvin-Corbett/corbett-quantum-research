"""
Threshold of the qutrit disjoint-transition mediator model as a tangency point (mediator-axioms 4c).

All 16 sector generators share the characteristic polynomial
  lambda (lambda+gamma) (lambda^2+gamma lambda+2) ((lambda+gamma)^2+2) (lambda^3+2 gamma lambda^2+(gamma^2+8) lambda+6 gamma),
and the factors (lambda+gamma)((lambda+gamma)^2+2) cancel from every rho_AB entry. Each entry's Laplace
transform F_s(lambda; gamma) is derived EXACTLY (sympy, symbolic gamma) from the first nine moments;
rho_AB(t; gamma) = sum over the 6 roots of residues x e^{root t}, evaluated here at 40 digits.

gamma_c := sup{gamma : rho_AB(t) entangled for some t}. Two-qubit: entangled <=> det rho^{T_B} < 0.
The threshold is where min_t det touches zero: det = 0 and d/dt det = 0 (tangency).

HIGH-PRECISION NUMERICAL (40 digits), not interval-verified. Checks (exit non-zero on failure):
  K1 closed form reproduces the exact-rational certificate value det(t=1.17, gamma=0.3796) = -2.450946e-7
  K2 tangency solved; d^2/dt^2 det > 0 there (a minimum); the other three PT eigenvalues > 0.1 there
  K3 control pair across the threshold: the local minimum of det near t* is < 0 at gamma_c (1 - 1e-6)
     and > 0 at gamma_c (1 + 1e-6); a full scan of (0, 60] at gamma_c (1 + 1e-6) stays > 0
  K4 consistency with the rigorous points: 0.3796 < gamma_c < 0.381
"""
import sys
import itertools
import sympy as sp
import mpmath
from mpmath import mp, mpf

mp.dps = 40
g, lam = sp.symbols("gamma lambda", positive=True)
T01 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
T12 = sp.Matrix([[0, 0, 0], [0, 0, sp.I], [0, -sp.I, 0]])


def sector_gen(a, b, a2, b2):
    H1, H2 = a * T01 + b * T12, a2 * T01 + b2 * T12
    M = sp.zeros(9, 9)
    for k in range(9):
        E = sp.zeros(3, 3)
        E[k // 3, k % 3] = 1
        out = -sp.I * (H1 * E - E * H2) + g * (sp.diag(*[E[i, i] for i in range(3)]) - E)
        for j in range(9):
            M[j, k] = out[j // 3, j % 3]
    return M


p = sp.expand(lam * (g + lam) * (g * lam + lam ** 2 + 2) * (g ** 2 + 2 * g * lam + lam ** 2 + 2)
              * (lam ** 3 + 2 * g * lam ** 2 + (g ** 2 + 8) * lam + 6 * g))
X0 = sp.Matrix(9, 1, [sp.Rational(1, 12)] * 9)
tr = sp.Matrix(1, 9, [1 if i // 3 == i % 3 else 0 for i in range(9)])
fns = {}
for key in itertools.product([1, -1], repeat=4):
    M = sector_gen(*key)
    cp = M.charpoly(lam)
    assert sp.expand(cp.as_expr().subs(cp.gen, lam) - p) == 0
    v, m = X0, []
    for n in range(9):
        m.append(sp.expand((tr * v)[0]))
        v = M * v
    q = sp.expand(p * sum(m[n] * lam ** (-n - 1) for n in range(9)))
    q = sum(tm for tm in sp.Add.make_args(q) if tm.as_coeff_exponent(lam)[1] >= 0)
    num, den = sp.fraction(sp.cancel(q / p))
    fns[key] = (sp.lambdify((lam, g), num, "mpmath"), sp.lambdify((lam, g), sp.diff(den, lam), "mpmath"),
                [sp.lambdify(g, c, "mpmath") for c in sp.Poly(den, lam).all_coeffs()])
zval = {0: 1, 1: -1}


def entries(gv):
    out = {}
    for key, (nf, dpf, cfs) in fns.items():
        rts = mpmath.polyroots([mpmath.mpmathify(c(gv)) for c in cfs], maxsteps=300, extraprec=300)
        out[key] = [(r, nf(r, gv) / dpf(r, gv)) for r in rts]
    return out


def PT(t, ent):
    R = {}
    for a, b, a2, b2 in itertools.product(range(2), repeat=4):
        R[(a, b, a2, b2)] = sum(c * mpmath.exp(r * t) for r, c in ent[(zval[a], zval[b], zval[a2], zval[b2])])
    return mpmath.matrix([[R[(i // 2, j % 2, j // 2, i % 2)] for j in range(4)] for i in range(4)])


def det(t, ent):
    return mpmath.re(mpmath.det(PT(t, ent)))


ok = True
e0 = entries(mpf("0.3796"))
d0 = det(mpf("1.17"), e0)
print("K1 det(1.17, 0.3796) = %s  (exact-rational certificate: -2.450946e-07)" % mpmath.nstr(d0, 12))
ok &= abs(d0 + mpf("2.450946e-7")) < mpf("1e-12")


def system(t, gv):
    e = entries(gv)
    return [det(t, e), mpmath.diff(lambda tt: det(tt, e), t)]


tc, gc = mpmath.findroot(system, (mpf("1.17"), mpf("0.37965")), tol=mpf(10) ** -30)
ec = entries(gc)
d2 = mpmath.diff(lambda tt: det(tt, ec), tc, 2)
evs = sorted(mpmath.re(x) for x in mpmath.eighe(PT(tc, ec))[0])
print("K2 gamma_c = %s   t* = %s" % (mpmath.nstr(gc, 25), mpmath.nstr(tc, 25)))
print("   d2/dt2 det at tangency = %s ; PT eigenvalues %s" % (mpmath.nstr(d2, 6), [mpmath.nstr(x, 6) for x in evs]))
ok &= d2 > 0 and abs(evs[0]) < mpf("1e-25") and evs[1] > mpf("0.1")


def min_det(gv):
    e = entries(gv)
    ts = [mpf(i) / 400 for i in range(1, 801)] + [2 + mpf(i) / 20 for i in range(1, 1161)]
    return min(det(t, e) for t in ts)


def local_min(gv):
    e = entries(gv)
    tm = mpmath.findroot(lambda tt: mpmath.diff(lambda u: det(u, e), tt), tc)
    return det(tm, e), tm


gb, ga = gc * (1 - mpf("1e-6")), gc * (1 + mpf("1e-6"))
(lb, tb), (la, ta) = local_min(gb), local_min(ga)
scan_above = min_det(ga)
print("K3 local min of det near t*: at gamma_c(1-1e-6) %s (t=%s) ; at gamma_c(1+1e-6) %s (t=%s)"
      % (mpmath.nstr(lb, 6), mpmath.nstr(tb, 8), mpmath.nstr(la, 6), mpmath.nstr(ta, 8)))
print("   full scan of (0, 60] at gamma_c(1+1e-6): min det %s (> 0; the smallest values are the"
      " t^9 onset near t = 0)" % mpmath.nstr(scan_above, 6))
ok &= lb < 0 and la > 0 and scan_above > 0
ok &= mpf("0.3796") < gc < mpf("0.381")
print("K4 0.3796 < gamma_c < 0.381:", mpf("0.3796") < gc < mpf("0.381"))
print("i67_threshold_tangency:", "ALL PASS" if ok else "FAILURES")
sys.exit(0 if ok else 1)
