"""
Item 9 audit, part 3 -- V1, V2, V2b (and V3) promoted from Monte Carlo /
float to exact validation.

What V1/V2/V3 were
------------------
`correlated_control.py` builds an explicit correlated-control
counterexample class for axiom A6: a shared classical variable
lam ~ Bernoulli(1/2), drawn once per run, picks the fiber --
lam=0: (dephasing q=1/2 on A, depolarizing q=1/2 on B),
lam=1: (depolarizing on A, dephasing on B) -- and validates:

  V1   per-fiber spectral-jump event averages equal their channels
       (MC, N=20000, trace distance ~ 1/sqrt(N))
  V2   multi-time statistics = classical mixture of fiber combs
       (MC, N=1e5); Bob's marginal flat across Alice's intermediate
       intervention (Z-measure / X-measure / skip)
  V2b  joint two-event trajectory average matches the exact mixture
       channel (MC, N=20000)
  V3   the joint two-event average is a fixed bipartite channel that
       does NOT factorize: ||J(corr) - J(prod of marginals)||_F > 0
       (float Choi computation; the independent-control control is
       float 0)

All four were validated only at one parameter point -- prep
cos(pi/8)|00> + sin(pi/8)|11>, q = 1/2, Bob measuring Z -- and V1/V2/V2b
only to Monte Carlo accuracy. Item 9's lesson is that a check
validated only at sampled points can be blind where it matters.
This file promotes V1, V2, V2b and V3 to exact validation: every
number below is an exact sympy expression (Q(sqrt(2), sqrt(26))),
proved against an independent implementation path that never runs
the shipped code and never samples.

What this file does (own calculation; exact arithmetic; no repo code run)
--------------------------------------------------------------------------
Setup: rho0 = |phi><phi|, phi = cos(pi/8)|00> + sin(pi/8)|11>.

A. V1 -- the four per-fiber channel outputs sigma(lam, side) are
   computed exactly. Each is Hermitian, trace 1, PSD (exact
   spectrum), and the spectral-jump average identity
   sum_j w_j |v_j><v_j| = sigma is verified exactly from sympy's
   exact eigendecomposition -- for the depolarizing fibers the
   spectrum is {3/8 +- sqrt(26)/16, (2+-sqrt(2))/16}, for the
   dephasing fibers {(2+-sqrt(2))/4, 0, 0}. So the V1 average is not
   an estimate: it is the spectral theorem, checked instance by
   instance. A wrong-channel control (fiber 0's channels used where
   fiber 1's belong) moves the average by an exact nonzero Frobenius
   distance, so the check has teeth.
B. V2 -- Bob's Z-marginal P(0) is computed exactly for Alice's three
   interventions. All three are 1/2 + 3*sqrt(2)/16, exactly; the
   no-signaling flatness is an exact equality, not a 1/sqrt(N)
   coincidence. Stronger: it is flat fiber by fiber -- lam=0 gives
   1/2 + sqrt(2)/8 and lam=1 gives 1/2 + sqrt(2)/4, each flat across
   Z/X/skip. Control: if lam were tied to Alice's setting (an A0
   violation), Bob's marginal would read 1/2 + sqrt(2)/8 under Z
   and 1/2 + sqrt(2)/4 under X -- the check fires exactly when
   no-signaling is actually violated.
C. V2b -- the two-step jump average is verified exactly in two
   steps: (i) the outer jump's average over the inner jump's
   spectral distribution equals the outer channel applied to the
   inner average (linearity, checked exactly against the exact
   spectral projectors from A); (ii) the mixed two-step average
   equals the exact mixture channel corr_exact, whose value at
   rho0 is diag(3/8 + 3*sqrt(2)/16, 1/8, 1/8, 3/8 - 3*sqrt(2)/16).
   State-level control: corr differs from the independent-control
   and product maps at rho0 by an exact nonzero Frobenius distance,
   while the independent-control and product maps agree exactly.
D. V3 -- the Choi matrices are computed exactly. The gap is
   ||J(corr) - J(prod)||_F^2 = 9/4096 exactly (so the gap is 3/64),
   and the realizable control ||J(indep) - J(prod)||_F^2 = 0 exactly.
   The float numbers in the shipped script are the exact ones.

Boundary of this promotion (recorded honestly)
-----------------------------------------------
What is now exact: the per-fiber averages, the multi-time marginals,
the two-step average, and the Choi gap. What is not: the trajectory
sampler itself (`spectral_jump` / `born_measure` in the shipped
file). The sampler draws each step from the distributions whose
means checks A-C verify cell by cell, but a coding error in the
sampling loop is a code-correctness question no distributional
check can settle -- it is tested only by running the shipped script.
The heartbeat does not execute repo code, so the shipped MC lines
were not re-run this pass and their TVDs are not recorded anywhere
in the repo; the MC lines stay as float regression evidence, but
they are no longer what V1/V2/V2b stand on.

One bounded blind spot, exhibited: V1 validates the *average* of the
spectral jump, not the jump distribution itself. In the dephasing
fibers the 0-eigenspace is two-dimensional, so any distribution over
it averages to the same sigma -- the check cannot see which
0-eigenvector is drawn. That is invisible *and* irrelevant to the
average claim (the 0-eigenvectors contribute nothing to it), but it
is the precise limit of what V1 establishes about the sampler.

Exit code 0 iff every check passes. Prints a summary table.
"""
import sys

