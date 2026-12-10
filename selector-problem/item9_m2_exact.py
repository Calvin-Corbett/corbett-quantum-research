"""
Item 9 audit, part 2 -- M2 (and M1) promoted from Monte Carlo / float
to exact validation.

What M2 was
----------
`core_note_checks.py` M2 validates the record-resolved exact tree
enumerator (`exact_record_resolved`) against trajectory Monte Carlo --
but only at ONE parameter point: prep |+>_A with BC in
cos(pi/8)|00> + sin(pi/8)|11>, PR instrument, A measured at pi/4
between events, B in Z after, C in X after, N = 2e5. The enumerator
is what the multi-time comb claim rests on, so M2 is the only
evidence the enumerator itself is right -- and a single-point MC
check inherits the item-9 doubt: a bug that only shows away from
the sampled point, or in a leg the sampled distribution cannot see,
is invisible to it.

What this file does (own calculation; exact arithmetic in Q(sqrt(2));
no repo code run)
--------------------------------------------------------------------
The protocol, in the originals' notation: rho0 = |+><+|_A (x)
c|00> + s|11> on BC, c = cos(pi/8), s = sin(pi/8); PR instrument
Lambda_PR on AB (branches (a,b), Kraus sqrt(P_PR(x,y,a,b)) |ab><xy|,
P_PR = 1/2 iff a(+)b = x&y); event 1 -> (a1,b1); A measured in the
pi/4 basis -> m1; event 2 -> (a2,b2); B measured in Z -> m2;
C measured in X -> m3. Joint over (a1,b1,m1,a2,b2,m2,m3), 128 cells.

A. Closed form, derived by hand (see item9-m2-audit.md) and proved
   here against an independent implementation path -- the direct
   Kraus/Luders computation, which never uses the closed-form
   factorization and never normalizes a state: for each of the 32
   prefixes (a1,b1,m1,a2,b2) the unnormalized state is built from
   scratch, and the m2/m3 splits are direct traces.
       P(a1,b1,m1,a2,b2,m2,m3)
         = p1(a1,b1) * q1(m1|a1) * p2(a2,b2|b1,m1) * [m2=b2] * 1/2
       p1(a,b) = (6+sqrt2)/16 if a(+)b=0, (2-sqrt2)/16 if a(+)b=1
       q1(m|a) = (2+sqrt2)/4 if m=a, (2-sqrt2)/4 if m!=a
       p2(a2,b2|b1,m1) = 1/2 on a2(+)b2=0, 0 else, if b1=0;
                        = (1/2) P_A(0|m1) on a2(+)b2=0,
                          (1/2) P_A(1|m1) on a2(+)b2=1, if b1=1
       P_A(0|m1) = (2+sqrt2)/4 if m1=0, (2-sqrt2)/4 if m1=1
   Check A: closed form == direct path, difference exactly 0 on all
   128 cells. Normalization sum P = 1 exactly; 48 nonzero cells.
   Also proved as computed facts inside A: m2 = b2 deterministically,
   and P(m3=0) = P(m3=1) = P(prefix)/2 for every prefix -- the
   uniformity that makes the S3 blind spot possible.

B. Exact branch-tree enumerator (own reimplementation of the shipped
   algorithm -- normalize at each step, skip exactly-zero branches)
   vs the closed form, all 128 cells: differences exactly 0. Plus a
   verbatim float copy of the shipped enumerator vs the closed form
   (max abs diff < 1e-12): the shipped float numbers equal the exact
   ones.

C. M1 promoted to exact: the Choi matrices of Lambda_PR and of each
   component E_ab are computed exactly (via the shipped choi()
   definition). J(Lambda) is diagonal in the computational basis
   (proved by exact zero off-diagonals), min eigenvalue 0 (PSD),
   Tr_out J = I/4 exactly (TP), each component Choi PSD (diagonal,
   min 0), sum_ab J(E_ab) = J(Lambda) exactly, and the Kraus
   completeness sum K^dagger K = I_4 exactly.

D. Sabotage controls (exact TVD against the closed form):
     S1  PR table uses OR instead of AND (both events).
     S2  m1 measured in Z (theta=0) instead of pi/4.
     S3  C's post-event-1 conditional state replaced -- three
         variants: maximally mixed I/2; swapped conditional
         weights (w0<->w1); |0><0|. ALL have TVD EXACTLY 0: the
         shipped M2 check cannot see C's conditional Z-populations
         at all, because m3 is uniform for EVERY Z-diagonal C state.
         This is the item-9 blind spot for M2, exhibited.
     S3' C replaced by |+><+| (Z-coherence): fires, TVD = 1/2
         exactly -- the check sees coherence errors, not
         population errors.
     S4  A X-dephased before event 2 (flattens P_A to (1/2,1/2)):
         fires, TVD = sqrt(2)/8 exactly.
     S5  small first-event branches (a1(+)b1=1) dropped, output
         renormalized: fires, TVD = (2-sqrt2)/8 exactly.
     S6  event 2 uses the flipped B input value (1-b1): fires,
         TVD = 1/2 exactly.

Exit code 0 iff every check passes. Prints a summary table.
"""
import sys
from fractions import Fraction

