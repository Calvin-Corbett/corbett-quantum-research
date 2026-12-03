"""
Is the selector's EVENT ORDER visible in the statistics?

PROVENANCE OF THE QUESTION. Rendering Theory (XXXV) asserts that the
underlying mechanism carries structure the observable output does not
reveal -- "locality is a feature of the output, not the engine". That
assertion is classified Already standard (Bohm 1952; Bell 1964). But it
generates one concrete question about THIS framework worth settling,
because CM-1's own closing note flags it and leaves it open:

    "Event order A<B assumed; the hidden classical channel is
     order-dependent and otherwise unconstrained."

So: is the order itself part of the engine but absent from the output?

WHAT IS CHECKED
---------------
CM-1 realizes a box in order A<B via
    qA(a|x)      = sum_b P(a,b|x,y0)          A moves first, y-free
    qB(b|a,x,y)  = P(a,b|x,y) / qA(a|x)       B reads the record (x,a)
The mirror realization in order B<A is
    qB(b|y)      = sum_a P(a,b|x0,y)          B moves first, x-free
    qA(a|b,x,y)  = P(a,b|x,y) / qB(b|y)       A reads the record (y,b)

If BOTH succeed for every no-signaling box, and both recombine to the
same table, then order is a gauge freedom at the box level: two different
mechanisms, one statistics. Same status as the sub-record Kraus frame.

CONTROLS (without these the check is one of the seven)
------------------------------------------------------
  K-1  B->A signaling box (a = y, b = 0). Order A<B must FAIL and order
       B<A must SUCCEED. Exactly one order survives.
  K-2  A->B signaling box (b = x, a = 0). The mirror: A<B succeeds,
       B<A fails.
  K-3  Mechanisms must genuinely DIFFER on no-signaling boxes. If both
       realizations produced the same first-mover distribution there
       would be no gauge orbit and nothing to report.

K-1 and K-2 are what make a "both orders work" reading of the
no-signaling rows informative: they show the test CAN return one order.

NOVELTY. None claimed. That no-signaling correlations are compatible with
either causal order is proved in this file by the one-way decompositions
above; Oreshkov, Costa and Brukner, Nat. Commun. 3, 1092 (2012), is cited
only for indefinite causal order (process matrices), which is a different
claim -- an earlier draft of this file credited the either-order result to
OCB, which was wrong. This file settles it inside the project's own
machinery, exactly.
"""
from fractions import Fraction as F

import ns_polytope as NS
from ns_polytope import IDX


class Rejected(Exception):
    pass


def realize_AB(P, y0=0):
    """Order A<B. Returns (first_mover_dist, second_rule)."""
    qA = {(x, a): sum(P[(x, y0, a, b)] for b in (0, 1))
          for x in (0, 1) for a in (0, 1)}
    for x in (0, 1):
        for a in (0, 1):
            for y in (0, 1):
                if sum(P[(x, y, a, b)] for b in (0, 1)) != qA[(x, a)]:
                    raise Rejected("A<B fails: A marginal depends on y")
    qB = {}
    for x, y in IDX:
        for a in (0, 1):
            pa = qA[(x, a)]
            if pa == 0:
                for b in (0, 1):
                    qB[(x, y, a, b)] = F(1, 2)
                continue
            for b in (0, 1):
                qB[(x, y, a, b)] = P[(x, y, a, b)] / pa
            if sum(qB[(x, y, a, b)] for b in (0, 1)) != 1:
                raise Rejected("A<B fails: B rule not normalized")
    return qA, qB


def realize_BA(P, x0=0):
    """Order B<A. Mirror of the above."""
    qB = {(y, b): sum(P[(x0, y, a, b)] for a in (0, 1))
          for y in (0, 1) for b in (0, 1)}
    for y in (0, 1):
        for b in (0, 1):
            for x in (0, 1):
                if sum(P[(x, y, a, b)] for a in (0, 1)) != qB[(y, b)]:
                    raise Rejected("B<A fails: B marginal depends on x")
    qA = {}
    for x, y in IDX:
        for b in (0, 1):
            pb = qB[(y, b)]
            if pb == 0:
                for a in (0, 1):
                    qA[(x, y, b, a)] = F(1, 2)
                continue
            for a in (0, 1):
                qA[(x, y, b, a)] = P[(x, y, a, b)] / pb
            if sum(qA[(x, y, b, a)] for a in (0, 1)) != 1:
                raise Rejected("B<A fails: A rule not normalized")
    return qB, qA


