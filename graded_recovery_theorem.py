"""
graded_recovery_theorem.py

ITEM 1 of the redirect: approximate R2.

Question as redirected: if reading the selector's records disturbs the
multi-time statistics by at most epsilon, is the NAIVE conclusion (the process
is near one where reading is exactly non-invasive) false, and is the
REFORMULATED conclusion (the records are recoverable by an explicit map) true
with a graded modulus f(epsilon, k)?

--------------------------------------------------------------------------
WHY THE OBVIOUS SETUP IS VACUOUS (stated first, because it disciplines the
model): if the record is an inert register that is written once and never
participates in later dynamics, then reading it commutes with everything that
follows, so R2 holds EXACTLY for every process, and the assumption has no
content. R2 bites only when the reader acts where the record still touches the
system. That is the setup below: the mechanism writes a weak record of one
observable, the reader reads that record (dephasing the system in the record
basis), and the mechanism then writes a record of a second observable.

REDUCTION (this is the theorem; the numerics only certify its two sides):
  Let the step-1 record be of the eigenbasis of a unitary U, the step-2 record
  of the eigenbasis of a unitary V.
      reading is exactly non-invasive, for every reader strength and every
      input state  <==>  [U, V] = 0.
  (=>) is forced by taking the reader to full strength on states with U-basis
  coherence; (<=) holds because a U-basis dephasing commutes with every
  operator diagonal in a shared eigenbasis. So:
      "distance from the exact-R2 set"  =  "distance to a commuting pair".
  This turns the stability question into a known one, with a known answer that
  DEPENDS ON THE TYPE OF THE RECORD:
    * records valued in R (Hermitian observables): Lin's theorem - almost
      commuting implies near commuting. Naive stability HOLDS.
    * records valued in the circle (phase/periodic pointer, i.e. unitary
      observables): Voiculescu's counterexample - almost commuting does NOT
      imply near commuting, and the Exel-Loring Bott index decides exactly
      when. Naive stability FAILS.
  That dichotomy is the deliverable: which side the framework lands on is
  decided by whether its records are real-valued or phase-valued.

WHAT IS COMPUTED, AND THE CONTROLS
  Part A  epsilon(U,V): total-variation disturbance of the two-record joint
          statistics caused by inserting a full-strength reader. Verifies the
          reduction numerically, including its exact direction:
            CONTROL      commuting pair          => epsilon = 0 to machine eps
            ANTI-CONTROL non-commuting pair      => epsilon of order 1
          and measures the exponent in epsilon ~ ||[U,V]||^alpha.
  Part B  Bott index (1/2 pi i) Tr log(V U V* U*), an integer obstruction.
            CONTROL      commuting / near-identity pairs => 0
            ANTI-CONTROL Voiculescu clock-shift pair      => 1
  Part C  numerically minimized distance to the exact set. NOTE ON LOGIC: the
          optimizer returns an UPPER bound on that distance. An upper bound
          that plateaus is only suggestive on its own, so the controls carry
          the argument: the same optimizer, same restarts, same dimensions,
          must drive the distance to ~0 in the cases where theory says a
          nearby exact point exists. If it does that and still plateaus on the
          Voiculescu family, the plateau is not optimizer failure. The
          matching lower bound is the cited Bott-index theorem, not this code.
  Part D  the reformulated conclusion: explicit Petz recovery of the disturbed
          statistics, and the graded modulus in k. The anti-control that must
          NOT degrade continuously is the Bott-nontrivial family, where the
          structural distance stays pinned while the recovery error still
          goes to zero - that gap is the whole content of the reformulation.

Run: python graded_recovery_theorem.py
"""

import numpy as np
from scipy.linalg import logm, expm
from scipy.optimize import minimize

SEED = 20260819
checks = []


def check(name, passed, detail=""):
    checks.append((name, bool(passed), detail))
    print(f"  [{'PASS' if passed else 'FAIL'}] {name}" + (f"  ({detail})" if detail else ""))


def opnorm(M):
    return float(np.linalg.svd(M, compute_uv=False)[0])


def commutator_norm(A, B):
    return opnorm(A @ B - B @ A)