import numpy as np
from collections import defaultdict

# ---------------------------------------------------------------- exact Q(sqrt(2))


def _as_q2(o):
    if isinstance(o, Q2):
        return o
    if isinstance(o, (int, Fraction)):
        return Q2(o, 0)
    raise TypeError(f"not a Q(sqrt2) value: {o!r}")


class Q2:
    """Exact element of Q(sqrt(2)): a + b*sqrt(2), a, b Fractions."""

    __slots__ = ("a", "b")

    def __init__(self, a=0, b=0):
        self.a = a if isinstance(a, Fraction) else Fraction(a)
        self.b = b if isinstance(b, Fraction) else Fraction(b)

    def __add__(self, o):
        o = _as_q2(o)
        return Q2(self.a + o.a, self.b + o.b)

    __radd__ = __add__

    def __sub__(self, o):
        o = _as_q2(o)
        return Q2(self.a - o.a, self.b - o.b)

    def __rsub__(self, o):
        return _as_q2(o) - self

    def __mul__(self, o):
        o = _as_q2(o)
        return Q2(self.a * o.a + 2 * self.b * o.b,
                  self.a * o.b + self.b * o.a)

    __rmul__ = __mul__

    def __truediv__(self, o):
        o = _as_q2(o)
        den = o.a * o.a - 2 * o.b * o.b
        assert den != 0, "division by zero in Q(sqrt2)"
        return Q2((self.a * o.a - 2 * self.b * o.b) / den,
                  (self.b * o.a - self.a * o.b) / den)

    def __neg__(self):
        return Q2(-self.a, -self.b)

    def __eq__(self, o):
        o = _as_q2(o)
        return self.a == o.a and self.b == o.b

    def __ne__(self, o):
        return not self == o

    def __hash__(self):
        return hash((self.a, self.b))

    def sign(self):
        """Exact sign of a + b*sqrt(2): compare a^2 with 2 b^2."""
        if self.a == 0 and self.b == 0:
            return 0
        lhs = self.a * self.a
        rhs = 2 * self.b * self.b
        if lhs > rhs:
            return 1 if self.a > 0 else -1
        if lhs < rhs:
            return 1 if self.b > 0 else -1
        return 0  # a^2 == 2 b^2 over Q forces a = b = 0

    def __abs__(self):
        return self if self.sign() >= 0 else -self

    def __float__(self):
        return float(self.a) + float(self.b) * (2.0 ** 0.5)

    def __repr__(self):
        if self.b == 0:
            return f"{self.a}"
        if self.a == 0:
            return f"{self.b}*sqrt2"
        op = "+" if self.b > 0 else "-"
        return f"{self.a}{op}{abs(self.b)}*sqrt2"


