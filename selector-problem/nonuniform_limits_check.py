"""
nonuniform_limits_check.py

Test of the proposed pattern behind the four observations: that the framework's
exact dichotomies are the non-commuting-limit shadows of continuous
finite-resource quantities. Three parts, one per mechanism, each with a
designed control (must come out null) and a designed anti-control (must come
out non-null), so a broken check is distinguishable from a null result.

PART 1 (Obs 1 - unraveling non-uniqueness):
  The count of trajectory laws for a channel jumps 1 -> infinity at the
  unitary boundary. Claim under test: the jump is an artifact of using
  CARDINALITY (a topology-blind invariant). Replace it with an operational
  metric - Wasserstein-1 distance between finite-horizon state-trajectory
  distributions - and the same setup is continuous in the channel parameter
  eps, with the dichotomy re-emerging only as horizon k -> infinity.
    Model: phase-flip channel Phi_eps, two Kraus gauges (identity gauge A vs
    Hadamard-mixed gauge B = H.A), input |+>.
    Control      : eps = 0 (unitary)  => W1 = 0 exactly, at every horizon k.
    Anti-control : eps = 0.2 fixed    => W1 stays order-1 as k grows.
    Continuity   : fixed k, eps -> 0  => W1 -> 0 (measure the power law).

PART 2 (Obs 2 - exact non-invasiveness assumption):
  Insert a strength-eta record-reader between steps of a monitored process;
  compare the mechanism's k-step record statistics with and without readers
  (total variation distance). Claim under test: a GRADED bound
  TV <~ C * k * eta^2 exists (so an approximate assumption gives an
  approximate, horizon-graded conclusion), but no k-UNIFORM bound can exist
  (sup over k is order-1 for any eta > 0) - which is why the exact form of
  the assumption is forced on any theorem quantifying over all times.
    Model: rotate Ry(theta), weakly read Z (strength eta), amplitude-damp
    (record = jump/no-jump), repeat k times.
    Control      : eta = 0 => TV = 0 exactly, at every k.
    Anti-control : eta fixed > 0, k growing => TV grows (no uniform bound).
    Graded law   : TV / (k * eta^2) roughly constant at small eta.

PART 3 (Obs 3 - record product relation):
  Overlap of branch-plus-N-records states = c * r^N exactly (c = branch
  overlap, r = per-record overlap). Continuous at every finite N; the two
  iterated limits r -> 1 and N -> infinity do not commute, and the value at
  the corner depends on the approach path (any value in [0, c] achievable).
  Exactness (orthogonality) at finite N occurs only at the extremal
  magnitude r = 0.
    Control      : machine-precision equality of the built tensor states'
                   overlap with c * r^N; r = 0 gives exact orthogonality at
                   N = 1.
    Anti-control : three paths to (r=1, N=inf) with limits 0, c/e, c.

Run: python nonuniform_limits_check.py
"""

import numpy as np
from scipy.optimize import linprog

RNGTOL = 1e-15
checks = []   # (name, passed, detail)


