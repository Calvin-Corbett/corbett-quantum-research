"""
Theorem CM-1 (ordered-box universality) -- EXACT witness, v3.

Supersedes the floating-point regression suite in ns_box_universality.py
(which is retained: Part A transcribes its expression as a reference).
Three changes of status, in increasing order of importance:

  (1) ARITHMETIC. Every probability is a Fraction. Every predicate is an
      exact equality or inequality over Q. There is no tolerance in this
      file and no seeded randomness. Where the old suite reported
      "U1 = 3.9e-17 < 1e-12, PASS" this one reports a decided proposition.

  (2) COVERAGE. The old suite tested 26 hand-picked targets. This one
      proves the construction for EVERY no-signaling box, by running it on
      free symbols over the 8-parameter chart of the polytope (Part D).
      The 24 vertices are additionally enumerated from the facet
      description rather than hard-coded (ns_polytope.py).

  (3) CONTENT -- the substantive change. The old construct() computed

          Q[x,y,a,b] = pa * (P[x,y,a,b] / pa)

      in which pa cancels algebraically. Q was therefore identically P,
      and the headline metric U1 = max|Q - P| measured nothing but the
      IEEE-754 round-trip error of x*(y/x). Porting that expression to
      Fraction would yield a flawless U1 = 0 that establishes nothing.
      Exact arithmetic does not repair a vacuous check; it exposes one.

      What the construction actually asserts, and what is checked here:

        S1  qA(a|x) := sum_b P(a,b|x,y0)  is well defined -- i.e. the
            right-hand side does not depend on the reference setting y0.
            THIS IS THE LOAD-BEARING STEP. It is exactly the one-way
            no-signaling hypothesis, and it is what licenses A to sample
            its outcome before B's setting exists.

        S2  qB(b|a,x,y) := P(a,b|x,y) / qA(a|x)  is a genuine conditional
            probability distribution: nonnegative, and summing to 1 over b
            for every (a,x,y) with qA(a|x) > 0. A sequential realization
            requires B's rule to BE a probability rule; if the quotient
            failed to normalize there would be no realization, whatever
            the product happened to equal.

        S3  qA(a|x) * qB(b|a,x,y) = P(a,b|x,y), recovering the target.
            Bookkeeping, given S1 and S2.

      S3 alone is a tautology. S1 and S2 carry the theorem.

  (4) NEGATIVE CONTROL. A suite that only ever sees valid inputs cannot
      distinguish "the construction works" from "the checker always says
      yes". Part C feeds SIGNALING boxes and requires rejection at S1.

Structure
---------
  A  vacuity demonstration: the old metric on a signaling box
  B  exact verification on all 24 enumerated vertices + rational mixtures
  C  negative controls: signaling boxes must be rejected at S1
  D  symbolic universality over the whole polytope (the actual theorem)
  E  the Tsirelson box exactly, in Q(sqrt 2)

Depends on ns_polytope.py. sympy is required for Parts D and E only.
"""
from fractions import Fraction as F

import ns_polytope as NS
from ns_polytope import IDX

Y0 = 0   # reference setting used to define A's marginal


# ============================================================ the construction
class Rejected(Exception):
    """The construction does not apply to this box, with a reason."""