SQ2 = Q2(0, 1)
ZERO = Q2(0)
ONE = Q2(1)
HALF = Q2(1) / Q2(2)
# cos^2(pi/8), sin^2(pi/8), cos(pi/8) sin(pi/8) = sin(pi/4)/2
C2 = (Q2(2) + SQ2) / Q2(4)
S2 = (Q2(2) - SQ2) / Q2(4)
CS = SQ2 / Q2(4)

# ---------------------------------------------------------------- matrices over Q2


def mzeros(n, m=None):
    m = n if m is None else m
    return [[ZERO for _ in range(m)] for _ in range(n)]


def mideye(n):
    M = mzeros(n)
    for i in range(n):
        M[i][i] = ONE
    return M


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def mscale(c, A):
    c = _as_q2(c)
    return [[c * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    C = mzeros(n, m)
    for i in range(n):
        for j in range(m):
            s = ZERO
            for t in range(k):
                if A[i][t] != ZERO and B[t][j] != ZERO:
                    s += A[i][t] * B[t][j]
            C[i][j] = s
    return C


def mtrace(A):
    s = ZERO
    for i in range(len(A)):
        s += A[i][i]
    return s


def mdag(A):
    # all entries real here, so dagger = transpose
    return [[A[j][i] for j in range(len(A))] for i in range(len(A[0]))]


def mkron(A, B):
    n, m = len(A), len(A[0])
    p, q = len(B), len(B[0])
    C = mzeros(n * p, m * q)
    for i in range(n):
        for j in range(m):
            if A[i][j] == ZERO:
                continue
            for k in range(p):
                for l in range(q):
                    C[i * p + k][j * q + l] = A[i][j] * B[k][l]
    return C


def meq(A, B):
    return (len(A) == len(B) and len(A[0]) == len(B[0])
            and all(A[i][j] == B[i][j]
                    for i in range(len(A)) for j in range(len(A[0]))))


def ptrace3(rho, keep):
    """Partial trace of an 8x8 (2x2x2, A/B/C) matrix over the
    subsystems not in `keep`. Returns a 2^len(keep) matrix."""
    keep = tuple(keep)
    dim = 1 << len(keep)
    out = mzeros(dim)
    for r in range(8):
        bits_r = ((r >> 2) & 1, (r >> 1) & 1, r & 1)
        for c in range(8):
            bits_c = ((c >> 2) & 1, (c >> 1) & 1, c & 1)
            if any(bits_r[i] != bits_c[i] for i in range(3)
                   if i not in keep):
                continue
            i2 = 0
            j2 = 0
            for k in keep:
                i2 = (i2 << 1) | bits_r[k]
                j2 = (j2 << 1) | bits_c[k]
            out[i2][j2] += rho[r][c]
    return out


# ---------------------------------------------------------------- protocol

I2 = mideye(2)
X2 = [[ZERO, ONE], [ONE, ZERO]]
Z2 = [[ONE, ZERO], [ZERO, -ONE]]

# projectors P_k = (I + (-1)^k (sin t X + cos t Z)) / 2, exact at
# t in {0, pi/4, pi/2} with (sin t, cos t) in Q(sqrt2)
SIN_COS = {0: (ZERO, ONE),
           1: (SQ2 / Q2(2), SQ2 / Q2(2)),   # pi/4
           2: (ONE, ZERO)}                  # pi/2


def proj1(tkey, k):
    s, c = SIN_COS[tkey]
    M = [[ONE + (-1) ** k * c, (-1) ** k * s],
         [(-1) ** k * s, ONE - (-1) ** k * c]]
    return mscale(HALF, M)


def lift(P, pos):
    ops = [I2, I2, I2]
    ops[pos] = P
    return mkron(mkron(ops[0], ops[1]), ops[2])


MA = [lift(proj1(1, m), 0) for m in (0, 1)]   # A at pi/4
MB = [lift(proj1(0, m), 1) for m in (0, 1)]   # B in Z
MC = [lift(proj1(2, m), 2) for m in (0, 1)]   # C in X
MA_Z = [lift(proj1(0, m), 0) for m in (0, 1)]  # A in Z (sabotage S2)

# rho0 = |+><+|_A (x) (c|00> + s|11>)(...| on BC
plus_dm = [[HALF, HALF], [HALF, HALF]]
bc_dm = [[C2, ZERO, ZERO, CS],
         [ZERO, ZERO, ZERO, ZERO],
         [ZERO, ZERO, ZERO, ZERO],
         [CS, ZERO, ZERO, S2]]
RHO0 = mkron(plus_dm, bc_dm)


def p_pr(x, y, a, b, table="and"):
    if table == "and":
        ok = (a ^ b) == (x & y)
    else:  # "or": sabotage S1
        ok = (a ^ b) == (x | y)
    return HALF if ok else ZERO


def kraus_lists(table="and"):
    """BR[(a,b)]: 4x4 Kraus operators sqrt(P) |ab><xy| on AB."""
    BR = {}
    for a in (0, 1):
        for b in (0, 1):
            Ks = []
            for x in (0, 1):
                for y in (0, 1):
                    p = p_pr(x, y, a, b, table)
                    if p == ZERO:
                        continue
                    K = mzeros(4)
                    K[2 * a + b][2 * x + y] = SQ2 / Q2(2)
                    Ks.append(K)
            BR[(a, b)] = Ks
    return BR


BR = kraus_lists("and")
BR_OR = kraus_lists("or")
BR3 = {ab: [mkron(K, I2) for K in Ks] for ab, Ks in BR.items()}
BR3_OR = {ab: [mkron(K, I2) for K in Ks] for ab, Ks in BR_OR.items()}
ALLK = [K for Ks in BR.values() for K in Ks]


def apply_k(Ks, rho):
    out = mzeros(len(rho))
    for K in Ks:
        out = madd(out, mmul(mmul(K, rho), mdag(K)))
    return out


HIST = [(a1, b1, m1, a2, b2, m2, m3)
        for a1 in (0, 1) for b1 in (0, 1) for m1 in (0, 1)
        for a2 in (0, 1) for b2 in (0, 1) for m2 in (0, 1)
        for m3 in (0, 1)]


def closed_form(h):
    """P(a1,b1,m1,a2,b2,m2,m3), exact in Q(sqrt2)."""
    a1, b1, m1, a2, b2, m2, m3 = h
    p1 = ((Q2(6) + SQ2) / Q2(16) if (a1 ^ b1) == 0
          else (Q2(2) - SQ2) / Q2(16))
    q1 = C2 if m1 == a1 else S2
    pa0 = C2 if m1 == 0 else S2
    pa1 = S2 if m1 == 0 else C2
    if b1 == 0:
        p2 = HALF if (a2 ^ b2) == 0 else ZERO
    else:
        p2 = (pa0 / Q2(2) if (a2 ^ b2) == 0 else pa1 / Q2(2))
    if m2 != b2:
        return ZERO
    return p1 * q1 * p2 * HALF


def tvd(d1, d2):
    return sum((abs(d1[h] - d2[h]) for h in HIST), ZERO) / Q2(2)


failures = []


def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail else ""))
    if not cond:
        failures.append(name)

