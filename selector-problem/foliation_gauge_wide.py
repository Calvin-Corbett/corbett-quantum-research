"""
Foliation gauge/empirical -- WIDENED. Supersedes foliation_gauge_check.py.

The narrow version tested two probe bases, one product input, one probe at
one site. That is a thin null of exactly the shape this project keeps
producing. This version closes all five scope gaps and adds the two
requested extensions.

  G1  generic SYMBOLIC probe angle theta -- closes the basis question as
      an identity in theta, not a table of sampled angles (W2)
  G2  entangled external input: B entangled with an external system C,
      the case where the rho_C invariance lives
  G3  probe at B as well as at A
  G4  ancilla-based GENERAL instrument, not just projective probes
  W1  probes at BOTH sites simultaneously -- a frame-dependent observable
      could hide in the CORRELATION between two local probes while each
      marginal stays invariant. That is precisely how PR correlations
      hide from marginals, so single-probe tests are blind to it by
      construction. This is the case most likely to break.

FRAME-INVARIANT CONSTRAINTS (what may and may not be reordered)
--------------------------------------------------------------
  M_A vs A_part   both at A   TIMELIKE    fixed in every frame
  M_B vs B_part   both at B   TIMELIKE    fixed in every frame
  M_A vs B_part   spacelike   FRAME-DEPENDENT
  M_B vs A_part   spacelike   FRAME-DEPENDENT
  M_A vs M_B      spacelike   FRAME-DEPENDENT

So the two frames compared are

  FRAME 1 (A first)   A_part -> M_A -> B_part -> M_B
  FRAME 2 (B first)   B_part -> M_B -> A_part -> M_A

Both respect every timelike constraint; they differ on every spacelike
one. If the full joint distribution agrees, the foliation is gauge.

CONTROLS
--------
  F-1  TIMELIKE reordering (probe moved before its own site's part) MUST
       change the distribution. Otherwise the comparison is insensitive
       to probe placement and every other row is meaningless.
  F-2  A genuinely signaling event (b = x) MUST distinguish the frames.
  F-3  Both orders must reproduce the same event (prerequisite).

FRAMING CAVEAT, to be carried into any write-up verbatim:
This tests ORDER-OF-PARTS invariance as a proxy for FOLIATION invariance.
It is the right proxy -- the stipulation of which local part happens
first is exactly what a simultaneity surface supplies -- but no Lorentz
transformation appears anywhere in this file. It is not a covariance
proof and must not be read as one.

Exact symbolic arithmetic (sympy). No sampling, no tolerances.
"""
import sympy as sp

I2 = sp.eye(2)
KET = [sp.Matrix([1, 0]), sp.Matrix([0, 1])]
TH = sp.Symbol("theta", real=True)
PH = sp.Symbol("phi", real=True)
LAM = sp.Symbol("lam", real=True)


def kron(*Ms):
    out = Ms[0]
    for M in Ms[1:]:
        out = sp.Matrix(sp.kronecker_product(out, M))
    return out


def lift(op, site, n):
    ops = [I2] * n
    ops[site] = op
    return kron(*ops)


def projs(theta):
    v0 = sp.Matrix([sp.cos(theta / 2), sp.sin(theta / 2)])
    v1 = sp.Matrix([-sp.sin(theta / 2), sp.cos(theta / 2)])
    return [v0 * v0.T, v1 * v1.T]


ZB = projs(sp.Integer(0))


# PERFORMANCE NOTE. States are carried UNNORMALIZED: each branch holds a
# subnormalized density matrix whose TRACE is that branch's probability.
# Normalizing at each step would divide by a symbolic probability, and the
# resulting rational functions compound through every subsequent step --
# the first version of this file did that and did not finish in ten
# minutes on the smallest case. Unnormalized states keep every entry a
# polynomial in cos(theta/2), sin(theta/2), so nothing ever needs a
# common denominator. Probabilities are recovered by taking traces at the
# end. This is a pure efficiency change: no division is skipped that
# would have affected a result, because every branch is divided by its
# own trace and then multiplied by it again when collapsed.