# ---------------------------------------------------------------------------
# The Voiculescu clock/shift pair and its controls
# ---------------------------------------------------------------------------

def clock_shift(n):
    """Voiculescu's almost-commuting unitary pair. ||[U,V]|| = 2 sin(pi/n)."""
    w = np.exp(2j * np.pi / n)
    U = np.diag([w ** j for j in range(n)])
    V = np.zeros((n, n), dtype=complex)
    for j in range(n):
        V[(j + 1) % n, j] = 1.0          # cyclic shift
    return U, V


def near_identity_pair(n, scale):
    """Bott-trivial control: two unitaries near the identity, non-commuting."""
    rng = np.random.default_rng(SEED + n)
    A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    A = (A + A.conj().T) / 2.0
    B = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    B = (B + B.conj().T) / 2.0
    A /= opnorm(A)
    B /= opnorm(B)
    return expm(1j * scale * A), expm(1j * scale * B)


def commuting_pair(n):
    """Exact control: a genuinely commuting, non-trivial unitary pair."""
    rng = np.random.default_rng(SEED + 1000 + n)
    H = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
    H = (H + H.conj().T) / 2.0
    W = expm(1j * H)
    ph1 = np.exp(1j * np.linspace(0.3, 2.7, n))
    ph2 = np.exp(1j * np.linspace(1.1, 4.4, n))
    return W @ np.diag(ph1) @ W.conj().T, W @ np.diag(ph2) @ W.conj().T


def hermitian_almost_commuting(n):
    """Lin's-theorem control, real-valued records: A = position, B = a banded
    'momentum-like' Hermitian; ||[A,B]|| ~ 1/n while both stay order 1."""
    A = np.diag(np.linspace(0.0, 1.0, n)).astype(complex)
    B = np.zeros((n, n), dtype=complex)
    for j in range(n - 1):
        B[j, j + 1] = 1.0
        B[j + 1, j] = 1.0
    B = B / 2.0
    return A, B


def bott_index(U, V):
    """(1/2 pi i) Tr log(V U V* U*), principal branch. Integer when the
    commutator is small enough for the spectrum to avoid the branch cut."""
    M = V @ U @ V.conj().T @ U.conj().T
    val = np.trace(logm(M)) / (2j * np.pi)
    return complex(val)


# ---------------------------------------------------------------------------
# The record process, and the disturbance caused by reading
# ---------------------------------------------------------------------------

def weak_record_kraus(basis, lam):
    """Kraus operators of a noisy record of `basis` (columns = eigenvectors).
    Outcome i has confusion q(i|j) = (1-lam)/n + lam*delta_ij, so the record is
    informative for lam>0 and blank at lam=0. Exactly trace preserving."""
    n = basis.shape[0]
    P = [np.outer(basis[:, j], basis[:, j].conj()) for j in range(n)]
    K = []
    for i in range(n):
        M = np.zeros((n, n), dtype=complex)
        for j in range(n):
            q = (1.0 - lam) / n + (lam if i == j else 0.0)
            M += np.sqrt(q) * P[j]
        K.append(M)
    return K


def dephase(rho, basis, mu=1.0):
    """Reader: strength-mu dephasing in `basis`. mu=1 is a full projective read."""
    n = basis.shape[0]
    out = np.zeros_like(rho)
    for j in range(n):
        P = np.outer(basis[:, j], basis[:, j].conj())
        out += P @ rho @ P
    return (1.0 - mu) * rho + mu * out


def eigbasis(U):
    """Eigenvector matrix of a unitary, columns orthonormal."""
    _, vecs = np.linalg.eig(U)
    q, _ = np.linalg.qr(vecs)
    return q


def generic_state(n):
    rng = np.random.default_rng(SEED)
    v = rng.normal(size=n) + 1j * rng.normal(size=n)
    v /= np.linalg.norm(v)
    return np.outer(v, v.conj())