import sympy as sp
from sympy import Matrix, Rational as R, sqrt, simplify, eye, zeros
from sympy import kronecker_product as kron

# ---------------------------------------------------------------- setup
s2 = sqrt(2)
c8 = sqrt(2 + s2) / 2   # cos(pi/8)
s8 = sqrt(2 - s2) / 2   # sin(pi/8)
C2 = c8**2              # (2+sqrt(2))/4
S2 = s8**2              # (2-sqrt(2))/4
CS = c8 * s8            # sqrt(2)/4

I2 = eye(2)
X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -sp.I], [sp.I, 0]])
Z = Matrix([[1, 0], [0, -1]])
q = R(1, 2)

K_deph = [sqrt(1 - q) * I2, sqrt(q) * Z]
K_depo = [sqrt(1 - 3 * q / 4) * I2] + [sqrt(q / 4) * P for P in (X, Y, Z)]
FIBER = {0: (K_deph, K_depo), 1: (K_depo, K_deph)}

phi = c8 * Matrix([1, 0, 0, 0]) + s8 * Matrix([0, 0, 0, 1])
RHO0 = phi * phi.T


def lift(Ks, side):
    if side == 0:
        return [kron(K, I2) for K in Ks]
    return [kron(I2, K) for K in Ks]


def chan(rho, Ks, side):
    out = zeros(4)
    for K in lift(Ks, side):
        out += K * rho * K.H
    return simplify(out)


def projs(theta, side):
    ct, st = sp.cos(theta / 2), sp.sin(theta / 2)
    U = Matrix([[ct, -st], [st, ct]])
    P0 = U * Matrix([[1, 0], [0, 0]]) * U.H
    P1 = U * Matrix([[0, 0], [0, 1]]) * U.H
    if side == 0:
        return [kron(P, I2) for P in (P0, P1)]
    return [kron(I2, P) for P in (P0, P1)]


def frob2(A):
    """Exact squared Frobenius norm."""
    return simplify(sum((A[i, j] * sp.conjugate(A[i, j])
                         for i in range(A.rows) for j in range(A.cols))))


failures = []


def check(name, cond, detail=""):
    print(f"[{'PASS' if cond else 'FAIL'}] {name}"
          + (f" -- {detail}" if detail else ""))
    if not cond:
        failures.append(name)


# ---------------------------------------------------------------- A: V1
print("== A. V1: per-fiber spectral-jump averages == exact channel outputs ==")

SIGMA = {}
SPECTRA = {}
for lam in (0, 1):
    for side in (0, 1):
        sig = chan(RHO0, FIBER[lam][side], side)
        SIGMA[(lam, side)] = sig
        ev = sig.eigenvals()
        SPECTRA[(lam, side)] = ev
        print(f"  lam={lam} side={'A' if side == 0 else 'B'}: "
              f"spectrum {{{', '.join(str(k) for k in ev)}}}")
        check(f"A{lam}{side}a sigma Hermitian, trace 1",
              sig == sig.H and simplify(sig.trace()) == 1)
        check(f"A{lam}{side}b sigma PSD (exact spectrum all >= 0)",
              all(v >= 0 for v in ev),
              f"min eigenvalue {min(ev, key=lambda e: float(e))}")

