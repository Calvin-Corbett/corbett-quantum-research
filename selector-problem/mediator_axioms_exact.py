"""
Mediator axioms (selector-problem/mediator-axioms.md) -- exact checks.

The mediator G is added to the selector framework as a system with its own
selection events. The note's claims are about what R1 + R2 on G's events do
and do not buy for the two-mass (BMV-type) separability argument. The
quantum-only separability statement itself is PUBLISHED and is cited, not
re-proved: Krisnanda, Zuppardo, Paternostro & Paterek, PRL 119, 120402 (2017),
arXiv:1607.01140 (entanglement gain through C bounded by discord D_{AB|C});
Pal, Batra, Krisnanda, Paterek & Mahesh, Quantum 5, 478 (2021),
arXiv:1909.11030 (a classical mediator can localise pre-existing
correlations). These checks only test that the TRANSLATION into the
selector's terms has the right premises: each premise gets a control that
breaks it and must fire.

Protocol (qubits A, G, B; order A (x) G (x) B):
    input |+>_A |0>_G |+>_B          product, G product with AB
    S1 = CNOT(A -> G)                an A-G interaction
    S2 = CZ(G, B)                    a G-B interaction
    S3 = CNOT(A -> G)                an A-G interaction
With no events on G the net effect is CZ(A,B): A and B end maximally
entangled while G returns to |0>. G's selection event E is inserted after
each step.

Separability certificate: two qubits, rho separable <=> det(rho^{T_B}) >= 0
(Augusiak, Demianowicz & Horodecki, PRA 77, 030301(R) (2008); PPT
sufficiency Horodecki^3, PLA 223, 1 (1996)). For the qubit-qutrit-qubit case
the AB marginal is still 2x2, so the same certificate applies.

  M1  E = identity (no record on G)            -> entangled      [control]
  M2  E = full Z-dephasing (rank-1 R1+R2)      -> separable      [claim]
  M3  E = partial dephasing, strength p        -> det(rho^TB) symbolic in p:
      negative for all p in [0,1/2), zero exactly at p=1/2   [support of the
      control across the whole parameter range, house rule §6]
  M4  E = full dephasing ONLY after S3          -> entangled  [interleaving
      premise is load-bearing]
  M5  G a qutrit starting in (|0>+|2>)/sqrt2 so both record values occur
      with probability 1/2; records = Lueders {P_01, P_2}: R1 and R2 hold exactly
      (M5a/M5b), yet A,B end entangled (M5c) [R1+R2 without rank-1
      granularity does NOT give separability: the naive statement (1) is
      refuted]
  M6  G classical at all times (diagonal in the +/- basis), only a G-B
      interaction, but initial state not product G|AB (Krisnanda Eq. 7 /
      Pal Sec. 2.1) -> AB goes separable -> maximally entangled  [the
      product-initial premise is load-bearing]
  M7  G fully dephased throughout, plus one DIRECT CZ(A,B)  -> entangled
      [the mediation premise is load-bearing]
  M9  measure-and-reset K0=|0><0|, K1=|0><1|: M-C holds, R1 fails (branches
      identical from the maximally mixed input -- this check can fire), and
      A,B stay separable: Theorem M rests on M-C, not on R1/R2.
  M8  R2 vs GGS (sanity only -- the Choi-rank and idempotence parts cannot fail): a Lueders reader is non-disturbing on every post-event
      state of G (x) ancilla, symbolically; and the identity channel's Choi
      matrix has rank 1, so a reader non-disturbing on ALL states of a full
      matrix algebra has Kraus operators proportional to I (no information).
      Control: the same reader disturbs a state with off-block coherence.
  N1  Trillo-Navascues / Tilloy-Diosi monitoring with a correlated kernel:
      the record-resolved Kraus is entangling iff the A-B cross-kernel c != 0
      (symbolic in records and kernel). Control c = 0 -> product.
  N2  entangled probes (TD's detectors) + parity records + feedback -> entangled
  N3  same without feedback -> separable          [feedback is needed]
  N4  classically correlated probes + feedback -> separable  [probe
      entanglement is the resource]
  N5  entangled probes but complete G record after the A step -> separable
      [restoring I kills it: Theorem M]
  W1-W5 continuous time, Wiseman-Milburn feedback, two qubits: a joint
      record of Z_A+Z_B plus feedback entangles (leading t^4 coefficient
      symbolic in k, g; closed form at g^2=k); local records plus cross
      feedback (Kafri-Taylor-Milburn structure) never do (leading order
      symbolic; closed form at g^2=k). W5: the closed-form tests can fail.
  W6-W7 record cross-talk: both records read the summed mass but each steers
      one side only -> never entangles (t^4 coefficient >= 0 symbolically;
      closed form > 0 for all t at eps=g=k=1). Correlated records are
      necessary, not sufficient.
  W8  circle point eps=3/5, g=4/5 (W6 leading coefficient zero): separable
      for all t, computer-assisted (series + tail bound + interval arithmetic
      + large-t bound). Control: certifier refuses the joint model.
  W9-W10 short-time order counting under finite monitoring: qubit Z-record
      model det = -t^8 + ..., entangled at short times for every gamma; qutrit
      disjoint-transition model det = (4 gamma/135) t^9 + ..., no early
      transient for gamma > 0 (gamma = 0 control entangling at t^10).
"""
import sys
import sympy as sp