# ---------------------------------------------------------------- A: direct path
print("== A. closed form vs direct Kraus/Luders path (exact, no normalization) ==")


def direct_prefix(a1, b1, m1, a2, b2):
    """Unnormalized state after event 1, m1, event 2; then the m2/m3
    splits as direct traces. Returns {(m2, m3): P} for the prefix."""
    rho1 = apply_k(BR3[(a1, b1)], RHO0)
    rho2 = mmul(mmul(MA[m1], rho1), MA[m1])
    rho3 = apply_k(BR3[(a2, b2)], rho2)
    out = {}
    p_prefix = mtrace(rho3)
    for m2 in (0, 1):
        w2 = mtrace(mmul(MB[m2], rho3))
        # m2 = b2 deterministically: the other outcome has weight 0.
        # (p_prefix itself is 0 when the prefix is impossible, e.g.
        # b1=0 with a2(+)b2=1 -- then both m2 weights are 0.)
        assert w2 == (p_prefix if m2 == b2 else ZERO), \
            f"m2 determinism failed at {(a1, b1, m1, a2, b2, m2)}: w2={w2}"
        rho4 = mmul(mmul(MB[m2], rho3), MB[m2])
        for m3 in (0, 1):
            out[(m2, m3)] = mtrace(mmul(MC[m3], rho4))
    # m3 uniform for every prefix (computed fact, not assumed)
    for m2 in (0, 1):
        assert out[(m2, 0)] == out[(m2, 1)], \
            f"m3 non-uniform at {(a1, b1, m1, a2, b2, m2)}"
    return out


