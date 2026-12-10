"""Computer-assisted gamma-RANGE certificate (mediator-axioms.md section 4c): rho_AB(t; gamma) separable for ALL t > 0 and ALL gamma in [GA, GB] (GB <= 1).

Model (mediator-axioms.md section 4c): H = Z_A (x) T01 + T12 (x) Z_B, input |+>|u>|+>, G dephased at rate gamma.
Two-qubit facts used: PT := rho_AB^{T_B} has at most one negative eigenvalue, so
   det PT > 0  =>  PT > 0  =>  separable                    (Augusiak, Demianowicz, Horodecki 2008).

Stage 1 (0 < t <= TE): det PT = t^9 q(t, gamma); exact Taylor coefficients d_n(gamma), n <= K, from
   mediator_threshold_coeffs.py (JSON rationals), plus a Cauchy tail on |t| <= R; q > tail on (t, gamma) boxes.
Stage 2 (TE <= t <= TL): closed form PT(t; g0) = sum_k c_k e^{l_k t} at grid points g0 (interval roots,
   exact pole selection), certified PT(a; g0) - s I > 0 by interval LDL^T, then two Lipschitz bounds:
     (time)  ||PT(t) - PT(a)||_op <= (4 + 2 gamma) |t - a|   (||L rho||_1 <= 2||H||_op + 2 gamma, ||H||_op <= 2)
     (gamma) ||PT(t; g) - PT(t; g0)||_op <= 2 t |g - g0|   (Duhamel; e^{Lt} CPTP so trace-norm contractive;
                                                            ||D rho||_1 <= 2; ||Y^{T_B}||_op <= ||Y||_2 <= ||Y||_1)
Stage 3 (t >= TL): |PT_ij(t) - PT_ij(inf)| <= sum_{k: l_k != 0} |c_k| e^{Re(l_k) TL}; Weyl vs PT_inf > I/5.

Recorded runs: [2/5, 1] (72513 stage-1 boxes, 76 gamma pieces, ~71 min), [381/1000, 2/5] (90765 boxes,
30 pieces, ~87 min) and [3797/10000, 381/1000] (156935 boxes, 37 pieces, 1078525 t-steps, ~230 min); see
research/2026-12-gravity-ideas/results/mediator_threshold_range_0.4_1.txt, ..._0.381_0.4.txt, ..._0.3797_0.381.txt.
Rigour notes: interval arithmetic (mpmath.iv, 40 digits) for every bound; float eigenvalues only choose
the shift s, and the certificate is the interval LDL^T of PT - sI. The Lipschitz walk compares float
margins with 5% slack (margins >= 1e-7, rounding ~1e-16). Poles are selected exactly (sympy rem), and
asserted simple; real-root enclosure by sign change of a cubic monotone in lambda and gamma.

Usage: python mediator_threshold_range.py GA GB [TL [KMAX]]
No arguments (driver): certify [9/10, 1] (must pass); controls that must FAIL: the range
[379/1000, 38/100], which contains gamma_c = 0.37965..., and stage 1 truncated at KMAX = 45
(the Cauchy tail is too weak at t = 1).
Data: data/mediator_threshold_dn_K80.json, written by mediator_threshold_coeffs.py.
"""
import sys, os, time, json, itertools, subprocess

if len(sys.argv) == 1:
    r1 = subprocess.run([sys.executable, __file__, "9/10", "1"], capture_output=True, text=True)
    ok1 = r1.returncode == 0 and "CERTIFIED" in r1.stdout
    print(r1.stdout.strip())
    r2 = subprocess.run([sys.executable, __file__, "379/1000", "38/100"], capture_output=True, text=True)
    ok2 = r2.returncode != 0 and "STAGE 2 FAILED" in r2.stdout
    print("control [0.379, 0.38] (contains gamma_c):", (r2.stdout.strip().splitlines() or ["(none)"])[-1],
          "-> fails as required" if ok2 else "-> DID NOT FAIL")
    r3 = subprocess.run([sys.executable, __file__, "9/10", "1", "20", "45"], capture_output=True, text=True)
    ok3 = r3.returncode != 0 and "STAGE 1 FAILED" in r3.stdout
    print("control KMAX=45:", (r3.stdout.strip().splitlines() or ["(none)"])[-1],
          "-> fails as required" if ok3 else "-> DID NOT FAIL")
    print("mediator_threshold_range:", "ALL PASS" if ok1 and ok2 and ok3 else "FAILURES")
    sys.exit(0 if ok1 and ok2 and ok3 else 1)