def measure(sl, site, pr, label, n):
    out = []
    for rho, rec in sl:
        for k, P in enumerate(pr):
            Pl = lift(P, site, n)
            post = sp.expand(Pl * rho * Pl)
            if all(e == 0 for e in post):
                continue
            out.append((post, rec + ((label, k),)))
    return out


def prepare(sl, site, vfn, label, n):
    """Reset-and-prepare at `site`: Kraus set {|v><0|, |v><1|}. Local."""
    out = []
    for rho, rec in sl:
        v = vfn(dict(rec))
        new = sp.zeros(2 ** n, 2 ** n)
        for k in (0, 1):
            K = lift(KET[v] * KET[k].T, site, n)
            new += K * rho * K.T
        out.append((sp.expand(new), rec + ((label, v),)))
    return out


def uniform_prepare(sl, site, label, n):
    out = []
    for rho, rec in sl:
        for v in (0, 1):
            new = sp.zeros(2 ** n, 2 ** n)
            for k in (0, 1):
                K = lift(KET[v] * KET[k].T, site, n)
                new += K * rho * K.T
            out.append((sp.expand(new * sp.Rational(1, 2)),
                        rec + ((label, v),)))
    return out


def ancilla_instrument(sl, site, anc, lam, label, n):
    """G4: general non-projective instrument via a coupled ancilla.

    lam = 0 is the trivial instrument, lam = pi a sharp Z measurement,
    intermediate values a genuine weak measurement.
    """
    c, s = sp.cos(lam / 2), sp.sin(lam / 2)
    U2 = sp.Matrix([[1, 0, 0, 0], [0, 1, 0, 0],
                    [0, 0, c, -s], [0, 0, s, c]])
    full = sp.zeros(2 ** n, 2 ** n)
    for i in range(2 ** n):
        bi = [(i >> (n - 1 - t)) & 1 for t in range(n)]
        for j in range(2 ** n):
            bj = [(j >> (n - 1 - t)) & 1 for t in range(n)]
            if any(bi[t] != bj[t] for t in range(n) if t not in (site, anc)):
                continue
            full[i, j] = U2[2 * bi[site] + bi[anc], 2 * bj[site] + bj[anc]]
    out = [(sp.expand(full * rho * full.T), rec) for rho, rec in sl]
    return measure(out, anc, ZB, label, n)


def PR_b(r):
    return r["a"] ^ (r["x"] & r["y"])


def PR_a(r):
    return r["b"] ^ (r["x"] & r["y"])


def SIG_b(r):
    return r["x"]


def A_part_AB(sl, n, sa=0):
    return uniform_prepare(measure(sl, sa, ZB, "x", n), sa, "a", n)


def B_part_AB(sl, n, sb=1, bfn=PR_b):
    return prepare(measure(sl, sb, ZB, "y", n), sb, bfn, "b", n)


def B_part_BA(sl, n, sb=1):
    return uniform_prepare(measure(sl, sb, ZB, "y", n), sb, "b", n)


def A_part_BA(sl, n, sa=0, afn=PR_a):
    return prepare(measure(sl, sa, ZB, "x", n), sa, afn, "a", n)


def collapse(sl, keys):
    """Branch probabilities are the TRACES of the unnormalized states."""
    d = {}
    for rho, rec in sl:
        r = dict(rec)
        k = tuple(r.get(q) for q in keys)
        d[k] = d.get(k, 0) + sp.trace(rho)
    return {k: sp.expand(v) for k, v in d.items()}


def identical(d1, d2):
    for k in set(d1) | set(d2):
        diff = sp.simplify(sp.expand(d1.get(k, 0) - d2.get(k, 0)))
        if diff != 0:
            return False, (k, diff)
    return True, None


def total(d):
    """Sanity: the distribution must normalize to 1 identically.

    sp.simplify alone does NOT collapse these sums -- expand() pushes the
    Pythagorean terms into multiple-angle form (cos(2*phi), cos(phi-theta)
    ...) and simplify leaves them there. An earlier version of this check
    reported the totals as non-unit and flipped the verdict to a false
    alarm. trigsimp is what actually closes them.
    """
    return sp.simplify(sp.trigsimp(sum(d.values())))