bad_a = []
cf = {h: closed_form(h) for h in HIST}
for a1 in (0, 1):
    for b1 in (0, 1):
        for m1 in (0, 1):
            for a2 in (0, 1):
                for b2 in (0, 1):
                    got = direct_prefix(a1, b1, m1, a2, b2)
                    for (m2, m3), p in got.items():
                        h = (a1, b1, m1, a2, b2, m2, m3)
                        if p != cf[h]:
                            bad_a.append((h, p, cf[h]))
check("A1 closed form == direct Kraus/Luders path, all 128 cells",
      not bad_a, f"{len(bad_a)} mismatches, first: {bad_a[:1]}")
check("A2 closed form normalized exactly",
      sum(cf.values(), ZERO) == ONE)
check("A3 exactly 48 nonzero cells",
      sum(1 for h in HIST if cf[h] != ZERO) == 48)
print("    repo-point cells (exact):")
for h in [(0, 0, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 1),
          (1, 1, 1, 1, 1, 1, 0), (0, 1, 1, 0, 1, 1, 0),
          (0, 1, 0, 1, 0, 0, 1)]:
    print(f"      P{h} = {cf[h]} = {float(cf[h]):.6f}")

# ---------------------------------------------------------------- B: exact enumerator
print("== B. exact tree enumerator vs closed form ==")