def realize(P, y0=Y0, strict=True):
    """Build the sequential A<B realization of P, exactly.

    Returns (qA, qB, report). Raises Rejected if S1 or S2 fails.

    qA[(x,a)]        -- A's rule. Note the key has NO y index: that is the
                        structural content of one-way causality, and S1 is
                        what makes it legitimate.
    qB[(x,y,a,b)]    -- B's rule, reading the realized record (x,a) and its
                        own local setting y.
    """
    report = {"S1_checked": 0, "S2_checked": 0, "zero_support": []}

    # ---- S1: A's marginal is well defined, i.e. independent of y ----------
    qA = {}
    for x in (0, 1):
        for a in (0, 1):
            qA[(x, a)] = sum(P[(x, y0, a, b)] for b in (0, 1))
    for x in (0, 1):
        for a in (0, 1):
            for y in (0, 1):
                got = sum(P[(x, y, a, b)] for b in (0, 1))
                report["S1_checked"] += 1
                if got != qA[(x, a)]:
                    raise Rejected(
                        "S1 failed: sum_b P(a=%d,b|x=%d,y=%d) = %s but the "
                        "y=%d reference gives %s -- B signals to A, so A "
                        "cannot sample before y exists"
                        % (a, x, y, got, y0, qA[(x, a)]))

    # ---- S2: B's rule is a probability distribution ------------------------
    qB = {}
    for x, y in IDX:
        for a in (0, 1):
            pa = qA[(x, a)]
            if pa == 0:
                # Zero-support branch. One-way no-signaling plus
                # nonnegativity force every corresponding target cell to
                # vanish; the conditional is then unconstrained. We verify
                # the forcing rather than assume it, and adopt the uniform
                # convention so that qB is a total function.
                for yy in (0, 1):
                    for b in (0, 1):
                        if P[(x, yy, a, b)] != 0:
                            raise Rejected(
                                "zero-support violation: qA(%d|%d)=0 but "
                                "P(%d,%d|%d,%d)=%s" % (a, x, a, b, x, yy,
                                                       P[(x, yy, a, b)]))
                if (x, a) not in report["zero_support"]:
                    report["zero_support"].append((x, a))
                for b in (0, 1):
                    qB[(x, y, a, b)] = F(1, 2)
                continue
            for b in (0, 1):
                qB[(x, y, a, b)] = P[(x, y, a, b)] / pa
            if strict:
                report["S2_checked"] += 1
                tot = sum(qB[(x, y, a, b)] for b in (0, 1))
                if tot != 1:
                    raise Rejected("S2 failed: sum_b qB(b|a=%d,x=%d,y=%d) = %s"
                                   % (a, x, y, tot))
                for b in (0, 1):
                    if qB[(x, y, a, b)] < 0:
                        raise Rejected("S2 failed: qB(%d|%d,%d,%d) = %s < 0"
                                       % (b, a, x, y, qB[(x, y, a, b)]))
    return qA, qB, report


def recombine(qA, qB):
    """S3: the realized box, built from the two rules independently."""
    return {(x, y, a, b): qA[(x, a)] * qB[(x, y, a, b)]
            for x, y in IDX for a in (0, 1) for b in (0, 1)}


def verify(P):
    """Full exact verification. Returns a report dict; raises on failure."""
    qA, qB, report = realize(P)
    Q = recombine(qA, qB)
    report["S3_exact"] = all(Q[k] == P[k] for k in P)
    if not report["S3_exact"]:
        raise Rejected("S3 failed: recombination does not reproduce the target")
    # structural: qA has no y index at all, by type. Record the fact.
    report["qA_is_y_free"] = all(len(k) == 2 for k in qA)
    return report


# ================================================== A. vacuity demonstration
def old_construct(P):
    """The v2 expression, transcribed. pa cancels; this is the identity map."""
    Q = {}
    for x in (0, 1):
        for a in (0, 1):
            pa = sum(P[(x, Y0, a, b)] for b in (0, 1))
            if pa == 0:
                continue
            for y in (0, 1):
                for b in (0, 1):
                    Q[(x, y, a, b)] = pa * (P[(x, y, a, b)] / pa)
    return Q


def signaling_box():
    """a = y deterministically, b = 0. B signals to A: blatantly not NS."""
    P = {}
    for x, y in IDX:
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = F(1) if (a == y and b == 0) else F(0)
    return P


def part_A():
    print("A  vacuity of the v2 headline metric")
    P = signaling_box()
    ok, bad = NS.no_signaling_exact(P)
    print("   target: a = y, b = 0.  no-signaling? %s (%d violations)"
          % (ok, len(bad)))
    Q = old_construct(P)
    u1 = max(abs(Q[k] - P[k]) for k in Q)
    print("   v2 metric U1 = max|Q - P| on this SIGNALING box: %s" % u1)
    print("   -> U1 = 0 exactly. The v2 construction is the identity map, so")
    print("      its headline metric passes on inputs the theorem excludes.")
    print("      (v2's separate NS residual U2 does catch this box -- but U2")
    print("       tests the HYPOTHESIS, not the realization. The realization")
    print("       claim, S2, was never checked at all.)")
    try:
        verify(P)
        print("   v3 verdict: ACCEPTED  <-- would be a bug")
    except Rejected as e:
        print("   v3 verdict: REJECTED at S1.")
        print("      %s" % str(e).split(" -- ")[0])
    print()


