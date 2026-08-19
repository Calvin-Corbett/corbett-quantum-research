"""
Objectivity, rebuilt in BOTH directions, with controls that fire.

Replaces the evidential role of objectivity_tier.py (whose O1 was
(c**(1/N))**N == c, exponent arithmetic that never built an isometry, and
whose O3/O4 were printed tables with nothing to fail) and
objectivity_redteam.py (whose headline "per-fragment record trace
distance" was the trace distance between two fixed basis vectors, a
constant 1.0 that never touched the broadcast map).

Both originals are retained. Neither should be cited as evidence.

WHAT IS AT STAKE
----------------
Theorem OBJ claimed objectivity forces orthogonal branch structure.
Retraction 8 says that is false. Both the claim and its refutation were
backed by checks that could not fail, so the retraction rested on an
argument with no working numeric behind it. This file supplies the
numerics for both sides.

The argument to be tested: the no-broadcasting constraint requires TWO
distinct inputs whose overlap must be preserved. A selection event has
ONE input, and the record is a classical label the selector itself
manufactures, which copies freely.

DIRECTION A -- where orthogonality IS forced (the claim, restricted)
Recording a pre-existing coherent superposition is an isometry with two
inputs |s_0>, |s_1>. SBS form gives c = f_S * prod_k f_k, so perfect
records at any fragment force c = 0. Tested by constructing the map and
checking it preserves the Gram matrix; when the product identity is
violated no isometry exists.

DIRECTION B -- where it is NOT forced (the refutation)
A selection event with instrument K_0 = |a><0|, K_1 = |b><1|, <a|b> = c.
The two Kraus act on ORTHOGONAL input subspaces, so no overlap is carried
in, and the record label is manufactured. Per-fragment distinguishability
is computed FROM the broadcast map's output by partial trace, not from
constants.

CONTROLS
--------
  A-1  consistent case (f = c^(1/N)) must be an isometry; perfect-record
       case with c > 0 must NOT be. Both directions of one test.
  B-1  a map writing the record only to fragment 1 must give
       distinguishability 1 at fragment 1 and 0 at fragment 2. If every
       fragment reads 1 regardless, this file has repeated the old bug.
  B-2  DISCRIMINATING PAIR: as c varies, record distinguishability must
       stay pinned at 1 while system overlap tracks c. Two numbers that
       must move differently. If both move or neither does, it is dead.
  B-3  Lambda_N must be CPTP, computed from its own Choi matrix.
"""
import numpy as np

TOL = 1e-12
E0 = np.array([1, 0], dtype=complex)
E1 = np.array([0, 1], dtype=complex)


def ketv(theta):
    return np.array([np.cos(theta / 2), np.sin(theta / 2)], dtype=complex)


def dm(v):
    return np.outer(v, v.conj())


def tdist(a, b):
    ev = np.linalg.eigvalsh((a - b + (a - b).conj().T) / 2)
    return float(0.5 * np.abs(ev).sum())


def ptrace_keep(rho, keep, dims):
    n = len(dims)
    t = rho.reshape(dims + dims)
    ktot = n
    for i in sorted([i for i in range(n) if i != keep], reverse=True):
        t = np.trace(t, axis1=i, axis2=ktot + i)
        ktot -= 1
    return t.reshape(dims[keep], dims[keep])


# ==================================================== DIRECTION A
def sbs_gram_residual(c, f_list):
    """Build the SBS recording targets and test Gram preservation.

    A linear map sending |s_0> -> |t_0>, |s_1> -> |t_1> extends to an
    isometry iff the two Gram matrices agree. Returns the residual and
    the achieved product overlap.
    """
    s0 = E0
    s1 = np.array([c, np.sqrt(max(1 - c * c, 0))], dtype=complex)

    def target(which):
        v = np.array([1], dtype=complex)
        v = np.kron(v, E0)                     # system factor, overlap 1
        for f in f_list:
            th = 2 * np.arccos(np.clip(f, 0.0, 1.0))
            v = np.kron(v, E0 if which == 0 else ketv(th))
        return v

    t0, t1 = target(0), target(1)
    G_in = np.array([[np.vdot(s0, s0), np.vdot(s0, s1)],
                     [np.vdot(s1, s0), np.vdot(s1, s1)]])
    G_out = np.array([[np.vdot(t0, t0), np.vdot(t0, t1)],
                      [np.vdot(t1, t0), np.vdot(t1, t1)]])
    return float(np.linalg.norm(G_in - G_out)), float(abs(np.vdot(t0, t1)))


