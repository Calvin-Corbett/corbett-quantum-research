"""
How many bits does CM-1's hidden classical channel actually need?

PROVENANCE. Rendering Theory asserts an instantaneous non-local "engine"
underneath local-looking output. Taken at face value, the only question
that has a number attached is: how much does the engine have to move?
CM-1 already contains such an engine -- B's probability rule reads the
realized record (x,a) written by A -- and the handoff says of it:

    "the hidden classical channel is order-dependent and otherwise
     unconstrained."

This file constrains it. That is the entire yield of the steelman: not
that the framework was right, but that its one quantitative question has
an exact answer inside machinery already built.

THE QUANTITY
------------
A realization with an m-bit channel is:
    A samples a ~ qA(a|x)                     [y-free, by CM-1 S1]
    A emits message mu = f(x,a) in {0,1}^m
    B samples b ~ qB(b | mu, y)
    required: qA(a|x) * qB(b|f(x,a),y) = P(a,b|x,y)

B's behaviour on message mu is the row

    row(x,a) = [ P(a,b|x,y) / qA(a|x) ]  over all (y,b)

Two pairs (x,a), (x',a') can share a message IFF their rows are equal --
otherwise B would need to behave two ways on one message. So

    minimal m = ceil(log2(number of DISTINCT rows))

exactly, with no search required. Zero-support pairs (qA = 0) are never
emitted and are excluded.

CONTROLS
--------
  M-1  m = 0 (no channel at all) must succeed for boxes with no
       correlation and FAIL for the PR box. If m=0 succeeded everywhere
       the measure would be vacuous.
  M-2  Local deterministic vertices must come out at 0 bits. They are
       realizable with no communication by construction, so any other
       answer means the measure is miscomputing.
  M-3  The measure must not be constant across the polytope. If every
       box returned the same number it would be measuring nothing --
       the failure mode found seven times already in this codebase.

NOVELTY. None claimed. This is the one-way communication cost of
simulating a nonlocal box WITHOUT shared randomness, a studied quantity:
Toner and Bacon, PRL 91, 187904 (2003) (1 bit suffices for the singlet
WITH shared randomness); Cerf, Gisin, Massar and Popescu, PRL 94, 220403
(2005) (1 bit for the PR box, again with shared randomness); Pironio,
PRA 68, 062102 (2003) on the communication cost of nonlocality. The
resource model here differs from those results -- CM-1 has a record but
no shared randomness -- and that difference is the point of the
comparison printed at the end.
"""
from fractions import Fraction as F
from math import ceil, log2

import ns_polytope as NS


def rows(P, y0=0):
    """B's required conditional rule, keyed by the record (x,a).

    Returns (rowdict, zero_support), or (None, None) if the box has no
    A<B realization at all (CM-1 step S1 fails).
    """
    qA = {(x, a): sum(P[(x, y0, a, b)] for b in (0, 1))
          for x in (0, 1) for a in (0, 1)}
    for x in (0, 1):
        for a in (0, 1):
            for y in (0, 1):
                if sum(P[(x, y, a, b)] for b in (0, 1)) != qA[(x, a)]:
                    return None, None
    out, zero = {}, []
    for x in (0, 1):
        for a in (0, 1):
            if qA[(x, a)] == 0:
                zero.append((x, a))
                continue
            out[(x, a)] = tuple(P[(x, y, a, b)] / qA[(x, a)]
                                for y in (0, 1) for b in (0, 1))
    return out, zero


def min_bits(P):
    """Exact minimal channel width in bits, and the number of distinct rows."""
    r, _ = rows(P)
    if r is None:
        return None, None
    n = len(set(r.values()))
    return (0 if n <= 1 else ceil(log2(n))), n


def realizable_with_zero_bits(P):
    """M-1: realizable with NO channel means B ignores the record."""
    b, _ = min_bits(P)
    return b == 0


if __name__ == "__main__":
    print("Minimal width of CM-1's hidden classical channel, exactly")
    print("=" * 72)

    verts = [NS.box_from_vec(v) for v in NS.enumerate_vertices()]
    tally = {}
    loc_bits, pr_bits = set(), set()
    for P in verts:
        b, _ = min_bits(P)
        tally[b] = tally.get(b, 0) + 1
        if NS.is_local_deterministic(P):
            loc_bits.add(b)
        elif NS.is_pr_variant(P):
            pr_bits.add(b)

    print("over all 24 enumerated vertices:")
    for b in sorted(tally):
        print("   %d bit(s): %2d vertices" % (b, tally[b]))
    print()
    print("   local deterministic vertices need: %s bit(s)" % sorted(loc_bits))
    print("   PR-variant vertices need:          %s bit(s)" % sorted(pr_bits))
    print()

    n = len(verts)
    bary = NS.mix(verts, [F(1, n)] * n)
    bb, bn = min_bits(bary)
    print("   barycentre of the polytope:        %d bit(s), %d distinct rows"
          % (bb, bn))
    w = [F(0)] * n
    w[16], w[17] = F(1, 2), F(1, 2)
    prmix = NS.mix(verts, w)
    pb, pn = min_bits(prmix)
    print("   equal mixture of two PR variants:  %d bit(s), %d distinct rows"
          % (pb, pn))
    print()

    print("CONTROLS")
    pr = NS.box_pr()
    m1 = not realizable_with_zero_bits(pr)
    print("   M-1  PR box NOT realizable with 0 bits          %s"
          % ("PASS" if m1 else "FAIL -- measure is vacuous"))
    m2 = (loc_bits == {0})
    print("   M-2  local deterministic vertices at 0 bits     %s"
          % ("PASS" if m2 else "FAIL -- measure miscomputes"))
    m3 = (len(tally) > 1)
    print("   M-3  measure varies across the polytope         %s  (values %s)"
          % ("PASS" if m3 else "FAIL -- constant, measures nothing",
             sorted(tally)))
    assert m1 and m2 and m3, "a control failed; the table above is not usable"
    print()

    print("RESULT")
    print("   CM-1 hands B the pair (x,a) -- 2 bits. For the PR box that is")
    print("   exactly minimal: all 4 records induce distinct rules for B, so")
    print("   no two can share a message. The construction cannot be")
    print("   compressed.")
    print()
    print("   Local deterministic boxes need 0 bits: B ignores the record")
    print("   entirely. So channel width separates the polytope, and 'how")
    print("   nonlocal is this box' has an exact answer in bits.")
    print()
    print("   COMPARISON THAT MATTERS. Cerf-Gisin-Massar-Popescu (2005) show")
    print("   1 bit suffices for the PR box. Not a contradiction -- their")
    print("   model grants free SHARED RANDOMNESS and CM-1's does not. The")
    print("   gap between 1 and 2 is exactly the value of shared randomness")
    print("   as a resource here: CM-1's channel is minimal only because the")
    print("   construction denies itself a lambda.")