def enum_exact(sabotage=None):
    """Own reimplementation of the shipped exact_record_resolved
    algorithm (normalize at each step, skip exactly-zero branches),
    in exact arithmetic. sabotage selects one modification; None is
    the faithful enumerator."""
    dist = {h: ZERO for h in HIST}
    BRs = BR3_OR if sabotage == "or-table" else BR3
    MAs = MA_Z if sabotage == "m1-z" else MA
    for ab1, Ks1 in BRs.items():
        r1 = apply_k(Ks1, RHO0)
        p1 = mtrace(r1)
        if p1 == ZERO:
            continue
        r1 = mscale(ONE / p1, r1)
        if sabotage in ("c-mixed", "c-swapped", "c-zero", "c-plus"):
            # replace C's post-event-1 conditional state by sigma
            rho_c = ptrace3(r1, (2,))
            assert rho_c[0][1] == ZERO and rho_c[1][0] == ZERO, \
                "C conditional state not Z-diagonal"
            proj_ab = mzeros(4)
            proj_ab[2 * ab1[0] + ab1[1]][2 * ab1[0] + ab1[1]] = ONE
            assert meq(r1, mkron(proj_ab, rho_c)), \
                "post-event-1 state not a product over AB|C"
            if sabotage == "c-mixed":
                sigma = mscale(HALF, I2)
            elif sabotage == "c-zero":
                sigma = [[ONE, ZERO], [ZERO, ZERO]]
            elif sabotage == "c-plus":
                sigma = [[HALF, HALF], [HALF, HALF]]
            else:  # c-swapped: exchange the conditional weights
                sigma = [[rho_c[1][1], ZERO], [ZERO, rho_c[0][0]]]
            r1 = mkron(proj_ab, sigma)
        for m1 in (0, 1):
            q1 = mtrace(mmul(MAs[m1], r1))
            if q1 == ZERO:
                continue
            ra = mscale(ONE / q1, mmul(mmul(MAs[m1], r1), MAs[m1]))
            if sabotage == "a-xdephase":
                XA = mkron(mkron(X2, I2), I2)
                ra = mscale(HALF, madd(ra, mmul(mmul(XA, ra), XA)))
            if sabotage == "b1-flip":
                rho_a = ptrace3(ra, (0,))
                rho_b = ptrace3(ra, (1,))
                rho_c = ptrace3(ra, (2,))
                assert meq(ra, mkron(mkron(rho_a, rho_b), rho_c)), \
                    "post-m1 state not a product over A|B|C"
                flip_b = ([[ZERO, ZERO], [ZERO, ONE]] if ab1[1] == 0
                          else [[ONE, ZERO], [ZERO, ZERO]])
                expect_b = ([[ONE, ZERO], [ZERO, ZERO]] if ab1[1] == 0
                            else [[ZERO, ZERO], [ZERO, ONE]])
                assert meq(rho_b, expect_b), \
                    "B factor is not |b1><b1| as expected"
                ra = mkron(mkron(rho_a, flip_b), rho_c)
            for ab2, Ks2 in BRs.items():
                r2 = apply_k(Ks2, ra)
                p2 = mtrace(r2)
                if p2 == ZERO:
                    continue
                r2 = mscale(ONE / p2, r2)
                for m2 in (0, 1):
                    q2 = mtrace(mmul(MB[m2], r2))
                    if q2 == ZERO:
                        continue
                    rb = mscale(ONE / q2, mmul(mmul(MB[m2], r2), MB[m2]))
                    for m3 in (0, 1):
                        q3 = mtrace(mmul(MC[m3], rb))
                        h = ab1 + (m1,) + ab2 + (m2, m3)
                        dist[h] += p1 * q1 * p2 * q2 * q3
    if sabotage == "drop-small":
        # keep only the a1(+)b1=0 first-event branches, renormalize
        kept = {h: (dist[h] if (h[0] ^ h[1]) == 0 else ZERO)
                for h in HIST}
        tot = sum(kept.values(), ZERO)
        dist = {h: kept[h] / tot for h in HIST}
    return dist


enum = enum_exact()
bad_b = [(h, enum[h], cf[h]) for h in HIST if enum[h] != cf[h]]
check("B1 exact enumerator == closed form, all 128 cells",
      not bad_b, f"{len(bad_b)} mismatches, first: {bad_b[:1]}")