def direction_A():
    print("DIRECTION A -- recording a pre-existing superposition (TWO inputs)")
    print("  %-6s %-4s %-12s %-13s %-13s %s"
          % ("c", "N", "f_k", "prod overlap", "gram resid", "verdict"))
    print("  " + "-" * 76)
    ok_cons, ok_incons = True, True
    for c in (0.3, 0.6):
        for N in (1, 2, 3):
            f = c ** (1.0 / N)
            r, ov = sbs_gram_residual(c, [f] * N)
            good = r < TOL
            ok_cons = ok_cons and good
            print("  %-6.2f %-4d %-12.6f %-13.6f %-13.2e %s"
                  % (c, N, f, ov, r,
                     "ISOMETRY EXISTS" if good else "NO ISOMETRY"))
            r2, ov2 = sbs_gram_residual(c, [0.0] * N)
            bad = r2 > TOL
            ok_incons = ok_incons and bad
            print("  %-6.2f %-4d %-12s %-13.6f %-13.2e %s"
                  % (c, N, "0 perfect", ov2, r2,
                     "NO ISOMETRY -- orthogonality forced" if bad
                     else "ISOMETRY -- claim false"))
    print()
    print("  A-1  consistent case IS an isometry:      %s"
          % ("PASS" if ok_cons else "FAIL"))
    print("  A-1  perfect-record case is NOT:          %s"
          % ("PASS" if ok_incons else "FAIL"))
    print("  => with TWO inputs the overlap is carried in and binds the")
    print("     recording. This half of Theorem OBJ stands.")
    print()
    return ok_cons and ok_incons


# ==================================================== DIRECTION B
def broadcast(K, rho, N):
    out = 0
    for r in (0, 1):
        blk = K[r] @ rho @ K[r].conj().T
        lab = E0 if r == 0 else E1
        rec = np.array([1.0], dtype=complex)
        for _ in range(N):
            rec = np.kron(rec, lab)
        out = out + np.kron(blk, dm(rec))
    return out


def broadcast_one(K, rho, N):
    """B-1 CONTROL: record written ONLY to fragment 1; the rest are fixed."""
    out = 0
    for r in (0, 1):
        blk = K[r] @ rho @ K[r].conj().T
        rec = E0 if r == 0 else E1
        for _ in range(N - 1):
            rec = np.kron(rec, E0)
        out = out + np.kron(blk, dm(rec))
    return out


def fragment_distinguishability(mapfn, K, N, frag):
    """Trace distance at fragment `frag`, computed FROM the map's output."""
    dims = [2] * (N + 1)
    o0, o1 = mapfn(K, dm(E0), N), mapfn(K, dm(E1), N)
    r0, r1 = ptrace_keep(o0, frag, dims), ptrace_keep(o1, frag, dims)
    if abs(np.trace(r0)) > TOL:
        r0 = r0 / np.trace(r0)
    if abs(np.trace(r1)) > TOL:
        r1 = r1 / np.trace(r1)
    return tdist(r0, r1)


def choi_cptp(K, N):
    d, D = 2, 2 ** (N + 1)
    J = np.zeros((d * D, d * D), dtype=complex)
    for m in range(d):
        for n in range(d):
            E = np.zeros((d, d), dtype=complex)
            E[m, n] = 1
            J += np.kron(E, broadcast(K, E, N))
    J /= d
    minev = float(np.linalg.eigvalsh((J + J.conj().T) / 2).min())
    T = np.array([[np.trace(J[m * D:(m + 1) * D, n * D:(n + 1) * D])
                   for n in range(d)] for m in range(d)])
    return minev, float(np.linalg.norm(T - np.eye(d) / d))


