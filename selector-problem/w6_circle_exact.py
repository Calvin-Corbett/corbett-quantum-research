"""W8 — the W6 circle eps^2 + g^2 = 1, exact leading order.

The cross-talk family (mediator-axioms.md sec. 4b) has
  det rho_AB^{T_B} = (eps^2+g^2-1)^2 * (...) * t^4 + O(t^5)   (W6),
so on the circle eps^2+g^2 = 1 the t^4 coefficient vanishes and W6 says
nothing about what happens there. This script settles the circle at
leading exact order, by an independent re-derivation of the determinant
series through the Leibniz formula (not the Berkowitz determinant the
repo's W6 check uses):

  rho(t)_{xy} = (1/4) exp(t lam_{xy}),  lam diagonal in the (x,y) basis,
  PT permutes entries, so with S_sigma = sum_i lam_{p(i, sigma(i))},
  det PT(rho(t)) = (1/256) sum_sigma sgn(sigma) exp(t S_sigma),
  hence c_m = (1/(256 m!)) sum_sigma sgn(sigma) S_sigma^m.

Result (proved here): on the circle,
  det = (1024/3)(1-eps^2) t^6 - (16384/3)(1-eps^2) t^7
        + (131072/45)(1-eps^2)(eps^2+15) t^8 + O(t^9),
so for small t > 0 the determinant is strictly positive whenever
eps^2 < 1, and identically zero only at eps = +/-1 (g = 0, the
no-feedback control, where det == 0 exactly). The t^4 zero on the
circle is not the onset of entanglement: the next order is positive.

Controls: the same computation reproduces c0..c3 = 0 and c4 equal to
the W6 formula exactly, and the partial sum to t^12 at
(eps, g) = (1/sqrt(2), 1/sqrt(2)), t = 0.05 agrees with the direct
full-exponential determinant (stdlib cmath, no numpy) to < 1e-9.
The negativity scan on the circle (zero to t = 1) is numeric evidence
only and lives in the pass-20 heartbeat scratch, not here; all-t
separability on the circle is still unproved.
"""
import cmath
import math
import sys

import sympy as sp
from itertools import permutations

eps_, g_ = sp.symbols("epsilon g", real=True)
bas = [(0, 0), (0, 1), (1, 0), (1, 1)]
zz = lambda bit: 1 - 2 * bit

results = []


def check(name, ok, detail):
    results.append((name, bool(ok)))
    print("%-4s %-5s %s" % (name, "PASS" if ok else "FAIL", detail))


def lam_xtalk(x, y, k, g, e=eps_):
    a, b, a2, b2 = zz(x[0]), zz(x[1]), zz(y[0]), zz(y[1])
    tot = 0
    for (cx, cy, Fx, Fy) in [((a + e * b), (a2 + e * b2), b, b2),
                             ((b + e * a), (b2 + e * a2), a, a2)]:
        cx, cy, Fx, Fy = sp.sqrt(k) * cx, sp.sqrt(k) * cy, g * Fx, g * Fy
        tot += -(cx - cy) ** 2 / 2 - (Fx - Fy) ** 2 / 2 \
            - sp.I * (Fx * (cx + cy) - (cx + cy) * Fy)
    return sp.expand(tot)


L = [[lam_xtalk(bas[i], bas[j], 1, g_) for j in range(4)] for i in range(4)]


def p_entry(i, j):
    a, b = bas[i]
    a2, b2 = bas[j]
    return (bas.index((a, b2)), bas.index((a2, b)))


S = []
for sigma in permutations(range(4)):
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if sigma[a] > sigma[b])
    sgn = -1 if inv % 2 else 1
    s = 0
    for i in range(4):
        pi, pj = p_entry(i, sigma[i])
        s += L[pi][pj]
    S.append((sgn, sp.expand(s)))

coeffs = {}
for m in range(13):
    coeffs[m] = sp.expand(
        sum(sgn * s ** m for sgn, s in S) / (256 * sp.factorial(m)))

# W8a: c0..c3 vanish identically.
check("W8a", all(sp.simplify(coeffs[m]) == 0 for m in range(4)),
      "c0..c3 == 0 identically")

# W8b: c4 reproduces the W6 formula exactly (independent path).
w6 = (eps_ ** 2 + g_ ** 2 - 1) ** 2 * (eps_ ** 4 + 2 * eps_ ** 2 * g_ ** 2
                                      + 6 * eps_ ** 2 + g_ ** 4 + 6 * g_ ** 2 + 1)
