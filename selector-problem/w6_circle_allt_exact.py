"""W9 — the W6 circle eps^2 + g^2 = 1, separability for ALL t.

Pass 20 settled the circle at leading exact order (W8): det rho_AB^{T_B}
= (1024/3)(1-eps^2) t^6 + O(t^7) > 0 for small t. What stayed open was
separability on the circle for all t. This script closes it.

The determinant has an exact closed form on the circle. Grouping the 24
Leibniz terms of det PT(rho(t)) = (1/256) sum_sigma sgn(sigma)
exp(t S_sigma) by their S value (same L matrix as w6_circle_exact.py,
reduced mod g^2 = 1 - eps^2) gives 13 distinct exponents, and the sum
collapses to

  256 * det PT(rho(t))
    = (1 - e^{-8t})^4 - 16 e^{-16t} [sinh^2(4 eps t) + sin^2(4 g t)]^2.

Positivity for all t > 0 (eps^2 < 1) is then one elementary inequality:
  sinh^2(4 eps t) + sin^2(4 g t) < sinh^2(4 t).
Indeed (1-e^{-8t})^2 / (4 e^{-8t}) = sinh^2(4t), and
  sinh^2(4t) - sinh^2(4 eps t) = sinh(4(1+eps)t) sinh(4(1-eps)t)
  > 16(1-eps^2) t^2 = (4 g t)^2 >= sin^2(4 g t),
using sinh(x) > x for x > 0 and sin^2(x) <= x^2. At eps = +/-1 (g = 0)
both sides are equal and det == 0 identically, the no-feedback control.
Since det PT(rho(t)) > 0 for every t > 0 and the partial transpose of a
two-qubit state has at most one negative eigenvalue (Sanpera, Tarrach &
Vidal, PRA 58, 826 (1998)), PT(rho(t)) has no negative eigenvalue at all,
so rho(t) is separable by the Peres-Horodecki criterion (Peres, PRL 77,
1413 (1996); Horodecki, Horodecki & Horodecki, Phys. Lett. A 223, 1
(1996)) — the same det-PT certificate this note already uses (Augusiak,
Demianowicz & Horodecki, PRA 77, 030301(R) (2008)).

Checks (W9a-W9e): the closed form equals the grouped exponential sum
symbolically; its t^6 coefficient reproduces W8d; it matches the direct
full-exponential determinant numerically; the positivity inequality and
det > 0 hold on a grid. The inequality itself is proved in
mediator-axioms.md sec. 4b, not here — the script checks the closed form
it rests on.
"""
import cmath
import math
import sys

import sympy as sp
from itertools import permutations

eps_, g_, t_ = sp.symbols("epsilon g t", real=True)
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


def reduce_circle(poly):
    p = sp.Poly(sp.expand(poly), g_)
    while p.degree() is not None and p.degree() >= 2:
        q, r = p.div(sp.Poly(g_ ** 2, g_))
        p = sp.Poly(sp.expand(q.as_expr() * (1 - eps_ ** 2) + r.as_expr()), g_)
    return sp.expand(p.as_expr())


# Group the 24 Leibniz terms by their S value on the circle.
terms = {}
for sigma in permutations(range(4)):
    inv = sum(1 for a in range(4) for b in range(a + 1, 4) if sigma[a] > sigma[b])
    sgn = -1 if inv % 2 else 1
    s = 0
    for i in range(4):
        pi, pj = p_entry(i, sigma[i])
        s += L[pi][pj]
    key = sp.simplify(reduce_circle(s))
    terms[key] = terms.get(key, 0) + sgn

lhs = sum(n * sp.exp(t_ * sp.sympify(s)) for s, n in terms.items())
u = sp.sinh(4 * eps_ * t_) ** 2 + sp.sin(4 * g_ * t_) ** 2
rhs = (1 - sp.exp(-8 * t_)) ** 4 - 16 * sp.exp(-16 * t_) * u ** 2

# W9a: closed form == grouped exponential sum, symbolically.
diff = sp.simplify(sp.expand(lhs - rhs.rewrite(sp.exp)))
check("W9a", diff == 0,
      "closed form == grouped sum on the circle: diff = %s" % diff)

# W9b: t^6 coefficient reproduces W8d.
rhs_circ = rhs.subs(g_, sp.sqrt(1 - eps_ ** 2))
c6 = sp.expand(sp.series(rhs_circ, t_, 0, 7).removeO()).coeff(t_, 6)
check("W9b",
      sp.simplify(c6 - sp.Rational(1024, 3) * (1 - eps_ ** 2) * 256) == 0,
      "t^6 coeff is (1024/3)(1-eps^2)*256: %s" % sp.simplify(c6))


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
    M = [[0.25 * cmath.exp(t * lam_num(x, y, e, g)) for y in bas] for x in bas]
    P = [[M[p_entry(i, j)[0]][p_entry(i, j)[1]] for j in range(4)]
         for i in range(4)]

    def det3(m):
        return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1])
                - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
                + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))

    d = 0j
    for j in range(4):
        minor = [[P[r][c] for c in range(4) if c != j] for r in range(1, 4)]
        d += (-1) ** j * P[0][j] * det3(minor)
    return d.real


def det_closed(t, e, g):
    s = math.sinh(4 * e * t) ** 2 + math.sin(4 * g * t) ** 2
    return ((1 - math.exp(-8 * t)) ** 4 - 16 * math.exp(-16 * t) * s ** 2) / 256


# W9c: closed form vs direct determinant on a grid.
worst = 0.0
for e in [0.0, 0.3, 1 / math.sqrt(2), 0.9, 0.99]:
    g = math.sqrt(1 - e * e)
    for t in [0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 5.0]:
        worst = max(worst, abs(det_numeric(t, e, g) - det_closed(t, e, g)))
check("W9c", worst < 1e-12,
      "closed form vs direct det, max |diff| over 35 points: %.3e" % worst)

# W9d: the positivity inequality, numeric spot-check.
worst_gap = None
for e in [0.0, 0.3, 1 / math.sqrt(2), 0.9, 0.99]:
    g = math.sqrt(1 - e * e)
    for t in [0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 5.0, 20.0]:
        gap = math.sinh(4 * t) ** 2 \
            - (math.sinh(4 * e * t) ** 2 + math.sin(4 * g * t) ** 2)
        worst_gap = gap if worst_gap is None else min(worst_gap, gap)
check("W9d", worst_gap > 0,
      "min sinh^2(4t) - [sinh^2(4et)+sin^2(4gt)] on grid: %.3e" % worst_gap)

# W9e: det > 0 on the circle grid (eps^2 < 1); det == 0 at eps = 1.
dmin = min(det_closed(t, e, math.sqrt(1 - e * e))
           for e in [0.0, 0.3, 1 / math.sqrt(2), 0.9, 0.99]
           for t in [0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 5.0])
d_edge = det_closed(1.0, 1.0, 0.0)
check("W9e", dmin > 0 and abs(d_edge) < 1e-15,
      "min det on circle grid: %.3e; det at eps=1, t=1: %.1e"
      % (dmin, d_edge))

print()
allok = all(ok for _, ok in results)
print("w6_circle_allt_exact: %s (%d checks)"
      % ("ALL PASS" if allok else "FAILURES", len(results)))
sys.exit(0 if allok else 1)
