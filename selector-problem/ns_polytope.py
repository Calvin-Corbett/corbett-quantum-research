"""
Exact rational machinery for the (2,2,2) no-signaling polytope.

Shared foundation for the CM-1 witness. Everything here is Fraction-valued:
there is no tolerance anywhere in this module, and every predicate is a
decidable equality or inequality over Q.

PARAMETERIZATION
----------------
A bipartite box P(a,b|x,y) with binary inputs/outputs satisfying
normalization and two-way no-signaling is determined by 8 free numbers:

    pA[x] = P(a=0|x)          x in {0,1}
    pB[y] = P(b=0|y)          y in {0,1}
    p[x,y] = P(a=0,b=0|x,y)   x,y in {0,1}

from which the full table is reconstructed as

    P(0,0|x,y) = p[x,y]
    P(0,1|x,y) = pA[x] - p[x,y]
    P(1,0|x,y) = pB[y] - p[x,y]
    P(1,1|x,y) = 1 - pA[x] - pB[y] + p[x,y]

Normalization and BOTH no-signaling conditions hold IDENTICALLY in this
chart -- they are not constraints, they are consequences of the chart. That
is the point: it makes the no-signaling polytope the solution set of the 16
POSITIVITY INEQUALITIES ALONE, in 8 variables, hence full-dimensional, and
puts exact vertex enumeration within reach of brute force.

The 16 facets are, for each of the 4 setting pairs (x,y):
    p[x,y] >= 0
    pA[x] - p[x,y] >= 0
    pB[y] - p[x,y] >= 0
    1 - pA[x] - pB[y] + p[x,y] >= 0

VERTEX ENUMERATION
------------------
A vertex of a full-dimensional polytope in R^8 is the unique solution of 8
linearly independent tight facets. We enumerate all C(16,8) = 12870 subsets,
solve each 8x8 system by exact Fraction Gauss-Jordan, discard singular
systems, keep solutions satisfying all 16 inequalities, and dedupe. This is
a complete and exact enumeration, not a sample.

Expected output: exactly 24 vertices -- 16 local deterministic + 8 PR-box
variants (Barrett, Linden, Massar, Pironio, Popescu and Roberts, PRA 71,
022101 (2005), DOI 10.1103/PhysRevA.71.022101). This module PROVES that count rather than assuming it.
"""
from fractions import Fraction as F
from itertools import combinations

IDX = [(x, y) for x in (0, 1) for y in (0, 1)]
# variable order in the 8-vector v
VARS = ["pA0", "pA1", "pB0", "pB1", "p00", "p01", "p10", "p11"]
VPOS = {n: i for i, n in enumerate(VARS)}


def _pv(x, y):
    return VPOS["p%d%d" % (x, y)]


def _pA(x):
    return VPOS["pA%d" % x]


def _pB(y):
    return VPOS["pB%d" % y]


def facets():
    """The 16 positivity facets as (coeffs, const, label): coeffs.v + const >= 0."""
    out = []
    for x, y in IDX:
        for kind in range(4):
            c = [F(0)] * 8
            k = F(0)
            if kind == 0:                      # P(0,0|x,y) >= 0
                c[_pv(x, y)] = F(1)
            elif kind == 1:                    # P(0,1|x,y) >= 0
                c[_pA(x)] = F(1)
                c[_pv(x, y)] = F(-1)
            elif kind == 2:                    # P(1,0|x,y) >= 0
                c[_pB(y)] = F(1)
                c[_pv(x, y)] = F(-1)
            else:                              # P(1,1|x,y) >= 0
                c[_pA(x)] = F(-1)
                c[_pB(y)] = F(-1)
                c[_pv(x, y)] = F(1)
                k = F(1)
            out.append((c, k, (x, y, kind)))
    return out


FACETS = facets()


def box_from_vec(v):
    """8-vector -> full table P[(x,y,a,b)] of Fractions."""
    pA = {0: v[_pA(0)], 1: v[_pA(1)]}
    pB = {0: v[_pB(0)], 1: v[_pB(1)]}
    P = {}
    for x, y in IDX:
        pxy = v[_pv(x, y)]
        P[(x, y, 0, 0)] = pxy
        P[(x, y, 0, 1)] = pA[x] - pxy
        P[(x, y, 1, 0)] = pB[y] - pxy
        P[(x, y, 1, 1)] = 1 - pA[x] - pB[y] + pxy
    return P


def vec_from_box(P):
    """Full table -> 8-vector (assumes normalized + no-signaling)."""
    v = [F(0)] * 8
    for x in (0, 1):
        v[_pA(x)] = P[(x, 0, 0, 0)] + P[(x, 0, 0, 1)]
    for y in (0, 1):
        v[_pB(y)] = P[(0, y, 0, 0)] + P[(0, y, 1, 0)]
    for x, y in IDX:
        v[_pv(x, y)] = P[(x, y, 0, 0)]
    return v