check("W8b", sp.simplify(coeffs[4] - w6) == 0,
      "c4 == W6 formula exactly: %s" % sp.factor(coeffs[4]))


# Reduce a polynomial in (eps, g) modulo g^2 = 1 - eps^2 (the circle).
def reduce_circle(poly):
    p = sp.Poly(sp.expand(poly), g_)
    while p.degree() is not None and p.degree() >= 2:
        q, r = p.div(sp.Poly(g_ ** 2, g_))
        p = sp.Poly(sp.expand(q.as_expr() * (1 - eps_ ** 2) + r.as_expr()), g_)
    return sp.factor(p.as_expr())


# W8c: c5 vanishes on the circle.
check("W8c", reduce_circle(coeffs[5]) == 0,
      "c5 on eps^2+g^2=1 is 0")

# W8d: c6 on the circle is (1024/3)(1-eps^2) >= 0, zero only at eps = +/-1.
c6c = reduce_circle(coeffs[6])
check("W8d", sp.simplify(c6c - sp.Rational(1024, 3) * (1 - eps_ ** 2)) == 0,
      "c6 on eps^2+g^2=1 is (1024/3)(1-eps^2): %s" % c6c)

# W8e: c7, c8 on the circle, same reduction.
c7c = reduce_circle(coeffs[7])
c8c = reduce_circle(coeffs[8])
check("W8e",
      sp.simplify(c7c + sp.Rational(16384, 3) * (1 - eps_ ** 2)) == 0
      and sp.simplify(c8c - sp.Rational(131072, 45) * (1 - eps_ ** 2)
                      * (eps_ ** 2 + 15)) == 0,
      "c7 = -(16384/3)(1-eps^2); c8 = (131072/45)(1-eps^2)(eps^2+15)")

# W8f: numeric cross-check (stdlib only). Partial sum to t^12 at
# (eps, g) = (1/sqrt(2), 1/sqrt(2)), t = 0.05 vs the direct determinant
# from full exponentials.
e0 = 1 / math.sqrt(2)


def lam_num(x, y, e, g, k=1):
    a, b, a2, b2 = zz(x[0]), zz(x[1]), zz(y[0]), zz(y[1])
    tot = 0j
    for (cx, cy, Fx, Fy) in [((a + e * b), (a2 + e * b2), b, b2),
                             ((b + e * a), (b2 + e * a2), a, a2)]:
        cx, cy, Fx, Fy = math.sqrt(k) * cx, math.sqrt(k) * cy, g * Fx, g * Fy
        tot += -(cx - cy) ** 2 / 2 - (Fx - Fy) ** 2 / 2 \
            - 1j * (Fx * (cx + cy) - (cx + cy) * Fy)
    return tot


def det_numeric(t, e, g):
    # rho entries (1/4) exp(t lam); PT permutes; 4x4 determinant by
    # expansion along the first row (stdlib complex arithmetic).
    M = [[0j] * 4 for _ in range(4)]
    for i, x in enumerate(bas):
        for j, y in enumerate(bas):
            M[i][j] = 0.25 * cmath.exp(t * lam_num(x, y, e, g))
    P = [[0j] * 4 for _ in range(4)]
    for i in range(4):
        for j in range(4):
            pi, pj = p_entry(i, j)
            P[i][j] = M[pi][pj]

    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

    d = 0j
    for j in range(4):
        minor = [[P[r][c] for c in range(4) if c != j] for r in range(1, 4)]
        d += (-1) ** j * P[0][j] * det3(minor)
    return d.real


t0 = 0.05
partial = float(sum(coeffs[m].subs({eps_: sp.sqrt(2) / 2, g_: sp.sqrt(2) / 2})
                    * t0 ** m for m in range(13)))
direct = det_numeric(t0, e0, e0)
check("W8f", abs(partial - direct) < 1e-9,
      "partial sum to t^12 = %.9e, direct det = %.9e at (1/sqrt2, 1/sqrt2), t=0.05"
      % (partial, direct))

print()
allok = all(ok for _, ok in results)
print("w6_circle_exact: %s (%d checks)" % ("ALL PASS" if allok else "FAILURES",
                                            len(results)))
sys.exit(0 if allok else 1)