from fractions import Fraction as F
import numpy as np
import sympy as sp
import mpmath
from mpmath import iv, mpf

sys.set_int_max_str_digits(0)
GA = F(sys.argv[1]) if len(sys.argv) > 1 else F(2, 5)
GB = F(sys.argv[2]) if len(sys.argv) > 2 else F(1)
TL = F(sys.argv[3]) if len(sys.argv) > 3 else F(20)
KMAX = int(sys.argv[4]) if len(sys.argv) > 4 else None
DNFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "mediator_threshold_dn_K80.json")
TE, R = F(1), 4
assert 0 < GA < GB <= 1, "the Cauchy tail uses ||L||_HS <= 4 + gamma <= 5"
iv.dps = 40
mpmath.mp.dps = 40
T0 = time.time()


def ivf(x):
    return iv.mpf(x.numerator) / iv.mpf(x.denominator)


def ivr(a, b):
    return iv.mpf([ivf(a).a, ivf(b).b])


def fl(x):  # float of an interval's midpoint (only used for heuristics, never for a bound)
    return (float(mpmath.mpf(x.a)) + float(mpmath.mpf(x.b))) / 2


# ================= stage 1: (0, TE], uniform in gamma
dn = [{int(k): F(v) for k, v in c.items()} for c in json.load(open(DNFILE))][:None if KMAX is None else KMAX + 1]
K = len(dn) - 1
assert all(not c for c in dn[:9]) and dn[9] == {1: F(4, 135)}
qc = [{k: ivf(v) for k, v in dn[n].items()} for n in range(9, K + 1)]
# |det PT(t)| <= ||PT||_F^4 / 16 <= (sqrt3 e^{5R})^4 / 16 for complex |t| <= R
Mc = iv.mpf(9) * iv.exp(iv.mpf(20 * R)) / 16


def q_iv(T, G):
    s = iv.mpf(0)
    for cm in reversed(qc):
        c = iv.mpf(0)
        for kk in range((max(cm) if cm else 0), -1, -1):
            c = c * G + cm.get(kk, iv.mpf(0))
        s = s * T + c
    return s


def tail_t9(th):  # Cauchy tail of det beyond t^K, divided by t^9; increasing in t for t < R
    x = ivf(th) / R
    return Mc * x ** (K + 1) / (1 - x) / ivf(th) ** 9


boxes1, stack = 0, [(F(0), TE, GA, GB)]
while stack:
    ta, tb, ga, gb = stack.pop()
    boxes1 += 1
    if q_iv(ivr(ta, tb), ivr(ga, gb)).a > tail_t9(tb).b:
        continue
    if tb - ta < F(1, 10 ** 7):
        print("STAGE 1 FAILED near t=%s gamma=%s" % (float(ta), float(ga))); sys.exit(1)
    if (tb - ta) / TE >= (gb - ga) / (GB - GA):
        m = (ta + tb) / 2; stack += [(ta, m, ga, gb), (m, tb, ga, gb)]
    else:
        m = (ga + gb) / 2; stack += [(ta, tb, ga, m), (ta, tb, m, gb)]
print("stage 1: det PT > 0 on (0,%s] x [%s,%s]: %d boxes, K=%d, %.1fs" % (TE, GA, GB, boxes1, K, time.time() - T0), flush=True)

# ================= closed forms with exact pole selection
g, lam = sp.symbols("gamma lambda")
T01 = sp.Matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
T12 = sp.Matrix([[0, 0, 0], [0, 0, sp.I], [0, -sp.I, 0]])