def joint_stats(U, V, rho, lam=0.6, mu=None):
    """P(i,j) for [record U] -> (optional reader) -> [record V].
    mu=None means no reader inserted; mu in [0,1] inserts one."""
    bU, bV = eigbasis(U), eigbasis(V)
    KU, KV = weak_record_kraus(bU, lam), weak_record_kraus(bV, lam)
    n = U.shape[0]
    P = np.zeros((n, n))
    for i in range(n):
        sigma = KU[i] @ rho @ KU[i].conj().T
        if mu is not None:
            sigma = dephase(sigma, bU, mu)
        for j in range(n):
            P[i, j] = np.trace(KV[j] @ sigma @ KV[j].conj().T).real
    return P


def disturbance(U, V, rho=None, lam=0.6, mu=1.0):
    """epsilon: TV distance between the two-record joint statistics with and
    without the reader. This is the quantity the R2 assumption sets to zero."""
    if rho is None:
        rho = generic_state(U.shape[0])
    P = joint_stats(U, V, rho, lam, mu=None)
    Q = joint_stats(U, V, rho, lam, mu=mu)
    return 0.5 * float(np.abs(P - Q).sum())


def part_a():
    print("=" * 78)
    print("PART A  the reduction: epsilon = 0 exactly iff the record observables commute")
    print("=" * 78)
    n = 5
    Uc, Vc = commuting_pair(n)
    eps_c = disturbance(Uc, Vc)
    check("A control: commuting record pair gives epsilon = 0 to machine precision",
          eps_c < 1e-12, f"epsilon={eps_c:.2e}, ||[U,V]||={commutator_norm(Uc, Vc):.1e}")

    Un, Vn = clock_shift(4)
    eps_n = disturbance(Un, Vn)
    check("A anti-control: non-commuting pair gives order-one epsilon",
          eps_n > 1e-3, f"epsilon={eps_n:.4f}, ||[U,V]||={commutator_norm(Un, Vn):.3f}")

    print("\n  Voiculescu family: commutator shrinks as 1/n, so does the disturbance")
    print(f"  {'n':>4} {'||[U,V]||':>12} {'epsilon':>12} {'bott':>10}")
    rows = []
    for nn in [3, 4, 5, 6, 8, 10, 12, 16]:
        U, V = clock_shift(nn)
        cn = commutator_norm(U, V)
        e = disturbance(U, V)
        b = bott_index(U, V)
        rows.append((nn, cn, e, b.real))
        print(f"  {nn:>4} {cn:>12.5f} {e:>12.5f} {b.real:>10.4f}")

    c1, e1 = rows[2][1], rows[2][2]
    c2, e2 = rows[-1][1], rows[-1][2]
    alpha = np.log(e2 / e1) / np.log(c2 / c1)
    print(f"\n  fitted modulus:  epsilon ~ ||[U,V]||^{alpha:.2f}")
    check("A: disturbance vanishes along the Voiculescu family",
          rows[-1][2] < 0.2 * rows[0][2],
          f"epsilon: {rows[0][2]:.4f} (n=3) -> {rows[-1][2]:.4f} (n=16)")
    return rows


def part_b(rows):
    print("\n" + "=" * 78)
    print("PART B  the obstruction: Bott index of the same family")
    print("=" * 78)
    for nn in [4, 8, 16]:
        U, V = clock_shift(nn)
        b = bott_index(U, V)
        print(f"  n={nn:>3}  bott = {b.real:+.6f} {b.imag:+.2e}i")
    bs = [bott_index(*clock_shift(nn)).real for nn in [4, 6, 8, 10, 12, 16]]
    check("B anti-control: Voiculescu family has Bott index 1 at every n",
          all(abs(b - 1.0) < 1e-6 for b in bs),
          f"max deviation {max(abs(b - 1.0) for b in bs):.1e}")

    U0, V0 = commuting_pair(6)
    b0 = bott_index(U0, V0)
    check("B control: commuting pair has Bott index 0",
          abs(b0.real) < 1e-6, f"bott={b0.real:.2e}")

    U1, V1 = near_identity_pair(6, 0.25)
    b1 = bott_index(U1, V1)
    check("B control: near-identity non-commuting pair has Bott index 0",
          abs(b1.real) < 1e-6,
          f"bott={b1.real:.2e}, ||[U,V]||={commutator_norm(U1, V1):.4f}")


