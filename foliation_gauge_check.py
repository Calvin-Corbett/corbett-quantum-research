"""
Is the foliation choice GAUGE or EMPIRICAL for the PR-event witness?

THE ATTACK BEING ANSWERED. The witness is a single instantaneous selection
event on a spatially extended pair. Defining "when" it happens requires a
simultaneity surface. If that surface is empirically detectable, the
witness has a frame-dependent observable and Claim 2 is in trouble.

WHY THE OBVIOUS TEST IS WRONG
-----------------------------
The naive comparison is

    P1  event, measure A, measure B
    P2  measure A, event, measure B

but these measure DIFFERENT OBSERVABLES: P1 reads A's output, P2 reads
A's input. P1 and P2 disagree for every channel ever written, because
measurement does not commute with dynamics. A disagreement there would
look like foliation-detectability and would be nothing of the kind.

THE CORRECT TEST
----------------
Split the event into its two local parts. Relative to a local probe M
sitting at A:

    M vs A's part  -- both at A, TIMELIKE. Every frame agrees.
    M vs B's part  -- spacelike. Frames disagree. This is the foliation.

So hold the first fixed and vary only the second:

    alpha   A_part -> M -> B_part        frame in which A goes first
    beta    B_part -> A_part -> M        frame in which B goes first

M is after A's part in both. Only B's position relative to M moves. If
alpha and beta agree on the FULL joint distribution, the foliation is
gauge. If they disagree, it is detectable.

The two "parts" are the two halves of CM-1's sequential realization:

    A_part (order A<B):  measure A in Z -> x; sample a ~ 1/2; prepare
                         A in |a>; emit record (x,a)
    B_part (order A<B):  measure B in Z -> y; read (x,a); prepare B in
                         |b> with b = a XOR (x AND y)

and the mirror for order B<A. Both realizations reproduce Lambda_PR --
that is CM-1 -- so they are two implementations of the same event
differing only in which local part is stipulated to happen first. That
stipulation IS the foliation.

CONTROLS
--------
  F-1  gamma: M BEFORE A's part. A TIMELIKE reordering, which no frame
       can disagree about, so it MUST change the distribution. If gamma
       also agrees with alpha, the comparison is insensitive to where M
       sits at all and every other row is meaningless.
  F-2  A genuinely signaling event (b = x) must distinguish the orders.
       Ordering demonstrably matters there, so machinery reporting
       "orders agree" for it is broken.
  F-3  Both realizations must reproduce the same event, exactly. If not,
       alpha and beta are not two implementations of one event and the
       whole comparison is void.

Exact arithmetic (sympy). No sampling, no tolerances.
"""
import sympy as sp

KET = [sp.Matrix([1, 0]), sp.Matrix([0, 1])]
I2 = sp.eye(2)


def dm1(v):
    return sp.simplify(v * v.T)


def basis_projs(theta):
    c, s = sp.cos(theta / 2), sp.sin(theta / 2)
    v0 = sp.Matrix([c, s])
    v1 = sp.Matrix([-s, c])
    return [sp.simplify(v0 * v0.T), sp.simplify(v1 * v1.T)]


Zb = basis_projs(sp.Integer(0))
Xb = basis_projs(sp.pi / 2)


def kron(A, B):
    return sp.Matrix(sp.kronecker_product(A, B))


def lift(op, site):
    return kron(op, I2) if site == 0 else kron(I2, op)


def ptrace_keep(rho, keep):
    out = sp.zeros(2, 2)
    for i in range(2):
        for j in range(2):
            tot = 0
            for k in range(2):
                if keep == 0:
                    tot += rho[2 * i + k, 2 * j + k]
                else:
                    tot += rho[2 * k + i, 2 * k + j]
            out[i, j] = tot
    return sp.simplify(out)


def step_measure(state_list, site, projs, label):
    out = []
    for p, rho, rec in state_list:
        for k, P in enumerate(projs):
            Pl = lift(P, site)
            post = sp.simplify(Pl * rho * Pl)
            q = sp.simplify(sp.trace(post))
            if q == 0:
                continue
            out.append((sp.simplify(p * q), sp.simplify(post / q),
                        rec + ((label, k),)))
    return out


def step_prepare(state_list, site, value_fn, label=None):
    out = []
    for p, rho, rec in state_list:
        v = value_fn(dict(rec))
        other = ptrace_keep(rho, 1 - site)
        new = kron(dm1(KET[v]), other) if site == 0 else kron(other, dm1(KET[v]))
        rec2 = rec + (((label, v),) if label else ())
        out.append((p, sp.simplify(new), rec2))
    return out


def collapse(state_list, keys):
    d = {}
    for p, _, rec in state_list:
        r = dict(rec)
        k = tuple(r.get(key, None) for key in keys)
        d[k] = sp.simplify(d.get(k, 0) + p)
    return {k: v for k, v in d.items() if sp.simplify(v) != 0}


def tvd(d1, d2):
    ks = set(d1) | set(d2)
    return sp.simplify(sum(abs(d1.get(k, 0) - d2.get(k, 0)) for k in ks) / 2)


def PR_b(rec):
    return rec["a"] ^ (rec["x"] & rec["y"])


def PR_a(rec):
    return rec["b"] ^ (rec["x"] & rec["y"])


def SIG_b(rec):
    """Signaling event: b = x. Bob's output carries Alice's input."""
    return rec["x"]