def frames(inp, n, probeA, probeB, sa=0, sb=1, bfn=PR_b, afn=PR_a):
    f1 = [(inp, ())]
    f1 = A_part_AB(f1, n, sa)
    if probeA:
        f1 = probeA(f1, "mA", n)
    f1 = B_part_AB(f1, n, sb, bfn)
    if probeB:
        f1 = probeB(f1, "mB", n)

    f2 = [(inp, ())]
    f2 = B_part_BA(f2, n, sb)
    if probeB:
        f2 = probeB(f2, "mB", n)
    f2 = A_part_BA(f2, n, sa, afn)
    if probeA:
        f2 = probeA(f2, "mA", n)
    return f1, f2


def proj_probe(site, theta):
    def f(sl, label, n):
        return measure(sl, site, projs(theta), label, n)
    return f


def anc_probe(site, anc, lam):
    def f(sl, label, n):
        return ancilla_instrument(sl, site, anc, lam, label, n)
    return f


def show(name, d1, d2):
    ok, worst = identical(d1, d2)
    t1, t2 = total(d1), total(d2)
    norm = "" if (t1 == 1 and t2 == 1) else "  [NORM %s/%s]" % (t1, t2)
    print("   %-52s %s%s" % (name, "IDENTICAL in all symbols" if ok
                             else "DIFFERS at %s by %s" % worst, norm))
    return ok and t1 == 1 and t2 == 1


if __name__ == "__main__":
    print("Foliation gauge/empirical -- WIDENED, symbolic in theta/phi/lam")
    print("=" * 86)

    plus = sp.Matrix([1, 1]) / sp.sqrt(2)
    PROD2 = sp.expand(kron(plus * plus.T, plus * plus.T))
    results = []

    print()
    print("G1/G3/W1  product input, SYMBOLIC angles")
    K = ("x", "y", "a", "b", "mA", "mB")
    f1, f2 = frames(PROD2, 2, proj_probe(0, TH), proj_probe(1, PH))
    results.append(show("W1: probe A at theta AND probe B at phi",
                        collapse(f1, K), collapse(f2, K)))
    f1, f2 = frames(PROD2, 2, proj_probe(0, TH), None)
    results.append(show("G1: probe A at theta only",
                        collapse(f1, K), collapse(f2, K)))
    f1, f2 = frames(PROD2, 2, None, proj_probe(1, PH))
    results.append(show("G3: probe B at phi only",
                        collapse(f1, K), collapse(f2, K)))

    print()
    print("G2  B entangled with external C, probes at both sites")
    c8, s8 = sp.cos(sp.pi / 8), sp.sin(sp.pi / 8)
    bc = c8 * kron(KET[0], KET[0]) + s8 * kron(KET[1], KET[1])
    ENT3 = sp.expand(kron(plus * plus.T, bc * bc.T))
    K3 = ("x", "y", "a", "b", "mA", "mB", "fc")
    f1, f2 = frames(ENT3, 3, proj_probe(0, TH), proj_probe(1, PH))
    f1 = measure(f1, 2, ZB, "fc", 3)
    f2 = measure(f2, 2, ZB, "fc", 3)
    results.append(show("entangled C + both probes + C readout",
                        collapse(f1, K3), collapse(f2, K3)))

    print()
    print("G4  ancilla-based GENERAL instrument at A, symbolic strength lam")
    ANC3 = sp.expand(kron(plus * plus.T, plus * plus.T, KET[0] * KET[0].T))
    K4 = ("x", "y", "a", "b", "mA")
    f1, f2 = frames(ANC3, 3, anc_probe(0, 2, LAM), None)
    results.append(show("weak instrument at A, strength lam",
                        collapse(f1, K4), collapse(f2, K4)))

    print()
    print("CONTROLS")
    g = measure([(PROD2, ())], 0, projs(TH), "mA", 2)
    g = B_part_AB(A_part_AB(g, 2), 2)
    a = frames(PROD2, 2, proj_probe(0, TH), None)[0]
    KA = ("x", "y", "a", "b", "mA")
    ok, worst = identical(collapse(a, KA), collapse(g, KA))
    f1_fires = not ok
    print("   F-1  probe moved before A_part (TIMELIKE):   %s"
          % ("FIRES, differs by %s" % worst[1] if f1_fires else "DEAD"))

    s1, s2 = frames(PROD2, 2, None, None, bfn=SIG_b)
    KS = ("x", "y", "a", "b")
    ok, worst = identical(collapse(s1, KS), collapse(s2, KS))
    f2_fires = not ok
    print("   F-2  signaling event b=x, frame 1 vs 2:      %s"
          % ("FIRES, differs by %s" % worst[1] if f2_fires else "DEAD"))

    p1, p2 = frames(PROD2, 2, None, None)
    ok3, _ = identical(collapse(p1, KS), collapse(p2, KS))
    print("   F-3  both orders reproduce the same event:   %s"
          % ("PASS" if ok3 else "FAIL -- comparison void"))

    print()
    print("=" * 86)
    controls_ok = f1_fires and f2_fires and ok3
    if not controls_ok:
        print("CONTROLS FAILED -- results above are NOT interpretable.")
    elif all(results):
        print("VERDICT: FOLIATION IS GAUGE, as a SYMBOLIC IDENTITY.")
        print("  Every joint cell agrees identically in theta, phi and lam --")
        print("  ALL probe bases and ALL instrument strengths, not sampled")
        print("  angles. Holds with probes at both sites simultaneously (W1)")
        print("  and with an entangled external system.")
        print()
        print("  CAVEAT, carry verbatim: this tests order-of-parts invariance")
        print("  as a PROXY for foliation invariance. No Lorentz")
        print("  transformation appears anywhere here. Not a covariance proof.")
    else:
        print("VERDICT: FOLIATION IS DETECTABLE somewhere above.")
        print("  Claim 2 is in serious trouble. See the DIFFERS row.")
    assert controls_ok, "a control failed"