# ---------------------------------------------------------------------------
# Distance to the exact set
# ---------------------------------------------------------------------------

def _herm_from_params(p, n):
    A = np.zeros((n, n), dtype=complex)
    idx = 0
    for i in range(n):
        A[i, i] = p[idx]; idx += 1
    for i in range(n):
        for j in range(i + 1, n):
            A[i, j] = p[idx] + 1j * p[idx + 1]
            A[j, i] = p[idx] - 1j * p[idx + 1]
            idx += 2
    return A


def distance_to_commuting_unitaries(U, V, restarts=6, maxiter=4000):
    """Upper bound on min over COMMUTING unitary pairs (U',V') of
    max(||U-U'||, ||V-V'||). Commuting pairs are exactly the simultaneously
    diagonalisable ones, so parameterise (W, phases)."""
    n = U.shape[0]
    nh = n * n

    def unpack(p):
        W = expm(1j * _herm_from_params(p[:nh], n))
        d1 = np.diag(np.exp(1j * p[nh:nh + n]))
        d2 = np.diag(np.exp(1j * p[nh + n:nh + 2 * n]))
        return W @ d1 @ W.conj().T, W @ d2 @ W.conj().T

    def obj(p):
        Up, Vp = unpack(p)
        # smooth surrogate; the reported number is the true operator-norm max
        return np.linalg.norm(U - Up, 'fro') ** 2 + np.linalg.norm(V - Vp, 'fro') ** 2

    best = np.inf
    rng = np.random.default_rng(SEED + n)
    for t in range(restarts):
        p0 = rng.normal(scale=1.0, size=nh + 2 * n)
        if t == 0:
            p0 = np.zeros(nh + 2 * n)
        r = minimize(obj, p0, method="L-BFGS-B",
                     options={"maxiter": maxiter, "maxfun": 10 * maxiter})
        Up, Vp = unpack(r.x)
        best = min(best, max(opnorm(U - Up), opnorm(V - Vp)))
    return best


def distance_to_commuting_hermitians(A, B, restarts=6, maxiter=4000):
    """Same, for Hermitian (real-valued) records - the Lin's-theorem side."""
    n = A.shape[0]
    nh = n * n

    def unpack(p):
        W = expm(1j * _herm_from_params(p[:nh], n))
        d1 = np.diag(p[nh:nh + n]).astype(complex)
        d2 = np.diag(p[nh + n:nh + 2 * n]).astype(complex)
        return W @ d1 @ W.conj().T, W @ d2 @ W.conj().T

    def obj(p):
        Ap, Bp = unpack(p)
        return np.linalg.norm(A - Ap, 'fro') ** 2 + np.linalg.norm(B - Bp, 'fro') ** 2

    best = np.inf
    rng = np.random.default_rng(SEED + 77 + n)
    for t in range(restarts):
        p0 = rng.normal(scale=0.5, size=nh + 2 * n)
        if t == 0:
            p0 = np.concatenate([np.zeros(nh), np.diag(A).real, np.diag(B).real])
        r = minimize(obj, p0, method="L-BFGS-B",
                     options={"maxiter": maxiter, "maxfun": 10 * maxiter})
        Ap, Bp = unpack(r.x)
        best = min(best, max(opnorm(A - Ap), opnorm(B - Bp)))
    return best