def direction_B():
    print("DIRECTION B -- selection event, ONE input, manufactured label")
    print("  %-6s %-4s %-13s %-15s %-15s %s"
          % ("c", "N", "sys overlap", "rec dist frag1", "rec dist frag2", "CPTP"))
    print("  " + "-" * 80)
    rec_vals, sys_vals, cptp_ok = [], [], True
    for c in (0.0, 0.3, 0.6, 0.9):
        th = 2 * np.arccos(np.clip(c, 0, 1))
        A, B = ketv(0.0), ketv(th)
        K = [np.outer(A, E0.conj()), np.outer(B, E1.conj())]
        assert abs(np.vdot(E0, E1)) < TOL      # the crux: orthogonal inputs
        for N in (2, 4):
            d1 = fragment_distinguishability(broadcast, K, N, 1)
            d2 = fragment_distinguishability(broadcast, K, N, 2)
            ov = float(abs(np.vdot(A, B)))
            mn, tp = choi_cptp(K, N)
            good = (mn > -1e-9) and (tp < 1e-9)
            cptp_ok = cptp_ok and good
            rec_vals.append(d1)
            sys_vals.append(ov)
            print("  %-6.2f %-4d %-13.6f %-15.6f %-15.6f %s"
                  % (c, N, ov, d1, d2, "OK" if good else "FAIL"))
    print()

    c = 0.6
    K = [np.outer(ketv(0.0), E0.conj()),
         np.outer(ketv(2 * np.arccos(c)), E1.conj())]
    f1 = fragment_distinguishability(broadcast_one, K, 3, 1)
    f2 = fragment_distinguishability(broadcast_one, K, 3, 2)
    b1 = (f1 > 1 - 1e-9) and (f2 < 1e-9)
    print("  B-1  record written to fragment 1 ONLY:")
    print("       fragment 1 = %.6f, fragment 2 = %.6f   %s"
          % (f1, f2, "FIRES" if b1 else "DEAD -- reading a constant"))

    rec_const = (max(rec_vals) - min(rec_vals) < 1e-9) and (min(rec_vals) > 1 - 1e-9)
    sys_varies = (max(sys_vals) - min(sys_vals) > 1e-9)
    b2 = rec_const and sys_varies
    print("  B-2  record distance pinned at 1 across c:   %s" % rec_const)
    print("       system overlap tracks c (spread %.3f):  %s"
          % (max(sys_vals) - min(sys_vals), sys_varies))
    print("       discriminating pair                     %s"
          % ("FIRES" if b2 else "DEAD -- both or neither moved"))
    print("  B-3  Lambda_N CPTP from its own Choi:        %s"
          % ("PASS" if cptp_ok else "FAIL"))
    print()
    print("  => perfect record redundancy at EVERY fragment coexists with")
    print("     non-orthogonal post-branch system states (overlap up to 0.9).")
    print("     Theorem OBJ is FALSE for selection events, and retraction 8")
    print("     now has a working numeric behind it in both directions.")
    print()
    return b1 and b2 and cptp_ok


if __name__ == "__main__":
    print("OBJECTIVITY REBUILD -- both directions, controls that fire")
    print("=" * 84)
    a = direction_A()
    b = direction_B()
    print("=" * 84)
    print("RECONCILIATION")
    print("  A and B differ in ONE structural fact, verified in each. A has")
    print("  two non-orthogonal inputs, so the isometry must carry their")
    print("  overlap and the product identity binds. B's two Kraus act on")
    print("  ORTHOGONAL input subspaces (<0|1> = 0, asserted in code), so")
    print("  nothing is carried in and the label copies freely.")
    print()
    print("  Theorem OBJ, corrected scope: objectivity forces orthogonality")
    print("  for the RECORDING OF A PRE-EXISTING SUPERPOSITION, and not for")
    print("  a selection event that manufactures its own record.")
    print()
    print("STATUS: %s" % ("both directions PASS, all controls firing"
                          if (a and b) else "FAILURE -- see rows above"))
    assert a and b, "an objectivity control failed"