def sector_gen(a, b, a2, b2):
    H1, H2 = a * T01 + b * T12, a2 * T01 + b2 * T12
    M = sp.zeros(9, 9)
    for k in range(9):
        E = sp.zeros(3, 3); E[k // 3, k % 3] = 1
        out = -sp.I * (H1 * E - E * H2) + g * (sp.diag(*[E[i, i] for i in range(3)]) - E)
        for j in range(9):
            M[j, k] = out[j // 3, j % 3]
    return M


FAC = [lam, lam ** 2 + g * lam + 2, lam ** 3 + 2 * g * lam ** 2 + (g ** 2 + 8) * lam + 6 * g,
       lam + g, (lam + g) ** 2 + 2]
FAC_ROOTS = {0: [0], 1: [1, 2], 2: [3, 4, 5]}       # indices into roots_box() output
p = sp.expand(sp.prod(FAC))
X0 = sp.Matrix(9, 1, [sp.Rational(1, 12)] * 9)
tr = sp.Matrix(1, 9, [1 if i // 3 == i % 3 else 0 for i in range(9)])
zval = {0: 1, 1: -1}


def cz(c):
    c = sp.nsimplify(c)
    re, im = sp.Rational(sp.re(c)), sp.Rational(sp.im(c))
    return iv.mpc(ivf(F(int(re.p), int(re.q))), ivf(F(int(im.p), int(im.q))))


POLY = {}
for key in itertools.product([1, -1], repeat=4):
    M = sector_gen(*key)
    v, m = X0, []
    for n in range(9):
        m.append(sp.expand((tr * v)[0])); v = M * v
    # Laplace transform tr e^{Mt} X0 = num/den: Cayley-Hamilton (p(M) = 0) makes p * sum m_n lam^{-n-1} a polynomial
    q = sp.expand(p * sum(m[n] * lam ** (-n - 1) for n in range(9)))
    q = sum(tm for tm in sp.Add.make_args(q) if tm.as_coeff_exponent(lam)[1] >= 0)
    num, den = sp.fraction(sp.cancel(q / p))
    den = sp.expand(den)
    used = [i for i, f in enumerate(FAC) if sp.rem(sp.Poly(den, lam), sp.Poly(f, lam)).is_zero]
    assert not any(i >= 3 for i in used), (key, used)        # (lam+g), (lam+g)^2+2 cancel from every entry
    assert sp.degree(den, lam) == sum(sp.degree(FAC[i], lam) for i in used), key   # distinct factors only
    poles = [r for i in used for r in FAC_ROOTS[i]]
    POLY[key] = (poles,) + tuple([(mon, cz(c)) for mon, c in sp.Poly(P, lam, g).terms()]
                                 for P in (num, sp.diff(den, lam)))
print("closed forms %.1fs" % (time.time() - T0), flush=True)


def peval(terms, L, G):
    s = iv.mpc(0, 0)
    for (a, b), c in terms:
        s = s + c * (L ** a) * (G ** b)
    return s


def roots_box(ga, gb):
    """enclosures of the roots of lambda (l^2 + g l + 2)(l^3 + 2g l^2 + (g^2+8) l + 6g), g in [ga, gb]."""
    cub = lambda l, gv: l ** 3 + 2 * gv * l ** 2 + (gv ** 2 + 8) * l + 6 * gv
    r_hi = mpmath.findroot(lambda l: cub(l, mpf(ga.numerator) / ga.denominator), mpf(-0.7)) + mpf(10) ** -30
    r_lo = mpmath.findroot(lambda l: cub(l, mpf(gb.numerator) / gb.denominator), mpf(-0.7)) - mpf(10) ** -30
    # cub increasing in l (3l^2+4gl+g^2+8 > 0) and in g (2l^2+2gl+6 > 0): unique real root, in [r_lo, r_hi]
    assert cub(iv.mpf(r_lo), ivf(gb)).b < 0 and cub(iv.mpf(r_hi), ivf(ga)).a > 0
    Rr, G = iv.mpf([r_lo, r_hi]), ivr(ga, gb)
    s, P = -2 * G - Rr, -6 * G / Rr        # other two cubic roots: sum s, product P
    disc = P - s ** 2 / 4
    assert disc.a > 0
    w, qd = iv.sqrt(disc), iv.sqrt(8 - G ** 2)
    # simple poles: quadratic pair and cubic complex pair disjoint (imaginary parts or real parts separate)
    assert (qd / 2).a > w.b or w.a > (qd / 2).b or (-G / 2).b < (s / 2).a or (s / 2).b < (-G / 2).a
    return [iv.mpc(0, 0), iv.mpc(-G / 2, qd / 2), iv.mpc(-G / 2, -qd / 2), iv.mpc(Rr, 0),
            iv.mpc(s / 2, w), iv.mpc(s / 2, -w)], G


def residues(rts, G):
    return {key: [(k, rts[k], peval(nT, rts[k], G) / peval(dT, rts[k], G)) for k in poles]
            for key, (poles, nT, dT) in POLY.items()}


def PT_at(res, a):
    A = iv.mpf(a)
    ent = {key: sum((c * iv.exp(r * A) for _, r, c in lst), iv.mpc(0, 0)) for key, lst in res.items()}
    return [[ent[(zval[i // 2], zval[j % 2], zval[j // 2], zval[i % 2])] for j in range(4)] for i in range(4)]


def pd_iv(P, shift):
    A = [[iv.mpf(0)] * 8 for _ in range(8)]
    for i in range(4):
        for j in range(4):
            re, im = P[i][j].real, P[i][j].imag
            if i == j:
                re = re - shift
            A[i][j] = re; A[i + 4][j + 4] = re; A[i][j + 4] = -im; A[i + 4][j] = im
    for k in range(8):
        if not A[k][k].a > 0:
            return False
        for i in range(k + 1, 8):
            f = A[i][k] / A[k][k]
            for j in range(k, 8):
                A[i][j] = A[i][j] - f * A[k][j]
    return True


def lmin_float(P):
    Mf = np.array([[complex(fl(x.real), fl(x.imag)) for x in row] for row in P])
    return float(np.linalg.eigvalsh((Mf + Mf.conj().T) / 2)[0])


# ================= stage 2: grid in gamma, Lipschitz walk in t
def walk(ga, gb):
    """certify PT(t; g) > 0 for t in [TE, TL], g in [ga, gb]; returns (ok, steps, t reached)"""
    g0 = (ga + gb) / 2
    dl = float((gb - ga) / 2) * (1 + 1e-12)
    res = residues(*roots_box(g0, g0))
    lip_t = 4 + 2 * float(g0) + 2 * dl + 1e-12
    a, steps, tl = float(TE), 0, float(TL)
    while a < tl:
        P = PT_at(res, a)
        s = 0.999 * lmin_float(P)
        if s <= 0 or not pd_iv(P, iv.mpf(s)):          # rigorous: lambda_min PT(a; g0) > s
            return False, steps, a
        w = 0.95 * (s - 2 * a * dl) / lip_t            # s - lip_t w - 2 a dl > 0 covers [a, a+w] x [ga, gb]
        if w < 1e-7:
            return False, steps, a
        a, steps = min(a + w, tl), steps + 1
    return True, steps, a


pieces, stack, total_steps = 0, [(GA, GB)], 0
while stack:
    ga, gb = stack.pop()
    ok, st, at = walk(ga, gb)
    total_steps += st
    if ok:
        pieces += 1
        if pieces % 10 == 0:
            print("  stage 2: %d pieces, last [%.5f,%.5f], %.0fs" % (pieces, float(ga), float(gb), time.time() - T0), flush=True)
        continue
    if gb - ga < F(1, 10 ** 6):
        print("STAGE 2 FAILED at gamma=%s, t=%.5f" % (float(ga), at)); sys.exit(1)
    m = (ga + gb) / 2
    stack += [(m, gb), (ga, m)]
print("stage 2: [%s,%s] x [%s,%s]: %d gamma pieces, %d t-steps, %.1fs" % (TE, TL, GA, GB, pieces, total_steps, time.time() - T0), flush=True)

# ================= stage 3: t >= TL
nb = 64
for i in range(nb):
    ga, gb = GA + (GB - GA) * i / nb, GA + (GB - GA) * (i + 1) / nb
    rts, G = roots_box(ga, gb)
    assert all(r.real.b < 0 for r in rts[1:])
    res = residues(rts, G)
    E2, Pinf = iv.mpf(0), {}
    for key, lst in res.items():
        Pinf[key] = sum((c for k, r, c in lst if k == 0), iv.mpc(0, 0))
        b = sum((abs(c) * iv.exp(r.real * ivf(TL)) for k, r, c in lst if k != 0), iv.mpf(0))
        E2 = E2 + b ** 2
    PTinf = [[Pinf[(zval[i_ // 2], zval[j % 2], zval[j // 2], zval[i_ % 2])] for j in range(4)] for i_ in range(4)]
    m5 = iv.mpf(1) / 5
    if not pd_iv(PTinf, m5) or not iv.sqrt(E2).b < m5.a:
        print("STAGE 3 FAILED for gamma in [%s,%s]: ||E||_F <= %s" % (float(ga), float(gb), fl(iv.sqrt(E2))))
        sys.exit(1)
print("stage 3: t >= %s for gamma in [%s,%s], %.1fs" % (TL, GA, GB, time.time() - T0))
print("CERTIFIED: separable for all t > 0 and all gamma in [%s, %s]" % (GA, GB))