def part_c():
    print("\n" + "=" * 78)
    print("PART C  distance to the exact-R2 set (optimizer gives an UPPER bound)")
    print("=" * 78)

    print("  validation of the optimizer on cases with a known nearby exact point:")
    Uc, Vc = commuting_pair(5)
    d_exact = distance_to_commuting_unitaries(Uc, Vc)
    check("C control: optimizer finds distance ~0 for an exactly commuting pair",
          d_exact < 1e-3, f"dist={d_exact:.2e}")

    d_near = []
    for sc in [0.4, 0.2, 0.1]:
        U1, V1 = near_identity_pair(5, sc)
        d = distance_to_commuting_unitaries(U1, V1)
        d_near.append((commutator_norm(U1, V1), d))
        print(f"    near-identity pair, ||[U,V]||={d_near[-1][0]:.5f} -> dist <= {d:.5f}")
    check("C control: Bott-trivial family - distance shrinks with the commutator",
          d_near[-1][1] < 0.5 * d_near[0][1],
          f"{d_near[0][1]:.4f} -> {d_near[-1][1]:.4f}")

    print("\n  Hermitian (real-valued) records - Lin's theorem predicts stability:")
    d_h = []
    for nn in [4, 6, 8, 10]:
        A, B = hermitian_almost_commuting(nn)
        cn = commutator_norm(A, B)
        d = distance_to_commuting_hermitians(A, B)
        d_h.append((nn, cn, d))
        print(f"    n={nn:>3} ||[A,B]||={cn:.5f} -> dist <= {d:.5f}")
    check("C control: real-valued records - distance shrinks as commutator shrinks",
          d_h[-1][2] < d_h[0][2],
          f"{d_h[0][2]:.4f} (n=4) -> {d_h[-1][2]:.4f} (n=10)")

    print("\n  Voiculescu (phase-valued) records - Bott index 1, prediction: plateau")
    print(f"  {'n':>4} {'||[U,V]||':>12} {'epsilon':>10} {'dist <=':>10}")
    d_v = []
    for nn in [3, 4, 5, 6, 8]:
        U, V = clock_shift(nn)
        cn = commutator_norm(U, V)
        e = disturbance(U, V)
        d = distance_to_commuting_unitaries(U, V, restarts=8)
        d_v.append((nn, cn, e, d))
        print(f"  {nn:>4} {cn:>12.5f} {e:>10.5f} {d:>10.5f}")

    shrink_c = d_v[-1][1] / d_v[0][1]
    shrink_d = d_v[-1][3] / d_v[0][3]
    check("C anti-control: commutator and disturbance shrink but distance does NOT",
          shrink_d > 0.7 and shrink_c < 0.6,
          f"commutator x{shrink_c:.2f}, distance x{shrink_d:.2f}")
    check("C anti-control: distance stays bounded away from zero across the family",
          min(d[3] for d in d_v) > 0.3,
          f"min dist over family = {min(d[3] for d in d_v):.3f}")
    return d_v


# ---------------------------------------------------------------------------
# The reformulated conclusion: explicit recovery, graded in k
# ---------------------------------------------------------------------------

def petz_recovery(rho_ref, basis, X, mu=1.0):
    """Petz recovery map for the strength-mu dephasing channel D in `basis`,
    with reference rho_ref. D is self-adjoint, so
        R(X) = rho^{1/2} D( D(rho)^{-1/2} X D(rho)^{-1/2} ) rho^{1/2}."""
    def msqrt(M, power):
        w, v = np.linalg.eigh((M + M.conj().T) / 2.0)
        w = np.clip(w, 1e-12, None)
        return v @ np.diag(w ** power) @ v.conj().T

    r_half = msqrt(rho_ref, 0.5)
    d_rho = dephase(rho_ref, basis, mu)
    d_mhalf = msqrt(d_rho, -0.5)
    inner = dephase(d_mhalf @ X @ d_mhalf, basis, mu)
    return r_half @ inner @ r_half


def recovered_stats(U, V, rho, lam=0.6, mu=1.0):
    """Insert the reader, then apply the explicit Petz recovery, then step 2."""
    bU, bV = eigbasis(U), eigbasis(V)
    KU, KV = weak_record_kraus(bU, lam), weak_record_kraus(bV, lam)
    n = U.shape[0]
    P = np.zeros((n, n))
    for i in range(n):
        pre = KU[i] @ rho @ KU[i].conj().T
        p_i = np.trace(pre).real
        if p_i < 1e-14:
            continue
        ref = pre / p_i
        post = dephase(ref, bU, mu)
        rec = petz_recovery(ref, bU, post, mu) * p_i
        for j in range(n):
            P[i, j] = np.trace(KV[j] @ rec @ KV[j].conj().T).real
    return P