half = sp.Rational(1, 2)


def ket(dim, i):
    v = sp.zeros(dim, 1)
    v[i] = 1
    return v


def kron(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = sp.kronecker_product(out, m)
    return out


def dm(v):
    return v * v.H


def ptrace_G(rho, dA, dG, dB):
    """Trace out the middle factor of A (x) G (x) B."""
    out = sp.zeros(dA * dB, dA * dB)
    for a in range(dA):
        for b in range(dB):
            for a2 in range(dA):
                for b2 in range(dB):
                    s = 0
                    for g in range(dG):
                        s += rho[(a * dG + g) * dB + b, (a2 * dG + g) * dB + b2]
                    out[a * dB + b, a2 * dB + b2] = s
    return out


def ptranspose_B(rho, dA, dB):
    out = sp.zeros(dA * dB, dA * dB)
    for a in range(dA):
        for b in range(dB):
            for a2 in range(dA):
                for b2 in range(dB):
                    out[a * dB + b, a2 * dB + b2] = rho[a * dB + b2, a2 * dB + b]
    return out


def det_pt(rhoAB):
    return sp.simplify(ptranspose_B(rhoAB, 2, 2).det())


def apply_kraus(rho, ks):
    return sum((k * rho * k.H for k in ks), sp.zeros(*rho.shape))


# ---- operators, qubit G -------------------------------------------------
I2 = sp.eye(2)
X = sp.Matrix([[0, 1], [1, 0]])
Z = sp.Matrix([[1, 0], [0, -1]])
P0, P1 = dm(ket(2, 0)), dm(ket(2, 1))
plus = (ket(2, 0) + ket(2, 1)) / sp.sqrt(2)
minus = (ket(2, 0) - ket(2, 1)) / sp.sqrt(2)

CNOT_AG = kron(P0, I2, I2) + kron(P1, X, I2)
CZ_GB = kron(I2, P0, I2) + kron(I2, P1, Z)
CZ_AB = kron(P0, I2, I2) + kron(P1, I2, Z)


def G_event(kraus_G, dA=2, dB=2):
    IA, IB = sp.eye(dA), sp.eye(dB)
    return [kron(IA, k, IB) for k in kraus_G]


def run(steps, rho):
    for s in steps:
        if isinstance(s, list):
            rho = apply_kraus(rho, s)
        else:
            rho = s * rho * s.H
    return rho


rho0 = dm(kron(plus, ket(2, 0), plus))
ID = G_event([I2])
DEPH = G_event([P0, P1])                     # rank-1 records r = 0, 1
p = sp.symbols("p", nonnegative=True)
# Kraus weights as positive symbols (cu = sqrt(1-p), cz = sqrt(p)) so that
# k rho k^H stays conjugate-free; substituted after the run.
cu, cz = sp.symbols("cu cz", positive=True)
PDEPH = G_event([cu * I2, cz * Z])

results = []


def check(name, ok, detail):
    results.append((name, bool(ok)))
    print("%-4s %-5s %s" % (name, "PASS" if ok else "FAIL", detail))


# M1 control: no record on G
r1 = ptrace_G(run([CNOT_AG, ID, CZ_GB, ID, CNOT_AG, ID], rho0), 2, 2, 2)
d1 = det_pt(r1)
check("M1", d1 < 0, "no G events: det(rho_AB^TB) = %s  (< 0, entangled)" % d1)

# M2 claim: rank-1 R1+R2 records after every step
r2 = ptrace_G(run([CNOT_AG, DEPH, CZ_GB, DEPH, CNOT_AG, DEPH], rho0), 2, 2, 2)
d2 = det_pt(r2)
check("M2", d2 >= 0, "rank-1 records interleaved: det = %s  (>= 0, separable)" % d2)

# M3 symbolic family
r3 = ptrace_G(run([CNOT_AG, PDEPH, CZ_GB, PDEPH, CNOT_AG, PDEPH], rho0), 2, 2, 2)
r3 = sp.expand(r3).subs({cu ** 2: 1 - p, cz ** 2: p})
assert not (r3.free_symbols & {cu, cz}), "odd Kraus powers left"
d3 = sp.factor(det_pt(r3))
neg_on_open = sp.solveset(d3 < 0, p, sp.Interval(0, half))
check("M3", sp.simplify(d3.subs(p, half)) == 0
      and neg_on_open == sp.Interval.Ropen(0, half),
      "det(p) = %s ; negative exactly on %s" % (d3, neg_on_open))

# M4 interleaving control: dephase only at the end
r4 = ptrace_G(run([CNOT_AG, CZ_GB, CNOT_AG, DEPH], rho0), 2, 2, 2)
d4 = det_pt(r4)
check("M4", d4 < 0, "record only after S3: det = %s  (< 0, entangled)" % d4)

# M5 block records on a qutrit G: R1+R2 hold, still entangles
I3 = sp.eye(3)
Q = [dm(ket(3, i)) for i in range(3)]
P01, P2 = Q[0] + Q[1], Q[2]
X01 = ket(3, 0) * ket(3, 1).T + ket(3, 1) * ket(3, 0).T + Q[2]   # X on {0,1}, id on 2
CNOT3 = kron(P0, I3, I2) + kron(P1, X01, I2)
CZ3 = kron(I2, Q[0] + Q[2], I2) + kron(I2, Q[1], Z)
BLOCK = G_event([P01, P2])
rho0_3 = dm(kron(plus, (ket(3, 0) + ket(3, 2)) / sp.sqrt(2), plus))
# M5a: R1 -- after the event the record r is perfectly readable: the
# post-event branches have orthogonal support (P_s K_r = delta_rs K_r).
r1_ok = all(sp.simplify(Ps * Kr - (Ps if s == r else sp.zeros(3, 3)) * Kr) == sp.zeros(3, 3)
            for r, Kr in enumerate([P01, P2]) for s, Ps in enumerate([P01, P2]))
check("M5a", r1_ok, "block records perfectly readable (orthogonal branch supports)")
# M5b: R2 -- reader inserted after the event changes nothing, on G (x) ancilla
# with a fully symbolic input state
syms = sp.symbols("m0:36")
M = sp.Matrix(6, 6, syms)                  # generic G (x) qubit-ancilla operator
ev = [kron(P01, I2), kron(P2, I2)]
after = apply_kraus(M, ev)
check("M5b", sp.simplify(apply_kraus(after, ev) - after) == sp.zeros(6, 6),
      "reader is non-disturbing on every post-event state (symbolic, with ancilla)")
r5 = ptrace_G(run([CNOT3, BLOCK, CZ3, BLOCK, CNOT3, BLOCK], rho0_3), 2, 3, 2)
d5 = det_pt(r5)
# Both record values must actually occur (review finding: with G = |0> the
# P_2 outcome has probability 0 and M5 would collapse to M1). Branch r = 01
# and branch r = 2 are run separately, unnormalized.
br01 = run([CNOT3, G_event([P01], 2, 2), CZ3, G_event([P01], 2, 2), CNOT3,
            G_event([P01], 2, 2)], rho0_3)
br2 = run([CNOT3, G_event([P2], 2, 2), CZ3, G_event([P2], 2, 2), CNOT3,
           G_event([P2], 2, 2)], rho0_3)
p01, p2 = sp.simplify(br01.trace()), sp.simplify(br2.trace())
d5_01 = det_pt(ptrace_G(br01 / p01, 2, 3, 2))
check("M5c", d5 < 0 and p01 == half and p2 == half and d5_01 < 0,
      "R1+R2 block records, both outcomes occur (P = %s, %s): conditional "
      "det(r=01) = %s, average det = %s  (< 0, ENTANGLED)" % (p01, p2, d5_01, d5))

# M6 product-initial premise (Krisnanda et al. Eq. 7; Pal et al. Sec. 2.1)
phi_p = (kron(ket(2, 0), ket(2, 0)) + kron(ket(2, 1), ket(2, 1))) / sp.sqrt(2)
psi_p = (kron(ket(2, 0), ket(2, 1)) + kron(ket(2, 1), ket(2, 0))) / sp.sqrt(2)
SWAP_GB = sp.zeros(8, 8)                    # reorder (A,B,G) -> (A,G,B)
for a in range(2):
    for b in range(2):
        for g in range(2):
            SWAP_GB[(a * 2 + g) * 2 + b, (a * 2 + b) * 2 + g] = 1
rho_ABG = half * kron(dm(psi_p), dm(plus)) + half * kron(dm(phi_p), dm(minus))
rho6 = SWAP_GB * rho_ABG * SWAP_GB.T
Pp, Pm = dm(plus), dm(minus)
CX_GB_pm = kron(I2, Pp, I2) + kron(I2, Pm, X)       # G (+/- basis) controls X on B
DEPH_pm = G_event([Pp, Pm])
d6_in = det_pt(ptrace_G(rho6, 2, 2, 2))
G_classical_in = sp.simplify(apply_kraus(rho6, DEPH_pm) - rho6) == sp.zeros(8, 8)
rho6_out = run([CX_GB_pm, DEPH_pm], rho6)
d6_out = det_pt(ptrace_G(rho6_out, 2, 2, 2))
check("M6", d6_in >= 0 and G_classical_in and d6_out < 0,
      "G classical throughout; AB det %s -> %s  (separable -> entangled)" % (d6_in, d6_out))

# M7 mediation premise: one direct A-B interaction, G dephased throughout
r7 = ptrace_G(run([DEPH, CZ_AB, DEPH], rho0), 2, 2, 2)
d7 = det_pt(r7)
check("M7", d7 < 0, "direct CZ(A,B), G classical: det = %s  (< 0, entangled)" % d7)

# M8 R2 vs GGS classicality
rank1 = [kron(Q[i], I2) for i in range(3)]
after8 = apply_kraus(M, rank1)
nd = sp.simplify(apply_kraus(after8, rank1) - after8) == sp.zeros(6, 6)
coh = dm((ket(3, 0) + ket(3, 1)) / sp.sqrt(2))       # off-block coherence
disturbs = apply_kraus(coh, Q) != coh
omega = sum((kron(ket(3, i), ket(3, i)) for i in range(3)), sp.zeros(9, 1))
choi_id_rank = (omega * omega.T).rank()
check("M8", nd and disturbs and choi_id_rank == 1,
      "rank-1 reader non-disturbing on post-event states; disturbs coherence "
      "(control fires); Choi(id) rank = %d" % choi_id_rank)

# M9  R1 is not implied by M-C, and Theorem M does not need it. Measure-and-
#     reset K0 = |0><0|, K1 = |0><1|: rank-one (M-C holds), but from the
#     maximally mixed G input both branches are |0><0|/2, so no reader on G
#     alone can tell r apart (R1 fails -- the check can fire). Control: the
#     Z-dephasing event of M2 gives orthogonal branches.
K0, K1 = ket(2, 0) * ket(2, 0).T, ket(2, 0) * ket(2, 1).T
mix = I2 / 2
b0, b1 = K0 * mix * K0.T, K1 * mix * K1.T
d0, d1c = P0 * mix * P0, P1 * mix * P1
r9 = ptrace_G(run([CNOT_AG, G_event([K0, K1]), CZ_GB, G_event([K0, K1]),
                   CNOT_AG, G_event([K0, K1])], rho0), 2, 2, 2)
check("M9", b0 == b1 and (d0 * d1c) == sp.zeros(2, 2) and det_pt(r9) >= 0,
      "measure-and-reset: branches identical (R1 fails), yet det = %s (separable: "
      "Theorem M uses M-C, not R1); control Z-records have orthogonal branches" % det_pt(r9))

# ---- N: placing the Trillo-Navascues / Tilloy-Diosi step in the circuit ----
# N1  Monitoring Kraus with a correlated (non-diagonal) kernel, two-level
#     masses a, b in {0,1}, records rA, rB, kernel gamma = [[g1, c], [c, g2]]:
#       K_r = diag_{ab} exp(-1/4 q^T gamma q),  q = (rA - a, rB - b).
#     K_r is a product operator iff the 2x2 coefficient matrix f(a,b) has
#     rank 1. Claim: det = f01 f10 (exp(-c/2) - 1), zero iff c = 0, for
#     every record value and every diagonal kernel entry (symbolic).
rA, rB, g1, g2, c = sp.symbols("rA rB g1 g2 c", real=True)


def f_ab(a, b):
    q = sp.Matrix([rA - a, rB - b])
    gam = sp.Matrix([[g1, c], [c, g2]])
    return sp.exp(-(q.T * gam * q)[0] / 4)


Fm = sp.Matrix([[f_ab(0, 0), f_ab(0, 1)], [f_ab(1, 0), f_ab(1, 1)]])
ratio = sp.simplify(sp.powsimp(Fm.det() / (f_ab(0, 1) * f_ab(1, 0)), force=True))
check("N1", sp.simplify(ratio - (sp.exp(-c / 2) - 1)) == 0
      and sp.simplify(ratio.subs(c, 0)) == 0,
      "det f(a,b) / (f01 f10) = %s : entangling Kraus iff cross-kernel c != 0 "
      "(control c=0 gives product)" % ratio)
# The record-conditioned state K_r|++> has coefficient matrix f(a,b)/2, so it
# is entangled for every record value exactly when c != 0. Theorem M's
# conditional clause forbids that, so no circuit obeying M + P + M-C + I
# reproduces this monitoring step, with or without feedback.

# N2-N5  Discrete model of "correlated instruments + outcome-dependent
#     back-reaction" (Trillo-Navascues wording). G = two probe qubits gA, gB
#     (Tilloy-Diosi's detectors). Steps: CNOT A->gA (A-G), CNOT B->gB (G-B),
#     complete Z record of both probes (G only), feedback X on B controlled
#     by the record parity gA xor gB (G-B, classically controlled).
#     The records reveal only a xor b: the parity instrument of the
#     catalog audit section 4.
order = 2 * 4 * 2                        # A (x) gA gB (x) B


def op(A_=None, gA=None, gB=None, B_=None):
    return kron(A_ or I2, gA or I2, gB or I2, B_ or I2)


CN_A = op(A_=P0) + op(A_=P1, gA=X)
CN_B = op(B_=P0) + op(gB=X, B_=P1)
REC = [op(gA=Pa, gB=Pb) for Pa in (P0, P1) for Pb in (P0, P1)]   # rank-1 on G
par_odd = op(gA=P0, gB=P1) + op(gA=P1, gB=P0)
FB = (sp.eye(order) - par_odd) + par_odd * op(B_=X)               # G-controlled X_B
bell_G = (kron(ket(2, 0), ket(2, 0)) + kron(ket(2, 1), ket(2, 1))) / sp.sqrt(2)
G_ent = dm(bell_G)
G_cl = half * (dm(kron(ket(2, 0), ket(2, 0))) + dm(kron(ket(2, 1), ket(2, 1))))
rhoN = lambda G: kron(dm(plus), G, dm(plus))


def detAB(rho):
    return det_pt(ptrace_G(rho, 2, 4, 2))


dN2 = detAB(run([CN_A, CN_B, REC, FB], rhoN(G_ent)))
check("N2", dN2 < 0, "entangled probes + feedback: det = %s (entangled; M and P hold, "
      "I fails: G carries probe entanglement between the A and B steps)" % dN2)
dN3 = detAB(run([CN_A, CN_B, REC], rhoN(G_ent)))
check("N3", dN3 >= 0, "same records, no feedback: det = %s (separable on average, "
      "as the catalog audit 3.1 proves for monitoring-only DP)" % dN3)
dN4 = detAB(run([CN_A, CN_B, REC, FB], rhoN(G_cl)))
check("N4", dN4 >= 0, "classically correlated probes + feedback: det = %s "
      "(separable: the quantum probe correlation is the resource)" % dN4)
dN5 = detAB(run([CN_A, REC, CN_B, REC, FB, REC], rhoN(G_ent)))
check("N5", dN5 >= 0, "entangled probes, complete G record after the A step "
      "(I restored) + feedback: det = %s (separable, Theorem M)" % dN5)

# ---- W: the same split in continuous time (Wiseman-Milburn feedback) ----
# Two qubits, S = Z_A + Z_B. Wiseman & Milburn (PRL 70, 548 (1993)) feedback
# master equation for measured c and feedback Hamiltonian I(t) F:
#   rho' = D[c] rho - i[F, c rho + rho c^dag] + D[F] rho .
# JOINT: c = sqrt(k) S, F = g S  (one record of the summed "mass").
# LOCAL: c_A = sqrt(k) Z_A -> F_A = g Z_B ; c_B = sqrt(k) Z_B -> F_B = g Z_A
#        (each mass's own record steers the other: the Kafri-Taylor-Milburn
#        structure). All operators are diagonal, so every term multiplies
#        rho_xy by a number and the solution is rho_xy(0) exp(t lam_xy).
t_, k_, g_ = sp.symbols("t k g", positive=True)
bas = [(0, 0), (0, 1), (1, 0), (1, 1)]
zz = lambda bit: 1 - 2 * bit


def lam_joint(x, y, k, g):
    sx, sy = zz(x[0]) + zz(x[1]), zz(y[0]) + zz(y[1])
    return -(k + g ** 2) * (sx - sy) ** 2 / 2 \
        - sp.I * g * sp.sqrt(k) * (sx * (sx + sy) - (sx + sy) * sy)


def lam_local(x, y, k, g):
    a, b, a2, b2 = zz(x[0]), zz(x[1]), zz(y[0]), zz(y[1])
    return -(k + g ** 2) * ((a - a2) ** 2 + (b - b2) ** 2) / 2 \
        - sp.I * g * sp.sqrt(k) * (b * (a + a2) - (a + a2) * b2
                                   + a * (b + b2) - (b + b2) * a2)


def rho_series(lam, k, g, N=5):
    M = sp.zeros(4, 4)
    for i, x in enumerate(bas):
        for j, y in enumerate(bas):
            L = sp.expand(lam(x, y, k, g))
            M[i, j] = sp.Rational(1, 4) * sum((t_ * L) ** n / sp.factorial(n) for n in range(N))
    return M


def lead(lam):
    d = sp.expand(ptranspose_B(rho_series(lam, k_, g_), 2, 2).det(method="berkowitz"))
    return [sp.factor(d.coeff(t_, n)) for n in range(5)]


cj, cl = lead(lam_joint), lead(lam_local)
check("W1", cj[:4] == [0, 0, 0, 0]
      and sp.simplify(cj[4] + 8 * g_ ** 2 * k_ * (g_ ** 4 + 4 * g_ ** 2 * k_ + k_ ** 2)) == 0
      and cj[4].subs(g_, 0) == 0,
      "joint record + feedback: det = %s t^4 + O(t^5) (< 0 for every g, k > 0; "
      "control g = 0 -> 0)" % cj[4])
check("W2", cl[:4] == [0, 0, 0, 0]
      and sp.simplify(cl[4] - (g_ ** 2 - k_) ** 2 * (g_ ** 4 + 6 * g_ ** 2 * k_ + k_ ** 2)) == 0,
      "local records + cross feedback: det = %s t^4 + O(t^5) (>= 0; zero only at "
      "g^2 = k, settled in W4)" % cl[4])

# Closed forms at k = g = 1, exactly: write X = e^t, Y = e^{i t} as
# independent symbols so each identity is a rational-function identity.
Xs, Ys = sp.symbols("X Y", positive=True)


def rho_XY(lam):
    M = sp.zeros(4, 4)
    for i, x in enumerate(bas):
        for j, y in enumerate(bas):
            L = sp.expand(lam(x, y, 1, 1))
            M[i, j] = sp.Rational(1, 4) * Xs ** sp.re(L) * Ys ** sp.im(L)
    return M


cosh8 = (Xs ** 8 + Xs ** -8) / 2
cos8 = (Ys ** 8 + Ys ** -8) / 2
dL = ptranspose_B(rho_XY(lam_local), 2, 2).det()
formL = (cosh8 - cos8) * (cosh8 + cos8 - 2) * Xs ** -16 / 64
check("W4", sp.simplify(sp.together(dL - formL)) == 0,
      "local, g^2 = k: det = (cosh 8t - cos 8t)(cosh 8t + cos 8t - 2) e^{-16t}/64 "
      ">= 0 for all t (cosh+cos = 2 sum tau^{4n}/(4n)!): never entangles")
dJ = ptranspose_B(rho_XY(lam_joint), 2, 2).det()
r2 = Xs ** -8                                   # r^2 = e^{-8t}
sin2 = -(Ys ** 4 - Ys ** -4) ** 2 / 4           # sin^2(4t)
cos2 = (Ys ** 4 + Ys ** -4) ** 2 / 4            # cos^2(4t)
formJ = -r2 * sin2 * (1 + r2 ** 2 - 2 * r2 * cos2) / 32
bracket_gap = sp.simplify((1 + r2 ** 2 - 2 * r2 * cos2) - (1 - r2) ** 2 - 2 * r2 * sin2)
check("W3", sp.simplify(sp.together(dJ - formJ)) == 0 and bracket_gap == 0,
      "joint, g^2 = k: det = -e^{-8t} sin^2(4t) [1 + e^{-16t} - 2 e^{-8t} cos^2(4t)]/32, "
      "bracket = (1-e^{-8t})^2 + 2 e^{-8t} sin^2(4t) > 0: entangled for all t > 0 "
      "except t = n pi/4")
check("W5", sp.simplify(sp.together(dJ - formL)) != 0
      and sp.simplify(sp.together(dL - formJ)) != 0,
      "control: each closed form fails against the other model's det "
      "(the identity tests in W3/W4 can fail)")

# W6-W7  Record cross-talk is necessary but not sufficient.
# Two channels: c1 = sqrt(k)(Z_A + eps Z_B) with feedback F1 = g Z_B, and
# c2 = sqrt(k)(Z_B + eps Z_A) with F2 = g Z_A. eps = 0 is the local (KTM)
# model; eps = 1 makes BOTH records read the summed "mass", but each record
# still steers only one side.
eps_ = sp.symbols("epsilon", real=True)


def lam_xtalk(x, y, k, g, e=eps_):
    a, b, a2, b2 = zz(x[0]), zz(x[1]), zz(y[0]), zz(y[1])
    tot = 0
    for (cx, cy, Fx, Fy) in [((a + e * b), (a2 + e * b2), b, b2),
                             ((b + e * a), (b2 + e * a2), a, a2)]:
        cx, cy, Fx, Fy = sp.sqrt(k) * cx, sp.sqrt(k) * cy, g * Fx, g * Fy
        tot += -(cx - cy) ** 2 / 2 - (Fx - Fy) ** 2 / 2 \
            - sp.I * (Fx * (cx + cy) - (cx + cy) * Fy)
    return tot


cx_ = lead(lambda x, y, k, g: lam_xtalk(x, y, 1, g))
check("W6", cx_[:4] == [0, 0, 0, 0]
      and sp.simplify(cx_[4] - (eps_ ** 2 + g_ ** 2 - 1) ** 2
                      * (eps_ ** 4 + 2 * eps_ ** 2 * g_ ** 2 + 6 * eps_ ** 2
                         + g_ ** 4 + 6 * g_ ** 2 + 1)) == 0,
      "cross-talk family (k=1): det = %s t^4 + O(t^5) >= 0 for every eps, g" % cx_[4])
dX = ptranspose_B(rho_XY(lambda x, y, k, g: lam_xtalk(x, y, 1, 1, 1)), 2, 2).det()
cosh12 = (Xs ** 12 + Xs ** -12) / 2
F1p = 2 * cosh12 - 2 * cosh8 + 2 * cos8 - 2
F2p = 2 * cosh12 + 2 * cosh8 - 2 * cos8 - 2
formX = Xs ** -24 * F1p * F2p / 256
# Taylor coefficients of F1'/2 = cosh12t - cosh8t + cos8t - 1 are
# 12^{2n} - 8^{2n} + (-1)^n 8^{2n} > 0 (n odd: 12^{2n} - 2*8^{2n} > 0).
tt = sp.symbols("tt")
ser = sp.series(sp.cosh(12 * tt) - sp.cosh(8 * tt) + sp.cos(8 * tt) - 1, tt, 0, 14).removeO()
coef_ok = all(ser.coeff(tt, 2 * n) * sp.factorial(2 * n)
              == 12 ** (2 * n) - 8 ** (2 * n) + (-1) ** n * 8 ** (2 * n)
              and 12 ** (2 * n) - 8 ** (2 * n) + (-1) ** n * 8 ** (2 * n) > 0
              for n in range(1, 7))
check("W7", sp.simplify(sp.together(dX - formX)) == 0 and coef_ok
      and sp.simplify(sp.together(dX - formJ)) != 0,
      "eps = g = k = 1, all t: det = e^{-24t}[2cosh12t-2cosh8t+2cos8t-2]"
      "[2cosh12t+2cosh8t-2cos8t-2]/256 > 0: both records read the sum, "
      "never entangles (control: differs from the joint closed form W3)")

# W8  The W6 circle eps^2 + g^2 = 1 (leading coefficient zero), at the
#     interior point eps = 3/5, g = 4/5, k = 1: separable for ALL t,
#     by a computer-assisted proof (interval arithmetic, mpmath.iv).
#     All four 4x4 states here share one pattern: rho = 1/4 [[1,u,u,w],
#     [u*,1,c,u*],[u*,c,1,u*],[w,u,u,1]] with u = r e^{-i phi}. Its exact
#     determinant (symbolic, checked below) is det rho^{T_B} = -B/256 with
#       B = -(1-c)(1-w)[(1+c)(1+w) - 4r^2] + 8 r^2 sin^2 phi [(c+w) - 2r^2 cos^2 phi].
from mpmath import iv, mpf
import mpmath

rr, ph_, cc, ww = sp.symbols("r phi c w", positive=True)
uu = rr * sp.exp(-sp.I * ph_)
tmpl = sp.Rational(1, 4) * sp.Matrix([[1, uu, uu, ww], [sp.conjugate(uu), 1, cc, sp.conjugate(uu)],
                                      [sp.conjugate(uu), cc, 1, sp.conjugate(uu)], [ww, uu, uu, 1]])
Bsym = -(1 - cc) * (1 - ww) * ((1 + cc) * (1 + ww) - 4 * rr ** 2) \
    + 8 * rr ** 2 * sp.sin(ph_) ** 2 * ((cc + ww) - 2 * rr ** 2 * sp.cos(ph_) ** 2)
tmpl_ok = sp.simplify(sp.expand((ptranspose_B(tmpl, 2, 2).det() + Bsym / 256).rewrite(sp.exp))) == 0
# the circle-point rate matrix, in units tau = 4t/5 (rates x 25/20):
Lc = sp.Matrix(4, 4, lambda i, j: sp.expand(sp.Rational(25, 20)
                                            * lam_xtalk(bas[i], bas[j], 1, sp.Rational(4, 5), sp.Rational(3, 5))))
pattern_ok = (Lc[0, 1] == -5 - 4 * sp.I and Lc[1, 2] == -4 and Lc[0, 3] == -16
              and Lc[1, 0] == -5 + 4 * sp.I and Lc[1, 3] == -5 + 4 * sp.I and Lc[3, 1] == -5 - 4 * sp.I)
tau_ = sp.symbols("tau", positive=True)


def certify_negative(r2, phi, c, w, N=40, delta=mpf("0.02"), T=mpf("0.5")):
    """Return True only if B(tau) < 0 is certified on (0, oo)."""
    Bt = sp.expand(sp.powsimp(sp.expand(Bsym.subs({rr ** 2: r2}).subs(
        {rr: sp.sqrt(r2), ph_: phi, cc: c, ww: w}).rewrite(sp.exp))))
    coll = {}
    for tm in sp.Add.make_args(Bt):
        co, rest = tm.as_independent(tau_)
        z = 0 if rest == 1 else sp.simplify(sp.diff(rest, tau_) / rest)
        coll[z] = coll.get(z, 0) + co
    A_ = sum(abs(a) for a in coll.values())
    Z_ = max(abs(z) for z in coll)
    b = [sp.nsimplify(sp.simplify(sum(a * z ** n for z, a in coll.items()) / sp.factorial(n)))
         for n in range(N + 1)]
    n0 = next(n for n, bn in enumerate(b) if bn != 0)
    if not b[n0] < 0:
        return False, b[n0]
    iv.dps = 50
    Af, Zf = mpf(str(sp.N(A_, 30))), mpf(str(sp.N(Z_, 30)))
    tail = Af * Zf ** (N + 1) * delta ** (N + 1 - n0) * mpmath.e ** (Zf * delta) / mpmath.factorial(N + 1)
    bf = [iv.mpf(str(sp.N(bn, 60))) for bn in b]
    for i in range(200):                          # (0, delta]: B / tau^n0 < 0
        x = iv.mpf([delta * i / 200, delta * (i + 1) / 200])
        s = iv.mpf(0)
        for n in range(N, n0 - 1, -1):
            s = s * x + bf[n]
        if not (s + tail).b < 0:
            return False, "small"
    Breal = Bsym.subs({rr: sp.sqrt(r2), ph_: phi, cc: c, ww: w})   # real exp/sin/cos form
    fB = sp.lambdify(tau_, Breal, modules=[{"exp": iv.exp, "sin": iv.sin, "cos": iv.cos, "sqrt": iv.sqrt}])
    stack = [(delta, T)]
    while stack:                                  # [delta, T]: direct interval eval
        a, bb = stack.pop()
        if iv.mpf(fB(iv.mpf([a, bb]))).b < 0:
            continue
        if bb - a < mpf("1e-9"):
            return False, "middle"
        m = (a + bb) / 2
        stack += [(a, m), (m, bb)]
    return True, b[n0]


# large tau: B <= -(1-c)(1-w)[(1+c)(1+w)-4r^2] + 8 r^2 (c+w); at tau >= 1/2
Tq = mpf("0.5")
large_ok = ((1 - mpmath.e ** (-4 * Tq)) * (1 - mpmath.e ** (-16 * Tq)) * (1 - 4 * mpmath.e ** (-10 * Tq))
            > 16 * mpmath.e ** (-14 * Tq))
okC, b6 = certify_negative(sp.exp(-10 * tau_), 4 * tau_, sp.exp(-4 * tau_), sp.exp(-16 * tau_))
# control: the joint-record model W3 (k=g=1): r^2 = e^{-8t}, phi = 4t, c = 1,
# w = e^{-16t}. There B > 0 (entangled), so the certifier must refuse.
okJ, _ = certify_negative(sp.exp(-8 * tau_), 4 * tau_, sp.Integer(1), sp.exp(-16 * tau_))
check("W8", tmpl_ok and pattern_ok and okC and large_ok and b6 == sp.Rational(-640000, 3) and not okJ,
      "circle point eps=3/5, g=4/5: B = %s tau^6 + ..., certified B < 0 on (0, oo) "
      "(series + tail bound, interval boxes, tau >= 1/2 bound): separable for all t. "
      "Control: certifier refuses the joint model W3" % b6)

# W9-W10  Short-time order counting for simultaneous coupling with G monitored at rate gam
#     (mediator-axioms.md 4c). rho(t) = sum_n t^n L^n rho0 / n!, exact through t^10.
gam_ = sp.symbols("gamma", positive=True)
tS = sp.symbols("tS", positive=True)


def kpn(*ms):
    out = ms[0]
    for m in ms[1:]:
        out = sp.kronecker_product(out, m)
    return out


def L_app(Hm, Ls, r):
    out = -sp.I * (Hm * r - r * Hm)
    for C in Ls:
        out += C * r * C.H - (C.H * C * r + r * C.H * C) / 2
    return out.expand()


def det_series(Hm, Ls, r0, dA, dG, dB, N=10):
    terms, r = [r0], r0
    for n in range(1, N + 1):
        r = L_app(Hm, Ls, r) / n
        terms.append(r)
    rho = sum((tS ** n * terms[n] for n in range(N + 1)), sp.zeros(*r0.shape))
    d = dA * dB
    R = sp.zeros(d, d)
    for a in range(dA):
        for b in range(dB):
            for a2 in range(dA):
                for b2 in range(dB):
                    R[a * dB + b, a2 * dB + b2] = sum(rho[(a * dG + g) * dB + b, (a2 * dG + g) * dB + b2]
                                                      for g in range(dG))
    PT = sp.Matrix(d, d, lambda i, j: R[(i // dB) * dB + (j % dB), (j // dB) * dB + (i % dB)])
    dt = sp.expand(PT.det(method="berkowitz"))
    return [sp.factor(dt.coeff(tS, n)) for n in range(N + 1)]


Ys = sp.Matrix([[0, -sp.I], [sp.I, 0]])
pl2 = sp.Matrix([1, 1]) / sp.sqrt(2)
psiQ = kpn(pl2, pl2, pl2)
cQ = det_series(kpn(Z, Z, I2) + kpn(I2, Ys, Z), [sp.sqrt(gam_ / 2) * kpn(I2, Z, I2)],
                psiQ * psiQ.H, 2, 2, 2)
check("W9", cQ[:8] == [0] * 8 and cQ[8] == -1 and sp.simplify(cQ[9] - sp.Rational(7, 5) * gam_) == 0,
      "qubit, Z records: det = %s t^8 + %s t^9 + ... : entangled at short times for EVERY gamma "
      "(entangling order t^8 precedes the first monitoring term) -> no threshold" % (cQ[8], cQ[9]))


def trq(i, j, ph):
    m = sp.zeros(3, 3)
    m[i, j] = ph
    m[j, i] = sp.conjugate(ph)
    return m


uq = sp.Matrix([1, 1, 1]) / sp.sqrt(3)
psiT = kpn(pl2, uq, pl2)
cT = det_series(kpn(Z, trq(0, 1, 1), I2) + kpn(I2, trq(1, 2, sp.I), Z),
                [sp.sqrt(gam_) * kpn(I2, sp.diag(*v), I2) for v in ([1, 0, 0], [0, 1, 0], [0, 0, 1])],
                psiT * psiT.H, 2, 3, 2)
check("W10", cT[:9] == [0] * 9 and sp.simplify(cT[9] - sp.Rational(4, 135) * gam_) == 0
      and sp.simplify(cT[10].subs(gam_, 0) + sp.Rational(120, 9720)) == 0,
      "qutrit, disjoint transitions: det = %s t^9 + (%s) t^10 + ... : for every gamma > 0 the "
      "monitoring term (t^9, > 0) precedes the entangling term, so no early transient; control "
      "gamma = 0: t^10 coefficient -120/9720 < 0 (entangling)" % (cT[9], cT[10]))

print()
allok = all(ok for _, ok in results)
print("mediator_axioms_exact: %s (%d checks)" % ("ALL PASS" if allok else "FAILURES", len(results)))
sys.exit(0 if allok else 1)