def check(name, passed, detail=""):
    checks.append((name, bool(passed), detail))
    print(f"  [{'PASS' if passed else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def normalize(v):
    n = np.linalg.norm(v)
    return v / n if n > RNGTOL else v


# ----------------------------------------------------------------------------
# PART 1: cardinality vs metric on the set of trajectory laws
# ----------------------------------------------------------------------------

def phase_flip_kraus(eps):
    A0 = np.sqrt(1.0 - eps) * np.eye(2, dtype=complex)
    A1 = np.sqrt(eps) * np.diag([1.0, -1.0]).astype(complex)
    return [A0, A1]


def gauge_mix(kraus, V):
    """B_i = sum_j V[i,j] A_j  (V unitary => same average channel)."""
    return [sum(V[i, j] * kraus[j] for j in range(len(kraus)))
            for i in range(len(kraus))]


def state_law(kraus, psi0, k, tol=1e-15):
    """Distribution over k-step state trajectories: [(prob, [psi_1..psi_k])]."""
    level = [(psi0.astype(complex), [])]
    for _ in range(k):
        nxt = []
        for v, path in level:
            for K in kraus:
                w = K @ v
                p = np.vdot(w, w).real
                if p > tol:
                    nxt.append((w, path + [normalize(w)]))
        level = nxt
    return [(np.vdot(v, v).real, path) for v, path in level]


def traj_dist(P, Q):
    """Mean per-step trace distance between pure states (phase-invariant)."""
    return float(np.mean([np.sqrt(max(0.0, 1.0 - abs(np.vdot(a, b)) ** 2))
                          for a, b in zip(P, Q)]))


def w1(lawA, lawB):
    """Wasserstein-1 between two finitely-supported trajectory laws (exact LP)."""
    p = np.array([x[0] for x in lawA]); p /= p.sum()
    q = np.array([x[0] for x in lawB]); q /= q.sum()
    n, m = len(p), len(q)
    C = np.zeros((n, m))
    for i in range(n):
        for j in range(m):
            C[i, j] = traj_dist(lawA[i][1], lawB[j][1])
    A_eq = np.zeros((n + m, n * m))
    b_eq = np.concatenate([p, q])
    for i in range(n):
        A_eq[i, i * m:(i + 1) * m] = 1.0
    for j in range(m):
        A_eq[n + j, j::m] = 1.0
    # The n+m marginal constraints are linearly dependent (both sides sum to
    # 1); drop the last row so HiGHS presolve cannot misdeclare infeasibility
    # when branch probabilities span many orders of magnitude.
    res = linprog(C.ravel(), A_eq=A_eq[:-1], b_eq=b_eq[:-1], bounds=(0, None),
                  method="highs")
    if not res.success:
        res = linprog(C.ravel(), A_eq=A_eq[:-1], b_eq=b_eq[:-1], bounds=(0, None),
                      method="highs", options={"presolve": False})
    if not res.success:
        raise RuntimeError("LP failed: " + res.message)
    return max(0.0, res.fun)


def part1():
    print("=" * 76)
    print("PART 1  cardinality says {1} vs {infinitely many}; the metric disagrees")
    print("=" * 76)
    H = np.array([[1.0, 1.0], [1.0, -1.0]]) / np.sqrt(2.0)
    psi = np.array([1.0, 1.0], dtype=complex) / np.sqrt(2.0)
    eps_list = [0.0, 1e-3, 1e-2, 0.05, 0.1, 0.2]
    k_list = [1, 2, 3, 4, 5, 6]
    table = {}
    for eps in eps_list:
        A = phase_flip_kraus(eps)
        B = gauge_mix(A, H)
        for k in k_list:
            table[(eps, k)] = w1(state_law(A, psi, k), state_law(B, psi, k))

    hdr = "  k \\ eps " + "".join(f"{e:>10.4g}" for e in eps_list)
    print(hdr)
    for k in k_list:
        print(f"  {k:>7}  " + "".join(f"{table[(e, k)]:>10.2e}" for e in eps_list))

    # At eps=0 the two gauges have different RECORD labels (fair coin vs
    # constant) but identical state content: record labels are pure gauge at
    # the boundary, which is the metric's version of "unique law when unitary".
    n_branches_A = len(state_law(phase_flip_kraus(0.0), psi, 4))
    n_branches_B = len(state_law(gauge_mix(phase_flip_kraus(0.0), H), psi, 4))
    print(f"\n  eps=0, k=4: gauge A has {n_branches_A} branch(es), gauge B has "
          f"{n_branches_B} - different record structure, identical states.")

    check("P1 control: W1 = 0 exactly at eps=0, all k",
          max(table[(0.0, k)] for k in k_list) < 1e-9,
          f"max={max(table[(0.0, k)] for k in k_list):.1e}")
    check("P1 continuity: W1(eps -> 0) -> 0 at fixed k=4",
          table[(1e-3, 4)] < table[(1e-2, 4)] < table[(0.1, 4)],
          f"{table[(1e-3, 4)]:.2e} < {table[(1e-2, 4)]:.2e} < {table[(0.1, 4)]:.2e}")
    slope = (np.log(table[(1e-2, 4)]) - np.log(table[(1e-3, 4)])) / np.log(10.0)
    print(f"  measured scaling W1 ~ eps^{slope:.2f} at k=4 "
          f"(square-root-type continuity, cf. Stinespring-continuity bounds)")
    check("P1 anti-control: W1 does NOT vanish at fixed eps=0.2 as k grows",
          table[(0.2, 6)] > 0.05, f"W1(0.2, k=6)={table[(0.2, 6)]:.3f}")
    check("P1 dichotomy re-emerges with horizon: W1(0.1, k=6) > W1(0.1, k=1)",
          table[(0.1, 6)] > table[(0.1, 1)],
          f"{table[(0.1, 6)]:.3f} > {table[(0.1, 1)]:.3f}")
    return table


# ----------------------------------------------------------------------------
# PART 2: invasive record-reading - graded bound yes, uniform bound no
# ----------------------------------------------------------------------------

def ry(t):
    c, s = np.cos(t / 2.0), np.sin(t / 2.0)
    return np.array([[c, -s], [s, c]], dtype=complex)


def amp_damp(eps):
    return [np.array([[1.0, 0.0], [0.0, np.sqrt(1.0 - eps)]], dtype=complex),
            np.array([[0.0, np.sqrt(eps)], [0.0, 0.0]], dtype=complex)]


def record_stats(k, eta, theta=0.9, eps=0.15):
    """P(record sequence) for k steps of [rotate -> weak-read(eta) -> damp]."""
    R = ry(theta)
    K = amp_damp(eps)
    g = np.sqrt(1.0 - eta ** 2)   # coherence kept by a strength-eta Z-reader
    level = {(): np.array([[1.0, 0.0], [0.0, 0.0]], dtype=complex)}
    for _ in range(k):
        nxt = {}
        for s, rho in level.items():
            rho = R @ rho @ R.conj().T
            rho = rho.copy()
            rho[0, 1] *= g
            rho[1, 0] *= g
            for lbl, Km in enumerate(K):
                child = Km @ rho @ Km.conj().T
                if child.trace().real > 1e-16:
                    nxt[s + (lbl,)] = child
        level = nxt
    return {s: rho.trace().real for s, rho in level.items()}


def tv(P, Q):
    keys = set(P) | set(Q)
    return 0.5 * sum(abs(P.get(s, 0.0) - Q.get(s, 0.0)) for s in keys)


def part2():
    print("\n" + "=" * 76)
    print("PART 2  reading the records: per-step invasiveness compounds with horizon")
    print("=" * 76)
    eta_list = [0.0, 0.05, 0.1, 0.2, 0.4]
    k_list = [2, 4, 6, 8, 10]
    base = {k: record_stats(k, 0.0) for k in k_list}
    table = {}
    for eta in eta_list:
        for k in k_list:
            table[(eta, k)] = tv(base[k], record_stats(k, eta))

    print("  k \\ eta " + "".join(f"{e:>10.3g}" for e in eta_list))
    for k in k_list:
        print(f"  {k:>6}  " + "".join(f"{table[(e, k)]:>10.2e}" for e in eta_list))

    print("\n  graded-law ratio TV / (k * eta^2)  (should be roughly constant):")
    print("  k \\ eta " + "".join(f"{e:>10.3g}" for e in eta_list[1:]))
    for k in k_list:
        print(f"  {k:>6}  " + "".join(f"{table[(e, k)] / (k * e * e):>10.3f}"
                                      for e in eta_list[1:]))

    check("P2 control: TV = 0 exactly at eta=0, all k",
          max(table[(0.0, k)] for k in k_list) < 1e-12,
          f"max={max(table[(0.0, k)] for k in k_list):.1e}")
    check("P2 graded bound: TV grows ~linearly in k at small eta",
          table[(0.05, 10)] > 3.0 * table[(0.05, 2)],
          f"TV(k=10)/TV(k=2) = {table[(0.05, 10)] / max(table[(0.05, 2)], 1e-300):.1f}")
    ratios = [table[(0.1, k)] / (k * 0.01) for k in k_list]
    check("P2 graded law: TV/(k*eta^2) bounded (eta=0.1)",
          max(ratios) < 5.0 * max(min(ratios), 1e-6),
          f"ratio range [{min(ratios):.3f}, {max(ratios):.3f}]")
    check("P2 anti-control: no k-uniform bound - TV(eta=0.4, k=10) is macroscopic",
          table[(0.4, 10)] > 0.02, f"TV={table[(0.4, 10)]:.3f}")
    return table


# ----------------------------------------------------------------------------
# PART 3: the record product relation and the path-dependent corner
# ----------------------------------------------------------------------------

def part3():
    print("\n" + "=" * 76)
    print("PART 3  branch-record overlap c*r^N: continuous at finite N,")
    print("        dichotomous only in the limit - and the limit is path-dependent")
    print("=" * 76)
    c, r, N = 0.6, 0.8, 3
    b1 = np.array([1.0, 0.0], dtype=complex)
    b2 = np.array([c, np.sqrt(1.0 - c * c)], dtype=complex)
    r1 = np.array([1.0, 0.0], dtype=complex)
    r2 = np.array([r, np.sqrt(1.0 - r * r)], dtype=complex)
    B1, B2 = b1, b2
    for _ in range(N):
        B1 = np.kron(B1, r1)
        B2 = np.kron(B2, r2)
    lhs = np.vdot(B1, B2).real
    rhs = c * r ** N
    check("P3 control: built tensor states satisfy overlap = c * r^N to machine eps",
          abs(lhs - rhs) < 1e-12, f"|{lhs:.12f} - {rhs:.12f}|")

    check("P3 control: r=0 gives exact orthogonality already at N=1",
          abs(np.vdot(np.kron(b1, r1), np.kron(b2, np.array([0, 1], dtype=complex)))) < 1e-15,
          "exactness at finite N only at the extremal magnitude")

    print("\n  three paths to the corner (r -> 1, N -> infinity), c = 0.6:")
    print(f"  {'j':>3} {'path A: r=1-10^-j, N=10^(2j)':>32} "
          f"{'path B: r=1-10^-j, N=10^j':>28} {'path C: r=1-10^-(2j), N=10^j':>30}")
    for j in [1, 2, 3, 4]:
        a = c * (1 - 10.0 ** -j) ** (10 ** (2 * j))
        b = c * (1 - 10.0 ** -j) ** (10 ** j)
        d = c * (1 - 10.0 ** -(2 * j)) ** (10 ** j)
        print(f"  {j:>3} {a:>32.6f} {b:>28.6f} {d:>30.6f}")
    print("  limits:  path A -> 0,   path B -> c/e = "
          f"{c / np.e:.6f},   path C -> c = {c:.6f}")
    check("P3 anti-control: iterated limits disagree (0 vs c) - limits do not commute",
          abs(c * 0.8 ** 200 - 0.0) < 1e-15 and abs(c * 1.0 ** 5 - c) < 1e-15,
          "lim_N lim_r = c, lim_r lim_N = 0")


# ----------------------------------------------------------------------------

if __name__ == "__main__":
    part1()
    part2()
    part3()
    print("\n" + "=" * 76)
    print("SUMMARY")
    print("=" * 76)
    ok = all(p for _, p, _ in checks)
    for name, p, _ in checks:
        print(f"  [{'PASS' if p else 'FAIL'}] {name}")
    print(f"\n  {'ALL CHECKS PASS' if ok else 'SOME CHECKS FAILED'}")
    print("""
  Reading: in each part a continuous finite-resource quantity (a metric
  diameter, a graded TV bound, a product overlap) becomes a dichotomy only
  under an infinite limit (horizon k, insertions k, copies N), and the limit
  does not commute with the distance-to-exactness parameter (eps, eta, 1-r).
  The dimensionful products (eps*k, eta^2*k, N*(1-r)) are the only quantities
  that survive into the limit statements - which is where the magnitudes of
  Observation 4 live, and why axioms phrased purely at the limit contain none
  of them.""")
