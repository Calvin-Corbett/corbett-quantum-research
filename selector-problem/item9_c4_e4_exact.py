"""
Item 9 audit, part 1 -- C4 and E4 promoted from single-point Monte Carlo
to exact validation over the full parameter range.

What C4/E4 were
---------------
`adaptive_reduction.py` C4 and `randomized_adaptive.py` E4 validate the
exact tree enumerator (`enumerate_dist` / `enum_det`) against trajectory
Monte Carlo -- but only at ONE parameter point: prep angle pi/8,
dephasing q = 1/2, fixed bases (Z, pi/4, X), N = 2e5. The enumerator is
what C1-C3 / E1 / E3 rely on, so C4/E4 are the only evidence the
enumerator itself is right -- and a single-point MC check inherits the
item-9 doubt: a bug that only shows away from the sampled point is
invisible to it.

What this file does (own calculation; sympy exact; no repo code run)
--------------------------------------------------------------------
The protocol, in the originals' notation: prep psi0 = cos a |0> +
sin a |1>; E1 = dephasing channel q; M1 = Z -> k1; M2 = basis angle
theta_{k1} (deterministic) or g(k1, c) (randomized, coin c ~ mu) -> k2;
E2 = dephasing q; M3 = X -> k3.

A. Closed form, derived by hand (see item9-c4-e4-audit.md) and proved
   here against an independent implementation path -- the direct
   Kraus/Luders computation, which never diagonalizes anything, for
   symbolic (a, q, t0, t1):
       P(k1,k2,k3) = Pz(k1) * Pt(k2|k1) * P3(k3|k1,k2)
       Pz(0) = cos^2 a,  Pz(1) = sin^2 a
       Pt(0|0) = cos^2(t/2), Pt(1|0) = sin^2(t/2),
       Pt(0|1) = sin^2(t/2), Pt(1|1) = cos^2(t/2)   (t = theta_{k1})
       P3(k3|k1,k2) = 1/2 + (-1)^(k2+k3) (1-2q) sin(theta_{k1}) / 2
   Check A: closed form == direct Kraus path, difference identically 0
   in (a, q, t0, t1). Normalization sum P = 1 identically.

B. Exact branch-tree enumerator (own reimplementation of the spectral
   jump logic, sympy exact eigendecomposition, all branches kept) vs
   the closed form, on an exact grid spanning the parameter range --
   including the degenerate endpoints q = 0, q = 1 (pure channel
   output; one zero eigenvalue) and theta = 0. All differences
   exactly 0. This is what the single-point MC could not do.

C. Same for the randomized case (E4): closed form with the coin
   table g and mu, exact enumerator vs closed form on a grid over
   (a, q, mu). All differences exactly 0.

D. Sabotage controls, with their difference functions evaluated across
   the q range (support, not sampled points):
     S1  drop the smaller E2 eig-branch (keep max-weight only).
     S2  E2 uses q/2 instead of q.
     S3  E2 uses 1-q instead of q. At the repo's point q = 1/2 this
         sabotage is EXACTLY invisible (the two channels coincide
         there), so C4/E4 as shipped could never see it; away from
         q = 1/2 it fires with TVD proportional to |1 - 2q|.
         This is the item-9 blind spot, exhibited, not hypothesized.
   For each sabotage the exact TVD against the closed form is tabulated
   over q in {0, 1/4, 1/2, 3/4, 1}; S1/S2/S3 are asserted nonzero on
   their support intervals and S3 is asserted exactly zero at q = 1/2.

Exit code 0 iff every check passes. Prints a summary table.
"""
import sys
import sympy as sp
from itertools import product

I2 = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Y = sp.Matrix([[0, -sp.I], [sp.I, 0]])
Z = sp.Matrix([[1, 0], [0, -1]])

a, q, t0, t1 = sp.symbols("a q t0 t1", real=True)
HIST = [(k1, k2, k3) for k1 in (0, 1) for k2 in (0, 1) for k3 in (0, 1)]


def proj(theta, k):
    """Projector onto the k-th vector of the basis at angle theta."""
    return (I2 + (-1) ** k * (sp.sin(theta) * X + sp.cos(theta) * Z)) / 2


def dephase(rho, qq):
    return (1 - qq) * rho + qq * (Z * rho * Z)