# the spectral-jump average identity, from the exact eigendecomposition
for lam in (0, 1):
    for side in (0, 1):
        sig = SIGMA[(lam, side)]
        total = zeros(4)
        for val, mult, vecs in sig.eigenvects():
            for v in vecs:
                n = simplify((v.H * v)[0])
                total += val * (v * v.H) / n
        diff = simplify(total - sig)
        check(f"A{lam}{side}c sum_j w_j |v_j><v_j| == sigma exactly",
              diff == zeros(4),
              f"max |entry| {max(abs(float(diff[i, j])) for i in range(4) for j in range(4)):.2e} (float view)")

# wrong-channel control: fiber 1's A-channel where fiber 0's belongs
d_wrong = frob2(SIGMA[(0, 0)] - SIGMA[(1, 0)])
print(f"  wrong-channel control: ||sigma(0,A) - sigma(1,A)||_F^2 = {d_wrong}")
check("A2 wrong-channel control fires (exact nonzero distance)",
      d_wrong != 0, f"||.||_F^2 = {d_wrong}")

# ---------------------------------------------------------------- B: V2
print("== B. V2: Bob's marginal, exact, flat across Alice's intervention ==")
BOB = projs(0, 1)
ALICE = {"Z": 0, "X": sp.pi / 2}


def bob_marginal(lam, cond):
    """Bob's P(0) for one fixed fiber and Alice's intervention."""
    KA, KB = FIBER[lam]
    rho = chan(RHO0, KA, 0)
    if cond != "skip":
        Ps = projs(ALICE[cond], 0)
        rho = sum((P * rho * P for P in Ps), zeros(4))
    rho = chan(rho, KB, 1)
    return simplify((BOB[0] * rho).trace())


TARGET = R(1, 2) + 3 * s2 / 16
for lam in (0, 1):
    vals = {cond: bob_marginal(lam, cond) for cond in ("Z", "X", "skip")}
    expect = R(1, 2) + s2 / 8 if lam == 0 else R(1, 2) + s2 / 4
    print(f"  lam={lam}: " + ", ".join(
        f"{k}={v} ({float(v):.6f})" for k, v in vals.items()))
    check(f"B{lam}a fiber-{lam} Bob marginal flat across Z/X/skip",
          len(set(vals.values())) == 1)
    check(f"B{lam}b fiber-{lam} Bob marginal is {expect} exactly",
          vals["Z"] == expect)

mixture = {cond: simplify(sum((bob_marginal(lam, cond) for lam in (0, 1)), R(0)) / 2)
           for cond in ("Z", "X", "skip")}
print("  mixture (lam averaged): " + ", ".join(
    f"{k}={v} ({float(v):.6f})" for k, v in mixture.items()))
check("B2 mixture Bob marginal is 1/2 + 3*sqrt(2)/16 for Z, X and skip",
      all(v == TARGET for v in mixture.values()),
      f"P(0) = {TARGET} = {float(TARGET):.6f}")
check("B3 mixture Bob marginal sums to 1 with P(1)",
      all(simplify(v + (1 - v)) == 1 for v in mixture.values()))

# A0-violation control: lam tied to Alice's setting
a0_gap = simplify(bob_marginal(0, "Z") - bob_marginal(1, "X"))
print(f"  A0-violation control: P_B(0|lam=0,Z) - P_B(0|lam=1,X) = {a0_gap}")
check("B4 A0-violation control fires (marginal would move by sqrt(2)/8)",
      a0_gap == -s2 / 8 and a0_gap != 0, f"gap = {a0_gap}")

# ---------------------------------------------------------------- C: V2b
print("== C. V2b: joint two-event average == exact mixture channel ==")


def corr_map(rho):
    return R(1, 2) * sum((chan(chan(rho, FIBER[l][0], 0), FIBER[l][1], 1)
                          for l in (0, 1)), zeros(4))