# =====================================================================
# STANDING LESSONS recorded from this run. Both generalize beyond this
# file and should govern anything added to this codebase.
#
# L-1  A CONTROL THAT FIRES AT SAMPLED POINTS HAS NOT ESTABLISHED THAT
#      IT FIRES WHERE IT MATTERS.
#      The narrow predecessor (foliation_gauge_check.py) tested probe
#      bases Z and X only. The symbolic form of the joint-cell difference
#      its F-1 control reports is
#
#          -sin(theta/2)**3 * cos(theta/2) / 4
#
#      which VANISHES at theta = 0 and theta = pi -- both the Z basis,
#      labels swapped at pi -- and is nonzero (~ -0.0625) at X
#      (theta = pi/2). The narrow test's two sampled bases therefore did
#      not establish that the control has support across the parameter
#      range. A frame-dependence living at intermediate theta would have
#      passed the narrow test undetected.
#      This is the fake-check failure in a form that survives every rule
#      previously written down: the check HAD a control, the control DID
#      fire, and it was still not evidence. The rule "every numeric gets
#      a control" is necessary and not sufficient. The control must be
#      shown to have support across the parameter range, not at points.
#
# L-2  IN SYMBOLIC WORK, ZEROS ARE TRUSTWORTHY AND NONZEROS ARE NOT.
#      identical() reports agreement only when a difference simplifies
#      to exactly 0, so a reported agreement is sound. A reported
#      DISagreement may be simplifier failure rather than physics. This
#      file produced exactly that error: a normalization sanity check
#      using sp.simplify reported totals other than 1 and flipped the
#      verdict to "FOLIATION IS DETECTABLE -- Claim 2 is in serious
#      trouble". The totals were identically 1; sp.expand had pushed the
#      Pythagorean terms into multiple-angle form and sp.simplify left
#      them there. sp.trigsimp closes them.
#      Note the direction: a buggy check MANUFACTURED A FALSE KILL,
#      where every previous defect in this codebase manufactured a false
#      pass. Symbolic negatives must be re-checked with trigsimp, or by
#      substituting values, before being believed.