def closed_form(k1, k2, k3, th):
    """th: dict {0: theta_0, 1: theta_1}. Symbolic in (a, q, t0, t1)."""
    t = th[k1]
    pz = sp.cos(a) ** 2 if k1 == 0 else sp.sin(a) ** 2
    if k1 == 0:
        pt = sp.cos(t / 2) ** 2 if k2 == 0 else sp.sin(t / 2) ** 2
    else:
        pt = sp.sin(t / 2) ** 2 if k2 == 0 else sp.cos(t / 2) ** 2
    p3 = sp.Rational(1, 2) + (-1) ** (k2 + k3) * (1 - 2 * q) * sp.sin(t) / 2
    return sp.simplify(pz * pt * p3)


def direct_kraus2(k1, k2, k3, th):
    psi0 = sp.Matrix([sp.cos(a), sp.sin(a)])
    rho0 = psi0 * psi0.T
    rho1 = dephase(rho0, q)
    pz = (I2 + (-1) ** k1 * Z) / 2
    inner = proj(th[k1], k2) * pz * rho1 * pz * proj(th[k1], k2)
    rho_c = dephase(inner, q)
    px = (I2 + (-1) ** k3 * X) / 2
    return sp.simplify(sp.trace(px * rho_c))


_SPEC_CACHE = {}


def spectral_branches(rho):
    """Exact spectral decomposition of a 2x2 Hermitian sympy matrix.
    Returns [(weight, pure-state density matrix)] with all branches
    kept (weight exactly 0 dropped). Own implementation. Results are
    memoized: the E1 decomposition depends only on (alpha, q) and the
    E2 decomposition only on (theta, k2, q), so the grid reuses a few
    dozen decompositions instead of recomputing hundreds."""
    rho = sp.simplify(rho)
    key = (rho[0, 0], rho[0, 1], rho[1, 1])
    if key in _SPEC_CACHE:
        return _SPEC_CACHE[key]
    branches = _spectral_branches_uncached(rho)
    _SPEC_CACHE[key] = branches
    return branches


def _spectral_branches_uncached(rho):
    assert rho == rho.H, "not Hermitian"
    a11, a12 = rho[0, 0], rho[0, 1]
    a22 = rho[1, 1]
    m = (a11 + a22) / 2
    disc = sp.sqrt(((a11 - a22) / 2) ** 2 + sp.Abs(a12) ** 2)
    branches = []
    for lam, sgn in ((m + disc, 1), (m - disc, -1)):
        lam = sp.simplify(lam)
        if lam == 0:
            continue
        if disc == 0:
            # rho = m * I: any orthonormal basis diagonalizes it.
            v = sp.Matrix([1, 0]) if sgn == 1 else sp.Matrix([0, 1])
        elif a12 != 0:
            # eigenvector of [[a11, a12],[conj(a12), a22]] for lam:
            # (a12, lam - a11), normalized exactly.
            v = sp.Matrix([a12, lam - a11])
            n = sp.sqrt(sp.simplify((v.H * v)[0]))
            v = sp.simplify(v / n)
        else:
            # diagonal matrix: lam is a11 or a22.
            v = sp.Matrix([1, 0]) if lam == a11 else sp.Matrix([0, 1])
        # verify eigenpair exactly
        assert sp.simplify(rho * v - lam * v) == sp.zeros(2, 1), \
            f"eigenpair failed: lam={lam}"
        branches.append((lam, sp.simplify(v * v.H)))
    # completeness: sum of weighted branches == rho
    tot = sum((w * s for w, s in branches), sp.zeros(2, 2))
    assert sp.simplify(tot - rho) == sp.zeros(2, 2), "spectral sum != rho"
    return branches


def enum_exact(th, qq, av, sabotage=None):
    """Exact branch-tree enumerator (own reimplementation of the
    spectral-jump logic). th: {0: theta0, 1: theta1} exact values;
    qq: dephasing strength (exact); av: prep angle (exact).
    sabotage: None | 'drop-small' | 'half-q' | 'one-minus-q' (E2 only)."""
    psi0 = sp.Matrix([sp.cos(av), sp.sin(av)])
    rho0 = psi0 * psi0.T
    dist = {}
    for w1, r1 in spectral_branches(dephase(rho0, qq)):
        for k1 in (0, 1):
            pz = (I2 + (-1) ** k1 * Z) / 2
            q1 = sp.simplify(sp.trace(pz * r1))
            if q1 == 0:
                continue
            ra = sp.simplify(pz * r1 * pz / q1)
            for k2 in (0, 1):
                p2m = proj(th[k1], k2)
                q2 = sp.simplify(sp.trace(p2m * ra))
                if q2 == 0:
                    continue
                rb = sp.simplify(p2m * ra * p2m / q2)
                qq2 = qq
                if sabotage == "half-q":
                    qq2 = qq / 2
                elif sabotage == "one-minus-q":
                    qq2 = 1 - qq
                brs = spectral_branches(dephase(rb, qq2))
                if sabotage == "drop-small" and len(brs) > 1:
                    brs = [max(brs, key=lambda b: b[0])]
                for w3, r3 in brs:
                    for k3 in (0, 1):
                        px = (I2 + (-1) ** k3 * X) / 2
                        q3 = sp.simplify(sp.trace(px * r3))
                        h = (k1, k2, k3)
                        dist[h] = dist.get(h, 0) + sp.simplify(w1 * q1 * q2 * w3 * q3)
    for h in HIST:
        dist.setdefault(h, sp.Integer(0))
    return dist