# ============================== B. exact verification on the enumerated polytope
def part_B():
    print("B  exact verification, all enumerated vertices and rational mixtures")
    verts = [NS.box_from_vec(v) for v in NS.enumerate_vertices()]
    print("   vertices enumerated from the facet description: %d" % len(verts))

    nzero = 0
    for P in verts:
        assert NS.nonnegative_exact(P) and NS.normalized_exact(P)
        rep = verify(P)
        nzero += len(rep["zero_support"])
    print("   all %d vertices: S1 exact, S2 exact, S3 exact       PASS" % len(verts))
    print("   zero-support branches encountered and forced:  %d" % nzero)

    # Exact rational mixtures. No RNG: fixed rational weight patterns.
    mixes = []
    n = len(verts)
    mixes.append(("barycentre", NS.mix(verts, [F(1, n)] * n)))
    w = [F(0)] * n
    w[0], w[16], w[23] = F(1, 2), F(1, 3), F(1, 6)
    mixes.append(("sparse 1/2,1/3,1/6", NS.mix(verts, w)))
    w = [F(k + 1) for k in range(n)]
    s = sum(w)
    mixes.append(("ramp k/(sum k)", NS.mix(verts, [wi / s for wi in w])))
    w = [F(0)] * n
    w[16], w[17] = F(3, 7), F(4, 7)
    mixes.append(("PR-only 3/7,4/7", NS.mix(verts, w)))
    for name, P in mixes:
        ok, _ = NS.no_signaling_exact(P)
        assert ok, name
        verify(P)
    print("   %d exact rational mixtures (incl. barycentre):      PASS" % len(mixes))
    print()


# ================================================== C. negative controls
def part_C():
    print("C  negative controls -- signaling boxes must be REJECTED at S1")
    cases = []
    cases.append(("a = y, b = 0 (B->A signaling)", signaling_box()))

    P = {}                                   # A's marginal drifts with y
    for x, y in IDX:
        pa0 = F(1, 2) + (F(1, 4) if y == 1 else F(0))
        P[(x, y, 0, 0)] = pa0
        P[(x, y, 0, 1)] = F(0)
        P[(x, y, 1, 0)] = F(1) - pa0
        P[(x, y, 1, 1)] = F(0)
    cases.append(("P(a=0|x) shifts by 1/4 with y", P))

    P = dict(NS.box_pr())                    # PR box perturbed off the NS set
    P[(0, 1, 0, 0)] += F(1, 100)
    P[(0, 1, 1, 1)] -= F(1, 100)
    cases.append(("PR box + 1/100 signaling perturbation", P))

    allfired = True
    for name, P in cases:
        ok, bad = NS.no_signaling_exact(P)
        try:
            verify(P)
            verdict = "ACCEPTED  <-- FAIL, control did not fire"
            allfired = False
        except Rejected:
            verdict = "REJECTED at S1  OK"
        print("   %-42s NS=%-5s  %s" % (name, ok, verdict))
    assert allfired, "a negative control failed to fire"
    print("   (no NS input reaches an S2 failure: S1 => S2 is the theorem)")
    print()