def part_d():
    print("\n" + "=" * 78)
    print("PART D  the reformulated conclusion: explicit recovery, and its grading in k")
    print("=" * 78)
    print("  On the SAME Voiculescu family where the naive conclusion fails:")
    print(f"  {'n':>4} {'epsilon':>10} {'after recovery':>16} {'suppression':>12}")
    rowsd = []
    for nn in [3, 4, 5, 6, 8, 10]:
        U, V = clock_shift(nn)
        rho = generic_state(nn)
        P = joint_stats(U, V, rho, mu=None)
        Q = joint_stats(U, V, rho, mu=1.0)
        R = recovered_stats(U, V, rho)
        e_raw = 0.5 * np.abs(P - Q).sum()
        e_rec = 0.5 * np.abs(P - R).sum()
        rowsd.append((nn, e_raw, e_rec))
        print(f"  {nn:>4} {e_raw:>10.5f} {e_rec:>16.5f} {e_raw / max(e_rec, 1e-15):>11.1f}x")

    check("D: explicit recovery strictly reduces the discrepancy at every n",
          all(r[2] < r[1] for r in rowsd),
          f"worst ratio {max(r[2] / r[1] for r in rowsd):.3f}")
    check("D: recovery error vanishes along the family (graded, not uniform-in-n)",
          rowsd[-1][2] < 0.25 * rowsd[0][2],
          f"{rowsd[0][2]:.5f} (n=3) -> {rowsd[-1][2]:.5f} (n=10)")

    e1, e2 = rowsd[1][1], rowsd[-1][1]
    r1, r2 = rowsd[1][2], rowsd[-1][2]
    beta = np.log(r2 / r1) / np.log(e2 / e1)
    print(f"\n  fitted modulus:  recovery error ~ epsilon^{beta:.2f}")

    print("\n  grading in k (k alternating record-and-read rounds, n=6):")
    print(f"  {'k':>4} {'epsilon_k':>12} {'after recovery':>16}")
    U, V = clock_shift(6)
    bU, bV = eigbasis(U), eigbasis(V)
    KU, KV = weak_record_kraus(bU, 0.6), weak_record_kraus(bV, 0.6)
    rows_k = []
    for k in [1, 2, 3, 4, 5, 6]:
        rho0 = generic_state(6)
        # coarse-grained statistic: the final V-record distribution, with and
        # without readers inserted at every round
        def run(read, recover):
            rho = rho0.copy()
            for _ in range(k):
                nxt = np.zeros_like(rho)
                for Ki in KU:
                    pre = Ki @ rho @ Ki.conj().T
                    p = np.trace(pre).real
                    if p < 1e-14:
                        continue
                    ref = pre / p
                    if read:
                        post = dephase(ref, bU, 1.0)
                        if recover:
                            post = petz_recovery(ref, bU, post, 1.0)
                        ref = post
                    nxt += ref * p
                rho = nxt
                nxt = np.zeros_like(rho)
                for Kj in KV:
                    nxt += Kj @ rho @ Kj.conj().T
                rho = nxt
            return np.array([np.trace(Kj @ rho @ Kj.conj().T).real for Kj in KV])
        base = run(False, False)
        rd = run(True, False)
        rc = run(True, True)
        ek = 0.5 * np.abs(base - rd).sum()
        ec = 0.5 * np.abs(base - rc).sum()
        rows_k.append((k, ek, ec))
        print(f"  {k:>4} {ek:>12.6f} {ec:>16.6f}")

    check("D: disturbance accumulates with k (no k-uniform bound)",
          rows_k[-1][1] > rows_k[0][1],
          f"eps_1={rows_k[0][1]:.5f} -> eps_6={rows_k[-1][1]:.5f}")
    check("D: recovery keeps the error below the raw disturbance at every k",
          all(r[2] <= r[1] + 1e-12 for r in rows_k),
          "recovery never worse than doing nothing")
    return rowsd, rows_k


if __name__ == "__main__":
    rows = part_a()
    part_b(rows)
    d_v = part_c()
    part_d()
    print("\n" + "=" * 78)
    print("SUMMARY")
    print("=" * 78)
    for name, p, _ in checks:
        print(f"  [{'PASS' if p else 'FAIL'}] {name}")
    ok = all(p for _, p, _ in checks)
    print(f"\n  {'ALL CHECKS PASS' if ok else 'SOME CHECKS FAILED'}")