def float_enumerator():
    """Verbatim float copy of the shipped exact_record_resolved
    (core_note_checks.py), for comparison against the closed form."""
    I2f = np.eye(2, dtype=complex)
    TOL = 1e-12

    def ket(bits):
        v = np.array([1], dtype=complex)
        for b in bits:
            e = np.zeros(2, dtype=complex)
            e[b] = 1
            v = np.kron(v, e)
        return v

    P_PR = lambda x, y, a, b: 0.5 if (a ^ b) == (x & y) else 0.0
    BRf = {}
    for a in (0, 1):
        for b in (0, 1):
            BRf[(a, b)] = [np.sqrt(P_PR(x, y, a, b))
                           * np.outer(ket([a, b]), ket([x, y]).conj())
                           for x in (0, 1) for y in (0, 1)
                           if P_PR(x, y, a, b) > 0]
    BR3f = {ab: [np.kron(K, I2f) for K in Ks]
            for ab, Ks in BRf.items()}

    def apply_kf(Ks, rho):
        return sum(K @ rho @ K.conj().T for K in Ks)

    def proj1f(theta):
        c, s = np.cos(theta / 2), np.sin(theta / 2)
        U = np.array([[c, -s], [s, c]], dtype=complex)
        return [U @ np.diag([1.0, 0.0]).astype(complex) @ U.conj().T,
                U @ np.diag([0.0, 1.0]).astype(complex) @ U.conj().T]

    def liftf(P, pos):
        ops = [I2f, I2f, I2f]
        ops[pos] = P
        return np.kron(np.kron(ops[0], ops[1]), ops[2])

    MAf = [liftf(P, 0) for P in proj1f(np.pi / 4)]
    MBf = [liftf(P, 1) for P in proj1f(0.0)]
    MCf = [liftf(P, 2) for P in proj1f(np.pi / 2)]
    c8, s8 = np.cos(np.pi / 8), np.sin(np.pi / 8)
    plus = (ket([0]) + ket([1])) / np.sqrt(2)
    bc = c8 * ket([0, 0]) + s8 * ket([1, 1])
    v0 = np.kron(plus, bc)
    RHO0f = np.outer(v0, v0.conj())
    dist = defaultdict(float)
    for ab1, Ks1 in BR3f.items():
        r1 = apply_kf(Ks1, RHO0f)
        p1 = np.real(np.trace(r1))
        if p1 < TOL:
            continue
        r1 = r1 / p1
        for m1 in (0, 1):
            q1 = np.real(np.trace(MAf[m1] @ r1))
            if q1 < TOL:
                continue
            ra = MAf[m1] @ r1 @ MAf[m1] / q1
            for ab2, Ks2 in BR3f.items():
                r2 = apply_kf(Ks2, ra)
                p2 = np.real(np.trace(r2))
                if p2 < TOL:
                    continue
                r2 = r2 / p2
                for m2 in (0, 1):
                    q2 = np.real(np.trace(MBf[m2] @ r2))
                    if q2 < TOL:
                        continue
                    rb = MBf[m2] @ r2 @ MBf[m2] / q2
                    for m3 in (0, 1):
                        q3 = np.real(np.trace(MCf[m3] @ rb))
                        dist[ab1 + (m1,) + ab2 + (m2, m3)] += \
                            p1 * q1 * p2 * q2 * q3
    return dist


fdist = float_enumerator()
maxdiff = max(abs(fdist[h] - float(cf[h])) for h in HIST)
check("B2 shipped float enumerator == closed form (< 1e-12)",
      maxdiff < 1e-12, f"max abs diff {maxdiff:.3e}")

# ---------------------------------------------------------------- C: M1 exact
print("== C. M1 (CPTP / instrument validity) in exact arithmetic ==")


def choi_exact(Ks, d=4):
    J = mzeros(d * d)
    for m in range(d):
        for n in range(d):
            E = mzeros(d)
            E[m][n] = ONE
            J = madd(J, mkron(E, apply_k(Ks, E)))
    return mscale(ONE / Q2(d), J)


def tr_out_exact(J, d=4):
    T = mzeros(d)
    for m in range(d):
        for n in range(d):
            blk = [row[n * d:(n + 1) * d] for row in J[m * d:(m + 1) * d]]
            T[m][n] = mtrace(blk)
    return T


def is_diagonal(A):
    return all(A[i][j] == ZERO for i in range(len(A))
               for j in range(len(A[0])) if i != j)


J_L = choi_exact(ALLK)
check("C1 J(Lambda_PR) is diagonal in the computational basis",
      is_diagonal(J_L))
diag_L = {J_L[i][i] for i in range(16)}
check("C2 J(Lambda_PR) diagonal entries are exactly {0, 1/8}",
      diag_L == {ZERO, Q2(1) / Q2(8)},
      f"diag set {[str(d) for d in sorted(diag_L, key=float)]}")