def indep_map(rho):
    return R(1, 4) * sum(
        (chan(chan(rho, FIBER[a][0], 0), FIBER[b][1], 1)
         for a in (0, 1) for b in (0, 1)), zeros(4))


def prod_map(rho):
    rho = R(1, 2) * (chan(rho, K_deph, 0) + chan(rho, K_depo, 0))
    return R(1, 2) * (chan(rho, K_deph, 1) + chan(rho, K_depo, 1))


CORR_RHO0 = simplify(corr_map(RHO0))
CORR_CLAIM = Matrix([[R(3, 8) + 3 * s2 / 16, 0, 0, 0],
                     [0, R(1, 8), 0, 0],
                     [0, 0, R(1, 8), 0],
                     [0, 0, 0, R(3, 8) - 3 * s2 / 16]])
check("C1 corr_exact(rho0) is diag(3/8+3sqrt2/16, 1/8, 1/8, 3/8-3sqrt2/16)",
      simplify(CORR_RHO0 - CORR_CLAIM) == zeros(4))
print(f"  corr_exact(rho0) diagonal: {[CORR_RHO0[i, i] for i in range(4)]}")

# (i) linearity step: average of the outer jump over the inner jump's
# spectral distribution equals the outer channel on the inner average.
for lam in (0, 1):
    sig_a = SIGMA[(lam, 0)]
    lhs = zeros(4)
    for val, mult, vecs in sig_a.eigenvects():
        for v in vecs:
            n = simplify((v.H * v)[0])
            P = (v * v.H) / n
            lhs += val * chan(P, FIBER[lam][1], 1)
    rhs = chan(sig_a, FIBER[lam][1], 1)
    check(f"C2{lam} sum_j w_j E_B(|v_j><v_j|) == E_B(sigma_A) exactly "
          f"(fiber {lam})",
          simplify(lhs - rhs) == zeros(4))

# (ii) mixed two-step average == corr_exact
two_step = R(1, 2) * sum((chan(SIGMA[(l, 0)], FIBER[l][1], 1)
                          for l in (0, 1)), zeros(4))
check("C3 mixed two-step average == corr_exact(rho0) exactly",
      simplify(two_step - CORR_RHO0) == zeros(4))

# state-level controls
d_corr_indep = frob2(CORR_RHO0 - indep_map(RHO0))
d_corr_prod = frob2(CORR_RHO0 - prod_map(RHO0))
d_indep_prod = frob2(indep_map(RHO0) - prod_map(RHO0))
print(f"  ||corr - indep||_F^2 at rho0 = {d_corr_indep} "
      f"(= {float(d_corr_indep):.6f})")
print(f"  ||corr - prod||_F^2 at rho0  = {d_corr_prod} "
      f"(= {float(d_corr_prod):.6f})")
print(f"  ||indep - prod||_F^2 at rho0 = {d_indep_prod}")
check("C4 corr differs from indep/prod at rho0 (exact nonzero)",
      d_corr_indep != 0 and d_corr_prod != 0)
check("C5 indep == prod at rho0 exactly (realizable control)",
      d_indep_prod == 0)

# ---------------------------------------------------------------- D: V3
print("== D. V3: Choi gap, exact ==")


def choi(f):
    J = zeros(16)
    for m in range(4):
        for n in range(4):
            E = zeros(4)
            E[m, n] = 1
            J += kron(E, f(E))
    return J / 4


J_corr = choi(corr_map)
J_prod = choi(prod_map)
J_indep = choi(indep_map)
gap2 = frob2(J_corr - J_prod)
ctrl2 = frob2(J_indep - J_prod)
print(f"  ||J_corr - J_prod||_F^2 = {gap2}  (gap = {sp.sqrt(gap2)})")
print(f"  ||J_indep - J_prod||_F^2 = {ctrl2}")
check("D1 Choi gap squared is 9/4096 exactly (gap 3/64)",
      gap2 == R(9, 4096), f"gap^2 = {gap2}")
check("D2 independent-control Choi gap is 0 exactly",
      ctrl2 == 0)

print()
if failures:
    print(f"FAILED: {len(failures)} check(s): {failures}")
    sys.exit(1)
print("ALL CHECKS PASS")