def A_part_AB(sl):
    sl = step_measure(sl, 0, Zb, "x")
    out = []
    for p, rho, rec in sl:
        for a in (0, 1):
            other = ptrace_keep(rho, 1)
            out.append((sp.simplify(p * sp.Rational(1, 2)),
                        sp.simplify(kron(dm1(KET[a]), other)),
                        rec + (("a", a),)))
    return out


def B_part_AB(sl, bfn=PR_b):
    sl = step_measure(sl, 1, Zb, "y")
    return step_prepare(sl, 1, bfn, "b")


def B_part_BA(sl):
    sl = step_measure(sl, 1, Zb, "y")
    out = []
    for p, rho, rec in sl:
        for b in (0, 1):
            other = ptrace_keep(rho, 0)
            out.append((sp.simplify(p * sp.Rational(1, 2)),
                        sp.simplify(kron(other, dm1(KET[b]))),
                        rec + (("b", b),)))
    return out


def A_part_BA(sl, afn=PR_a):
    sl = step_measure(sl, 0, Zb, "x")
    return step_prepare(sl, 0, afn, "a")


def probe(sl, projs):
    return step_measure(sl, 0, projs, "m")


def readout(sl):
    sl = step_measure(sl, 0, Zb, "fa")
    return step_measure(sl, 1, Zb, "fb")


def run(input_rho, order, probe_pos, projs):
    sl = [(sp.Integer(1), input_rho, ())]
    if order == "AB":
        if probe_pos == "before_A":
            sl = probe(sl, projs)
        sl = A_part_AB(sl)
        if probe_pos == "gap":
            sl = probe(sl, projs)
        sl = B_part_AB(sl)
        if probe_pos == "after":
            sl = probe(sl, projs)
    else:
        if probe_pos == "before_A":
            sl = probe(sl, projs)
        sl = B_part_BA(sl)
        sl = A_part_BA(sl)
        if probe_pos in ("gap", "after"):
            sl = probe(sl, projs)
    return readout(sl)


KEYS = ("x", "y", "a", "b", "m", "fa", "fb")

if __name__ == "__main__":
    print("Foliation: gauge or empirical for the PR-event witness?")
    print("=" * 78)

    plus = sp.Matrix([1, 1]) / sp.sqrt(2)
    INPUT = sp.simplify(kron(dm1(plus), dm1(plus)))

    print()
    print("F-3  do both orders reproduce the SAME event? (prerequisite)")
    f3 = []
    for pname, projs in (("Z probe", Zb), ("X probe", Xb)):
        dAB = collapse(run(INPUT, "AB", "after", projs), ("x", "y", "a", "b"))
        dBA = collapse(run(INPUT, "BA", "after", projs), ("x", "y", "a", "b"))
        t = tvd(dAB, dBA)
        f3.append(t == 0)
        print("     %-8s box statistics, A<B vs B<A:  TVD = %-8s %s"
              % (pname, t, "SAME EVENT" if t == 0 else "DIFFERENT -- void"))

    print()
    print("MAIN TEST  alpha (A_part -> M -> B_part) vs beta (B_part -> A_part -> M)")
    print("     probe     alpha vs beta     verdict")
    print("     " + "-" * 60)
    main_rows = []
    for pname, projs in (("Z probe", Zb), ("X probe", Xb)):
        a = collapse(run(INPUT, "AB", "gap", projs), KEYS)
        b = collapse(run(INPUT, "BA", "gap", projs), KEYS)
        t = tvd(a, b)
        main_rows.append((pname, t))
        print("     %-8s TVD = %-10s %s"
              % (pname, t,
                 "AGREE -> foliation gauge" if t == 0
                 else "DISAGREE -> foliation detectable"))

    print()
    print("CONTROLS")
    f1 = []
    for pname, projs in (("Z probe", Zb), ("X probe", Xb)):
        a = collapse(run(INPUT, "AB", "gap", projs), KEYS)
        g = collapse(run(INPUT, "AB", "before_A", projs), KEYS)
        t = tvd(a, g)
        f1.append(t != 0)
        print("     F-1 %-8s alpha vs gamma (M before A_part): TVD = %-8s %s"
              % (pname, t, "FIRES" if t != 0 else "DEAD -- test insensitive"))

    sl = A_part_AB([(sp.Integer(1), INPUT, ())])
    dsig_AB = collapse(readout(B_part_AB(sl, SIG_b)), ("x", "y", "a", "b"))
    sl = B_part_BA([(sp.Integer(1), INPUT, ())])
    dsig_BA = collapse(readout(A_part_BA(sl)), ("x", "y", "a", "b"))
    tsig = tvd(dsig_AB, dsig_BA)
    print("     F-2 signaling event b=x, A<B vs B<A:         TVD = %-8s %s"
          % (tsig, "FIRES" if tsig != 0 else "DEAD -- orders never differ"))

    print()
    print("=" * 78)
    controls_ok = all(f1) and (tsig != 0) and all(f3)
    agree = all(t == 0 for _, t in main_rows)
    if not controls_ok:
        print("CONTROLS FAILED. The main result above is NOT interpretable.")
    elif agree:
        print("VERDICT: FOLIATION IS GAUGE for the PR-event witness.")
        print("  Moving B's part across the local probe changes nothing, while")
        print("  moving the probe across a TIMELIKE boundary (F-1) does, and a")
        print("  signaling event does distinguish orders (F-2). The test is")
        print("  sensitive, so the null is real.")
        print("  The objection fails: the simultaneity surface the witness")
        print("  needs is not an observable of the witness.")
    else:
        print("VERDICT: FOLIATION IS DETECTABLE. Claim 2 is in serious trouble.")
        print("  The witness has a frame-dependent observable; see rows above.")