check("C3 J(Lambda_PR) PSD (min eigenvalue 0, diagonal matrix)",
      all(J_L[i][i].sign() >= 0 for i in range(16))
      and any(J_L[i][i] == ZERO for i in range(16)))
T_L = tr_out_exact(J_L)
check("C4 Lambda_PR trace-preserving: Tr_out J = I/4 exactly",
      meq(T_L, mscale(Q2(1) / Q2(4), mideye(4))))
comp_ok = True
for ab, Ks in BR.items():
    J_ab = choi_exact(Ks)
    if not (is_diagonal(J_ab)
            and all(J_ab[i][i].sign() >= 0 for i in range(16))
            and any(J_ab[i][i] == ZERO for i in range(16))):
        comp_ok = False
check("C5 each component Choi J(E_ab) PSD (diagonal, min 0)", comp_ok)
J_sum = mzeros(16)
for ab, Ks in BR.items():
    J_sum = madd(J_sum, choi_exact(Ks))
check("C6 sum_ab J(E_ab) = J(Lambda_PR) exactly (completeness)",
      meq(J_sum, J_L))
KdagK = mzeros(4)
for K in ALLK:
    KdagK = madd(KdagK, mmul(mdag(K), K))
check("C7 Kraus completeness: sum K^dagger K = I_4 exactly",
      meq(KdagK, mideye(4)))

# ---------------------------------------------------------------- D: sabotages
print("== D. sabotage controls: exact TVD vs closed form ==")
sabs = {}
for sab in ("or-table", "m1-z", "c-mixed", "c-swapped", "c-zero",
            "c-plus", "a-xdephase", "drop-small", "b1-flip"):
    d = enum_exact(sabotage=sab)
    sabs[sab] = tvd(d, cf)
    print(f"    {sab:>12}: TVD = {sabs[sab]} = {float(sabs[sab]):.6f}")
check("D1 S1 (PR table OR instead of AND) fires",
      sabs["or-table"] != ZERO, f"TVD = {sabs['or-table']}")
check("D2 S2 (m1 in Z instead of pi/4) fires, TVD = (9-4 sqrt2)/16",
      sabs["m1-z"] == (Q2(9) - Q2(4) * SQ2) / Q2(16),
      f"TVD = {sabs['m1-z']}")
check("D3 S3a (C -> maximally mixed) is EXACTLY ZERO (blind spot)",
      sabs["c-mixed"] == ZERO,
      "M2 cannot see C's conditional state at all")
check("D4 S3b (C weights swapped w0<->w1) is EXACTLY ZERO (blind spot)",
      sabs["c-swapped"] == ZERO)
check("D5 S3c (C -> |0><0|) is EXACTLY ZERO (blind spot)",
      sabs["c-zero"] == ZERO)
check("D6 S3' (C -> |+><+|, Z-coherence) fires, TVD = 1/2 exactly",
      sabs["c-plus"] == HALF,
      "the check sees coherence errors, not population errors")
check("D7 S4 (A X-dephased before event 2) fires, TVD = sqrt2/8",
      sabs["a-xdephase"] == SQ2 / Q2(8),
      f"TVD = {sabs['a-xdephase']}")
check("D8 S5 (small first-event branches dropped) fires, "
      "TVD = (2-sqrt2)/8",
      sabs["drop-small"] == (Q2(2) - SQ2) / Q2(8),
      f"TVD = {sabs['drop-small']}")
check("D9 S6 (event 2 uses flipped B input) fires, TVD = 1/2 exactly",
      sabs["b1-flip"] == HALF,
      f"TVD = {sabs['b1-flip']}")

print()
if failures:
    print(f"FAILED: {len(failures)} check(s): {failures}")
    sys.exit(1)
print("ALL CHECKS PASS")