# ========================== D. symbolic universality over the whole polytope
def part_D():
    print("D  symbolic universality -- the theorem, not a sample")
    try:
        import sympy as sp
    except ImportError:
        print("   sympy not available; skipped")
        return

    pA = sp.symbols("pA0 pA1")
    pB = sp.symbols("pB0 pB1")
    p = {(x, y): sp.Symbol("p%d%d" % (x, y)) for x, y in IDX}

    # a free point of the 8-parameter chart IS a generic no-signaling box
    P = {}
    for x, y in IDX:
        P[(x, y, 0, 0)] = p[(x, y)]
        P[(x, y, 0, 1)] = pA[x] - p[(x, y)]
        P[(x, y, 1, 0)] = pB[y] - p[(x, y)]
        P[(x, y, 1, 1)] = 1 - pA[x] - pB[y] + p[(x, y)]

    # S1, symbolically: A's marginal is y-free
    s1 = []
    for x in (0, 1):
        for a in (0, 1):
            vals = [sp.simplify(sum(P[(x, y, a, b)] for b in (0, 1)))
                    for y in (0, 1)]
            s1.append(sp.simplify(vals[0] - vals[1]) == 0)
    print("   S1  sum_b P(a,b|x,y) is independent of y, identically: %s"
          % ("PROVED" if all(s1) else "FAILED"))

    qA = {(x, a): sp.simplify(sum(P[(x, Y0, a, b)] for b in (0, 1)))
          for x in (0, 1) for a in (0, 1)}
    qB = {(x, y, a, b): sp.simplify(P[(x, y, a, b)] / qA[(x, a)])
          for x, y in IDX for a in (0, 1) for b in (0, 1)}

    # S2, symbolically: normalization of B's rule
    s2 = []
    for x, y in IDX:
        for a in (0, 1):
            tot = sp.simplify(sum(qB[(x, y, a, b)] for b in (0, 1)))
            s2.append(sp.simplify(tot - 1) == 0)
    print("   S2  sum_b qB(b|a,x,y) = 1 identically (where qA > 0):    %s"
          % ("PROVED" if all(s2) else "FAILED"))
    print("       qB >= 0 follows pointwise from P >= 0 and qA > 0; it is an")
    print("       implication between the facet inequalities, not an identity.")

    # S3, symbolically
    s3 = all(sp.simplify(qA[(x, a)] * qB[(x, y, a, b)] - P[(x, y, a, b)]) == 0
             for x, y in IDX for a in (0, 1) for b in (0, 1))
    print("   S3  qA * qB = P identically:                            %s"
          % ("PROVED" if s3 else "FAILED"))
    print("   => the construction realizes EVERY point of the (2,2,2)")
    print("      no-signaling polytope, not 26 sampled targets.")
    print()


# =================================================== E. Tsirelson box, exactly
def part_E():
    print("E  the Tsirelson box in exact Q(sqrt 2)")
    try:
        import sympy as sp
    except ImportError:
        print("   sympy not available; skipped")
        return
    r = 1 / sp.sqrt(2)
    E = {(0, 0): r, (0, 1): r, (1, 0): r, (1, 1): -r}
    P = {}
    for x, y in IDX:
        for a in (0, 1):
            for b in (0, 1):
                P[(x, y, a, b)] = sp.simplify((1 + (-1) ** (a + b) * E[(x, y)]) / 4)

    qA = {(x, a): sp.simplify(sum(P[(x, Y0, a, b)] for b in (0, 1)))
          for x in (0, 1) for a in (0, 1)}
    s1 = all(sp.simplify(sum(P[(x, y, a, b)] for b in (0, 1)) - qA[(x, a)]) == 0
             for x, y in IDX for a in (0, 1))
    qB = {(x, y, a, b): sp.simplify(P[(x, y, a, b)] / qA[(x, a)])
          for x, y in IDX for a in (0, 1) for b in (0, 1)}
    s2 = all(sp.simplify(sum(qB[(x, y, a, b)] for b in (0, 1)) - 1) == 0
             for x, y in IDX for a in (0, 1))
    s3 = all(sp.simplify(qA[(x, a)] * qB[(x, y, a, b)] - P[(x, y, a, b)]) == 0
             for x, y in IDX for a in (0, 1) for b in (0, 1))
    chsh = sp.simplify(E[(0, 0)] + E[(0, 1)] + E[(1, 0)] - E[(1, 1)])
    print("   CHSH value, exact:        %s   (= %s)" % (chsh, sp.sqrt(8)))
    print("   S1 %s   S2 %s   S3 %s   (no floating point anywhere)"
          % ("PROVED" if s1 else "FAILED",
             "PROVED" if s2 else "FAILED",
             "PROVED" if s3 else "FAILED"))
    print()


if __name__ == "__main__":
    print("CM-1 exact witness (v3) -- Fraction / sympy, no tolerances, no RNG")
    print("=" * 70)
    part_A()
    part_B()
    part_C()
    part_D()
    part_E()
    print("=" * 70)
    print("Status: the sequential A<B realization is PROVED for every")
    print("no-signaling box by symbolic identity (D), with the vertex set")
    print("independently enumerated (24) and signaling inputs rejected (C).")
    print("Branch-operator locality remains an analytic property of the")
    print("construction: no states or operators are represented in this file.")