def tvd(d1, d2):
    return sp.simplify(sum(abs(d1[h] - d2[h]) for h in HIST) / 2)


failures = []


def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}" + (f" -- {detail}" if detail else ""))
    if not cond:
        failures.append(name)


# ---------------------------------------------------------------- A
print("== A. closed form vs direct Kraus path (symbolic, general a,q,t0,t1) ==")
th_sym = {0: t0, 1: t1}
worst_a = 0
for h in HIST:
    d = sp.trigsimp(sp.simplify(closed_form(*h, th_sym) - direct_kraus2(*h, th_sym)))
    if d != 0:
        worst_a = d
        break
check("A1 closed form == direct Kraus path, all 8 histories, identically in (a,q,t0,t1)",
      worst_a == 0, f"residual {worst_a}")
norm = sp.trigsimp(sum(closed_form(*h, th_sym) for h in HIST) - 1)
check("A2 closed form normalized identically", norm == 0, f"residual {norm}")

# repo point, exact numbers
th_repo = {0: sp.pi / 2, 1: sp.pi / 4}
cf_repo = {h: sp.simplify(closed_form(*h, {0: sp.pi / 2, 1: sp.pi / 4}).subs({a: sp.pi / 8, q: sp.Rational(1, 2)})) for h in HIST}
print("    repo-point closed form (a=pi/8, q=1/2, t0=pi/2, t1=pi/4):")
for h in HIST:
    print(f"      P{h} = {cf_repo[h]} = {sp.N(cf_repo[h], 6)}")
check("A3 repo-point cells sum to 1 exactly",
      sp.simplify(sum(cf_repo.values()) - 1) == 0)

# ---------------------------------------------------------------- B
print("== B. exact branch enumerator vs closed form, exact grid ==")
alphas = [sp.pi / 8, sp.pi / 6, sp.pi / 4]
qs = [sp.Integer(0), sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)]
thetas = [sp.Integer(0), sp.pi / 4, sp.pi / 2]
n_b = 0
bad_b = []
for av, qq, tt0, tt1 in product(alphas, qs, thetas, thetas):
    if n_b % 25 == 0:
        print(f"    ... B grid point {n_b}", flush=True)
    th = {0: tt0, 1: tt1}
    enum = enum_exact(th, qq, av)
    for h in HIST:
        cf = sp.simplify(closed_form(*h, th).subs({a: av, q: qq}))
        if sp.simplify(enum[h] - cf) != 0:
            bad_b.append((av, qq, tt0, tt1, h, enum[h], cf))
    n_b += 1
check(f"B1 branch enumerator == closed form on {n_b} exact grid points x 8 histories",
      not bad_b, f"{len(bad_b)} mismatches, first: {bad_b[:1]}")

# ---------------------------------------------------------------- C (randomized / E4)
print("== C. randomized case (E4): exact enumerator vs closed form ==")
G = {(0, 0): sp.pi / 2, (0, 1): sp.pi / 4, (1, 0): sp.pi / 4, (1, 1): sp.Integer(0)}
MU = {0: sp.Rational(7, 10), 1: sp.Rational(3, 10)}


def closed_form_rand(h, mu):
    k1 = h[0]
    return sum(mu[c] * closed_form(h[0], h[1], h[2], {0: G[(k1, c)], 1: G[(k1, c)]})
               for c in (0, 1))


def enum_rand(mu, qq, av):
    dist = {}
    for c in (0, 1):
        th = {0: G[(0, c)], 1: G[(1, c)]}
        d = enum_exact(th, qq, av)
        for h in HIST:
            dist[h] = dist.get(h, 0) + mu[c] * d[h]
    return dist