def recombine_AB(qA, qB):
    return {(x, y, a, b): qA[(x, a)] * qB[(x, y, a, b)]
            for x, y in IDX for a in (0, 1) for b in (0, 1)}


def recombine_BA(qB, qA):
    return {(x, y, a, b): qB[(y, b)] * qA[(x, y, b, a)]
            for x, y in IDX for a in (0, 1) for b in (0, 1)}


def sig_BA():
    """a = y, b = 0.  B signals to A."""
    return {(x, y, a, b): (F(1) if (a == y and b == 0) else F(0))
            for x, y in IDX for a in (0, 1) for b in (0, 1)}


def sig_AB():
    """b = x, a = 0.  A signals to B."""
    return {(x, y, a, b): (F(1) if (b == x and a == 0) else F(0))
            for x, y in IDX for a in (0, 1) for b in (0, 1)}


def try_both(P):
    ok_ab = ok_ba = True
    rAB = rBA = None
    try:
        rAB = realize_AB(P)
    except Rejected:
        ok_ab = False
    try:
        rBA = realize_BA(P)
    except Rejected:
        ok_ba = False
    return ok_ab, ok_ba, rAB, rBA


if __name__ == "__main__":
    print("Is event order gauge? Exact check over the whole NS polytope.")
    print("=" * 74)

    verts = [NS.box_from_vec(v) for v in NS.enumerate_vertices()]
    n = len(verts)
    mixes = [NS.mix(verts, [F(1, n)] * n)]
    w = [F(0)] * n
    w[0], w[16], w[23] = F(1, 2), F(1, 3), F(1, 6)
    mixes.append(NS.mix(verts, w))
    targets = verts + mixes

    both = exact_same = differ = 0
    for P in targets:
        ok_ab, ok_ba, rAB, rBA = try_both(P)
        assert ok_ab and ok_ba, "a no-signaling box failed an order"
        both += 1
        QAB = recombine_AB(*rAB)
        QBA = recombine_BA(*rBA)
        if all(QAB[k] == P[k] for k in P) and all(QBA[k] == P[k] for k in P):
            exact_same += 1
        qA_first = rAB[0]                      # keyed (x,a)
        qB_first = rBA[0]                      # keyed (y,b)
        if sorted(qA_first.values()) != sorted(qB_first.values()):
            differ += 1

    print("no-signaling targets (24 vertices + 2 mixtures): %d" % len(targets))
    print("  realizable in BOTH orders:                     %d/%d"
          % (both, len(targets)))
    print("  both orders recombine to the target exactly:   %d/%d"
          % (exact_same, len(targets)))
    print("  first-mover distributions genuinely differ:    %d/%d  (K-3)"
          % (differ, len(targets)))
    print()

    print("CONTROLS -- signaling boxes must admit exactly ONE order")
    for name, P in (("K-1  B->A signaling (a=y, b=0)", sig_BA()),
                    ("K-2  A->B signaling (b=x, a=0)", sig_AB())):
        ok_ab, ok_ba, _, _ = try_both(P)
        ns_ok, _ = NS.no_signaling_exact(P)
        fired = (ok_ab != ok_ba)
        print("  %-32s NS=%-5s  A<B:%-5s  B<A:%-5s  %s"
              % (name, ns_ok, ok_ab, ok_ba,
                 "FIRES (exactly one order)" if fired else "DID NOT FIRE"))
        assert fired, "control failed to discriminate"
    print()
    print("VERDICT")
    print("  Every no-signaling box is realizable in either order, with")
    print("  different hidden machinery and identical statistics; signaling")
    print("  boxes pick out exactly one order. So event order is GAUGE on the")
    print("  no-signaling set and EMPIRICAL off it -- the boundary is the")
    print("  no-signaling condition itself, which is axiom A4.")
    print()
    print("  Same shape as the gauge/empirical split")
    print("  (gauge_empirical_split.py), one level up: order plays for A4")
    print("  the role the Kraus frame plays for the record set.")
    print("  It adds no new empirical content and it is not novel.")
