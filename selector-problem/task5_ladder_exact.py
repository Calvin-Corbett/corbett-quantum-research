"""
Task-5 adjudication (what axiom L caps) -- EXACT arithmetic.

Exact counterpart of task5_ladder.py. The ladder claims three values that
the ledger records as exact:

    A  classical hidden control        CHSH = 2
    B  hidden entangled control        CHSH = 2 sqrt(2)
    C  sequential joint-state reading  CHSH = 4

A and C are pure probability arithmetic and are computed here over Q.
B involves projectors at pi/4 and lives in Q(sqrt 2); it is computed
symbolically. Nothing here is sampled and nothing is compared to a
tolerance -- the Monte Carlo cross-check in the float version validated
the enumerator, not the value, and the enumerator is now exact.

TWO CORRECTIONS TO THE NO-SIGNALING CHECKS
------------------------------------------
The float version's no-signaling checks do not test no-signaling:

  (i)  `ns_dev` (task5_ladder.py line 72) contains the dead term
       ((0,1)[ha]) * 0, reads the loop variable `p` left over from the
       final (x,y) iteration rather than checking each setting, and is
       never printed or asserted. It is dead code.

  (ii) `marg_dev` (lines 76-79) computes tr(PA[0] rho), which is ALICE's
       marginal, loops over y although PA does not depend on y, and is
       printed as "B marginal deviation from 1/2 across settings".

Both happen to yield 1/2 for the Bell state, so nothing looked wrong. But
the condition that matters -- Bob's marginal is independent of Alice's
SETTING x, and vice versa -- is never evaluated. Being uniform and being
setting-independent are different properties; only the second is
no-signaling, and only the second is what sector B needs.

This file checks setting-independence directly, exactly, and separately
from uniformity. Sector A is the case that separates them: its marginals
are deterministic, not uniform, yet it is no-signaling.
"""
from fractions import Fraction as F

import sympy as sp

SETTINGS = [(x, y) for x in (0, 1) for y in (0, 1)]
HALF = sp.Rational(1, 2)


def chsh(E):
    return E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)]


# ---------------------------------------------------------------- exact NS
def ns_report(P):
    """Exact no-signaling audit of a full box P[(x,y,a,b)].

    Returns (uniform_marginals, setting_independent). These are DIFFERENT
    properties and are reported separately, because the float version
    conflated them.
    """
    uniform = True
    indep = True

    # A's marginal: must not depend on y
    for x in (0, 1):
        for a in (0, 1):
            vals = [sp.nsimplify(sum(P[(x, y, a, b)] for b in (0, 1)))
                    for y in (0, 1)]
            if sp.simplify(vals[0] - vals[1]) != 0:
                indep = False
            if sp.simplify(vals[0] - HALF) != 0:
                uniform = False
    # B's marginal: must not depend on x
    for y in (0, 1):
        for b in (0, 1):
            vals = [sp.nsimplify(sum(P[(x, y, a, b)] for a in (0, 1)))
                    for x in (0, 1)]
            if sp.simplify(vals[0] - vals[1]) != 0:
                indep = False
            if sp.simplify(vals[0] - HALF) != 0:
                uniform = False
    return uniform, indep


# ============================================ A: classical hidden control
def sector_A():
    """Shared lambda, deterministic optimum a = b = 0. Pure rationals."""
    P = {}
    for x, y in SETTINGS:
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = F(1) if (a, b) == (0, 0) else F(0)
    E = {s: sum(F(-1) ** (a + b) * P[(s[0], s[1], a, b)]
                for a in (0, 1) for b in (0, 1)) for s in SETTINGS}
    return P, E


# ============================================ B: hidden entangled control
def sector_B():
    """Hidden Bell pair; local projective measurements at CHSH angles.

    Theory machinery, not part of S: the branch operators still write
    locally, so L holds. Computed exactly in Q(sqrt 2).
    """
    def proj(theta):
        c, s = sp.cos(theta / 2), sp.sin(theta / 2)
        U = sp.Matrix([[c, -s], [s, c]])
        return [sp.simplify(U * sp.Matrix([[1, 0], [0, 0]]) * U.T),
                sp.simplify(U * sp.Matrix([[0, 0], [0, 1]]) * U.T)]

    phip = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    RHO = sp.simplify(phip * phip.T)
    TH = {0: sp.Integer(0), 1: sp.pi / 2}
    PH = {0: sp.pi / 4, 1: -sp.pi / 4}

    P, E = {}, {}
    for x, y in SETTINGS:
        PA = [sp.Matrix(sp.kronecker_product(p, sp.eye(2))) for p in proj(TH[x])]
        PB = [sp.Matrix(sp.kronecker_product(sp.eye(2), p)) for p in proj(PH[y])]
        tot = 0
        for a in (0, 1):
            for b in (0, 1):
                v = sp.simplify(sp.trace(PB[b] * PA[a] * RHO * PA[a]))
                P[(x, y, a, b)] = v
                tot += v
        assert sp.simplify(tot - 1) == 0, "sector B normalization failed"
        E[(x, y)] = sp.simplify(sum((-1) ** (a + b) * P[(x, y, a, b)]
                                    for a in (0, 1) for b in (0, 1)))
    return P, E


# ============================================ C: sequential joint reading
def sector_C():
    """A writes locally; B's probability rule reads the realized A record.

    b = a XOR (x AND y), a uniform. Pure rationals.
    """
    P = {}
    for x, y in SETTINGS:
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = F(1, 2) if b == (a ^ (x & y)) else F(0)
    E = {s: sum(F(-1) ** (a + b) * P[(s[0], s[1], a, b)]
                for a in (0, 1) for b in (0, 1)) for s in SETTINGS}
    return P, E


def show(tag, desc, P, E, expected, expected_str):
    S = sp.simplify(chsh(E))
    uniform, indep = ns_report(P)
    ok = sp.simplify(S - expected) == 0
    print("%s  %-32s CHSH = %-10s  %s"
          % (tag, desc, S, "EXACT MATCH" if ok else "MISMATCH"))
    print("     expected: %s" % expected_str)
    print("     marginals uniform (= 1/2):      %s" % uniform)
    print("     marginals setting-independent:  %s   <- no-signaling" % indep)
    return ok and indep


if __name__ == "__main__":
    print("Task-5 ladder -- EXACT (Fraction for A and C, Q(sqrt 2) for B)")
    print("=" * 68)
    results = []
    PA_, EA_ = sector_A()
    results.append(show("A", "classical hidden control", PA_, EA_,
                        sp.Integer(2), "2 (LOSR / LHV ceiling)"))
    PB_, EB_ = sector_B()
    results.append(show("B", "hidden entangled control", PB_, EB_,
                        2 * sp.sqrt(2), "2*sqrt(2) (Tsirelson, LOSE)"))
    PC_, EC_ = sector_C()
    results.append(show("C", "sequential joint reading", PC_, EC_,
                        sp.Integer(4), "4 (PR box, top semicausal tier)"))
    print("=" * 68)
    print("Ladder: 2 < 2*sqrt(2) < 4, all three satisfying L.")
    print("All values exact and all sectors no-signaling: %s"
          % ("YES" if all(results) else "NO"))
    print()
    print("Note on sector A: its marginals are NOT uniform (a = b = 0")
    print("deterministically), yet they ARE setting-independent, so sector A")
    print("is no-signaling. That is precisely the distinction the float")
    print("version's checks could not draw, since they tested only deviation")
    print("from 1/2. Uniformity is not no-signaling.")
    assert all(results), "a ladder value did not match its exact expectation"