n_c = 0
bad_c = []
for av, qq, mu1 in product([sp.pi / 8, sp.pi / 6, sp.pi / 4],
                           [sp.Integer(0), sp.Rational(1, 4), sp.Rational(1, 2),
                            sp.Rational(3, 4), sp.Integer(1)],
                           [sp.Rational(1, 5), sp.Rational(3, 10), sp.Rational(1, 2)]):
    mu = {0: 1 - mu1, 1: mu1}
    if n_c % 15 == 0:
        print(f"    ... C grid point {n_c}", flush=True)
    enum = enum_rand(mu, qq, av)
    for h in HIST:
        cf = sp.simplify(closed_form_rand(h, mu).subs({a: av, q: qq}))
        if sp.simplify(enum[h] - cf) != 0:
            bad_c.append((av, qq, mu1, h))
    n_c += 1
check(f"C1 randomized enumerator == closed form on {n_c} exact grid points x 8 histories",
      not bad_c, f"{len(bad_c)} mismatches, first: {bad_c[:1]}")

# ---------------------------------------------------------------- D (sabotages)
print("== D. sabotage controls: exact TVD vs closed form across q ==")
av_repo, th_r = sp.pi / 8, {0: sp.pi / 2, 1: sp.pi / 4}
print("    q      S1 drop-small   S2 half-q      S3 one-minus-q")
rows = {}
for qq in qs:
    cf = {h: sp.simplify(closed_form(*h, th_r).subs({a: av_repo, q: qq})) for h in HIST}
    row = {}
    for sab in ("drop-small", "half-q", "one-minus-q"):
        enum = enum_exact(th_r, qq, av_repo, sabotage=sab)
        row[sab] = sp.simplify(tvd(enum, cf))
    rows[qq] = row
    print(f"    {str(qq):>4}   {str(row['drop-small']):>12}   {str(row['half-q']):>12}   {str(row['one-minus-q']):>12}")
check("D1 S1 (drop small E2 branch) fires for every q in (0,1)",
      all(rows[qq]["drop-small"] != 0 for qq in
          [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4)])
      and rows[sp.Integer(0)]["drop-small"] == 0
      and rows[sp.Integer(1)]["drop-small"] == 0,
      "support (0,1); silent at the pure endpoints q=0,1 where there is no small branch")
check("D2 S2 (E2 uses q/2) fires for every q in (0,1]",
      all(rows[qq]["half-q"] != 0 for qq in
          [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(3, 4), sp.Integer(1)])
      and rows[sp.Integer(0)]["half-q"] == 0,
      "support (0,1]; silent only at q=0 where E2 is the identity either way")
check("D3 S3 (E2 uses 1-q) is EXACTLY ZERO at the repo point q=1/2",
      rows[sp.Rational(1, 2)]["one-minus-q"] == 0,
      "the shipped C4/E4 MC check at q=1/2 cannot see this sabotage at all")
check("D4 S3 fires everywhere else in [0,1]",
      all(rows[qq]["one-minus-q"] != 0 for qq in
          [sp.Integer(0), sp.Rational(1, 4), sp.Rational(3, 4), sp.Integer(1)]),
      "TVD proportional to |1-2q|; maximal at the endpoints")
# S3 TVD closed form: |dP| per history = |2q-1| * Pz * Pt * |sin t|,
# summed over k3 (factor 2) and halved by the TVD: TVD = |2q-1| * sum_k1 Pz(k1)|sin t_k1|.
# At q=1/4: TVD = (1/2) * (cos^2(pi/8) * 1 + sin^2(pi/8) * sqrt(2)/2).
tvd_s3 = rows[sp.Rational(1, 4)]["one-minus-q"]
expect_s3 = sp.Rational(1, 2) * (sp.cos(av_repo) ** 2 * abs(sp.sin(th_r[0])) +
                                 sp.sin(av_repo) ** 2 * abs(sp.sin(th_r[1])))
check("D5 S3 TVD at q=1/4 equals |2q-1| * sum_k1 Pz(k1)|sin t_k1| (exact)",
      sp.simplify(tvd_s3 - expect_s3) == 0,
      f"TVD = {tvd_s3}, expected {expect_s3}")

print()
if failures:
    print(f"FAILED: {len(failures)} check(s): {failures}")
    sys.exit(1)
print("ALL CHECKS PASS")