# ---------------------------------------------------------------- exact solve
def solve_exact(A, b):
    """Solve A v = b over Q by Gauss-Jordan. Returns None if singular."""
    n = len(A)
    M = [list(A[i]) + [b[i]] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        M[col], M[piv] = M[piv], M[col]
        pv = M[col][col]
        M[col] = [e / pv for e in M[col]]
        for r in range(n):
            if r != col and M[r][col] != 0:
                f = M[r][col]
                M[r] = [M[r][c] - f * M[col][c] for c in range(n + 1)]
    return [M[i][n] for i in range(n)]


def feasible(v):
    return all(sum(c[i] * v[i] for i in range(8)) + k >= 0 for c, k, _ in FACETS)


def enumerate_vertices():
    """Complete exact vertex enumeration of the (2,2,2) NS polytope."""
    seen = {}
    for combo in combinations(range(16), 8):
        A = [FACETS[i][0] for i in combo]
        b = [-FACETS[i][1] for i in combo]
        v = solve_exact(A, b)
        if v is None or not feasible(v):
            continue
        seen[tuple(v)] = v
    return [list(t) for t in sorted(seen)]


# ---------------------------------------------------------------- classifiers
def is_local_deterministic(P):
    """Every cell 0 or 1: a deterministic local vertex."""
    return all(val in (0, 1) for val in P.values())


def is_pr_variant(P):
    """P = 1/2 on a XOR b = xy + alpha.x + beta.y + gamma, else 0."""
    half = F(1, 2)
    for alpha in (0, 1):
        for beta in (0, 1):
            for gamma in (0, 1):
                ok = True
                for x, y in IDX:
                    par = (x & y) ^ (alpha & x) ^ (beta & y) ^ gamma
                    for a in (0, 1):
                        for b in (0, 1):
                            want = half if (a ^ b) == par else F(0)
                            if P[(x, y, a, b)] != want:
                                ok = False
                if ok:
                    return True
    return False


# ------------------------------------------------------------- exact NS check
def no_signaling_exact(P):
    """Exact two-way no-signaling. Returns (ok, violations)."""
    bad = []
    for x in (0, 1):                       # A marginal must not depend on y
        for a in (0, 1):
            m = {y: P[(x, y, a, 0)] + P[(x, y, a, 1)] for y in (0, 1)}
            if m[0] != m[1]:
                bad.append(("A", x, a, m[0], m[1]))
    for y in (0, 1):                       # B marginal must not depend on x
        for b in (0, 1):
            m = {x: P[(x, y, 0, b)] + P[(x, y, 1, b)] for x in (0, 1)}
            if m[0] != m[1]:
                bad.append(("B", y, b, m[0], m[1]))
    return (not bad), bad


def normalized_exact(P):
    return all(sum(P[(x, y, a, b)] for a in (0, 1) for b in (0, 1)) == 1
               for x, y in IDX)


def nonnegative_exact(P):
    return all(val >= 0 for val in P.values())


# --------------------------------------------------------------- named boxes
def box_local(f, g):
    P = {}
    for x, y in IDX:
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = F(1) if (a == f[x] and b == g[y]) else F(0)
    return P


def box_pr(alpha=0, beta=0, gamma=0):
    P = {}
    for x, y in IDX:
        par = (x & y) ^ (alpha & x) ^ (beta & y) ^ gamma
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = F(1, 2) if (a ^ b) == par else F(0)
    return P


FUNCS = [(0, 0), (0, 1), (1, 0), (1, 1)]
LOCAL_VERTS = [box_local(f, g) for f in FUNCS for g in FUNCS]
PR_VERTS = [box_pr(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
NAMED_VERTS = LOCAL_VERTS + PR_VERTS


def mix(boxes, weights):
    """Exact rational convex combination."""
    assert sum(weights) == 1, "weights must sum to exactly 1"
    assert all(w >= 0 for w in weights), "weights must be nonnegative"
    keys = boxes[0].keys()
    return {k: sum(w * B[k] for w, B in zip(weights, boxes)) for k in keys}


def canon(P):
    """Hashable canonical form for dedup/comparison."""
    return tuple(P[(x, y, a, b)] for x, y in IDX for a in (0, 1) for b in (0, 1))


if __name__ == "__main__":
    total = len(list(combinations(range(16), 8)))
    V = enumerate_vertices()
    print("exact vertex enumeration of the (2,2,2) no-signaling polytope")
    print("  tight-facet subsets examined:  %d" % total)
    print("  distinct vertices found:       %d" % len(V))
    nloc = npr = nother = 0
    found = set()
    for v in V:
        P = box_from_vec(v)
        found.add(canon(P))
        if is_local_deterministic(P):
            nloc += 1
        elif is_pr_variant(P):
            npr += 1
        else:
            nother += 1
    print("  local deterministic:           %d" % nloc)
    print("  PR-box variants:               %d" % npr)
    print("  unclassified:                  %d" % nother)
    named = set(canon(P) for P in NAMED_VERTS)
    print("  matches the 24 hard-coded named vertices: %s"
          % ("YES" if found == named else "NO"))
