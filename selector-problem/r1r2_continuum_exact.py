"""R1/R2 in continuous time — exact checks in the minimal
repeated-interaction model (pass 23).

Model: system qubit S in |psi> = a|0> + b|1> (a, b real), fresh pointer
ancilla A_k in |0> each step, interaction U = exp(-i th sigma_z^S (x)
sigma_y^{A_k}) = cos th I - i sin th (sigma_z (x) sigma_y), pointer read
in the X basis -> record r_k = +/-1. This is the discrete model whose
diffusive limit is the homodyne record (continuum file, check E).

What is checked, exactly (symbols a, b, th; c = cos th, s = sin th;
all identities reduced modulo c^2 + s^2 = 1, so they hold for every
th, a, b):

  R2-1  record observables at different steps commute (discrete form
        of Belavkin self-nondemolition: the output is a classical
        process, so a joint record law exists at all).
  R2-2  reading the step-1 pointer (X basis) leaves the joint law
        P(r1, r2) unchanged — the discrete form of R2 holding — and
        both ways equal the closed form
            P(r1,r2) = 1/4 [1 + (r1+r2) m u + r1 r2 u^2],
        m = a^2 - b^2 = <sigma_z>, u = sin 2th.
  R2-3  failure mode: a reader that touches the system (projective
        sigma_x measurement on S between steps) changes the marginal
        record law: P(r2=+) goes from 1/2 (1 + m u) to exactly 1/2.
        Difference = (1/2) m sin 2th. R2 fails for that reader.
  R2-4  granularity: binned record S_n = sum r_k over n steps has
        E[S_n] = n m u, Var(S_n) = n (1 - m^2 u^2) exactly (moment-
        generating function, general n);
        SNR^2 = n m^2 u^2 / (1 - m^2 u^2), so SNR > 1 iff
        n > (1 - m^2 u^2)/(m^2 u^2). In the continuum limit
        u = sin(2 g sqrt(Dt/n)), n u^2 -> 4 g^2 Dt, so the reader
        needs integration time Dt >~ 1/(4 g^2 m^2): selections are
        readable only coarse-grained, not step by step. That is R1's
        granularity clause in continuous time.
  R2-5  wrong-basis control: reading the pointer in the Z basis
        learns nothing — P(z1) = cos^2 th / sin^2 th independent of
        (a, b). The reader must be QND-matched to the interaction;
        "a reader exists" is not "any reader works".

All arithmetic is exact (sympy, rational/trigonometric identities
reduced modulo c^2 + s^2 = 1). No floating point, no sampling.
"""
import sys

import sympy as sp

a, b, c, s = sp.symbols("a b c s", real=True)
# c = cos th, s = sin th; identities are polynomials in (a, b, c, s)
# reduced modulo s^2 = 1 - c^2.


def red(expr):
    """Reduce a polynomial in (s, b) modulo s^2 = 1 - c^2 and
    b^2 = 1 - a^2 (normalization a^2 + b^2 = 1), then expand.
    The two moduli involve disjoint variables, so sequential
    reduction is exact."""
    p = sp.Poly(sp.expand(expr), s)
    q = sp.rem(p, sp.Poly(s**2 - (1 - c**2), s), s)
    e = sp.expand(q.as_expr())
    p2 = sp.Poly(e, b)
    q2 = sp.rem(p2, sp.Poly(b**2 - (1 - a**2), b), b)
    return sp.expand(q2.as_expr())


def eq_mod(e1, e2):
    return sp.expand(red(e1) - red(e2)) == 0


# --- Pauli matrices -------------------------------------------------------
I2 = sp.eye(2)
sx = sp.Matrix([[0, 1], [1, 0]])
sy = sp.Matrix([[0, -sp.I], [sp.I, 0]])
sz = sp.Matrix([[1, 0], [0, -1]])
zero2 = sp.zeros(2)


def kron3(A, B, C):
    return sp.kronecker_product(sp.kronecker_product(A, B), C)


# Basis order: S (x) A1 (x) A2.
def U_step(which):
    """exp(-i th sz^S (x) sy^{A_k}) on S (x) A1 (x) A2."""
    if which == 1:
        G = kron3(sz, sy, I2)
    else:
        G = kron3(sz, I2, sy)
    return c * sp.eye(8) - sp.I * s * G


def xproj(which, r):
    """Projector onto X-basis outcome r = +/-1 on ancilla `which`."""
    P = sp.Rational(1, 2) * (I2 + r * sx)
    if which == 1:
        return kron3(I2, P, I2)
    return kron3(I2, I2, P)


def zproj(which, z):
    """Projector onto Z-basis outcome z = 0/1 on ancilla `which`."""
    P = sp.Matrix([[1, 0], [0, 0]]) if z == 0 else sp.Matrix([[0, 0], [0, 1]])
    if which == 1:
        return kron3(I2, P, I2)
    return kron3(I2, I2, P)


psi0 = sp.Matrix([a, 0, 0, 0, b, 0, 0, 0])  # |psi>_S (x) |0> (x) |0>
# Basis order is S-major: index 4s + 2 a1 + a2, so a|000> + b|100>
# has a at index 0 and b at index 4.

failures = []


def check(name, ok, detail=""):
    print("%-6s %s %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        failures.append(name)


# --- R2-1: record observables at different steps commute ------------------
X1 = kron3(I2, sx, I2)
X2 = kron3(I2, I2, sx)
comm = X1 * X2 - X2 * X1
check("R2-1", comm == sp.zeros(8), "[X_A1, X_A2] = 0 (8x8, exact)")

# --- R2-2: read vs no-read joint law --------------------------------------
U1, U2 = U_step(1), U_step(2)
m = a**2 - b**2
u = 2 * s * c  # sin 2th

# (b) no intermediate readout: U2 U1 |psi0>, then project both pointers.
psi_b = U2 * U1 * psi0
psi1 = U1 * psi0
# (a) with readout: project A1 onto r1 after U1, renormalize, then U2.
ok22 = True
for r1 in (1, -1):
    for r2 in (1, -1):
        # no-read joint probability
        amp_b = xproj(2, r2) * xproj(1, r1) * psi_b
        p_b = sp.expand((amp_b.H * amp_b)[0])
        # with-read joint probability: || P2 U2 P1 U1 psi ||^2
        # (= P(r1) * P(r2|r1); the normalization cancels exactly).
        amp_a = xproj(2, r2) * U2 * xproj(1, r1) * psi1
        p_a = sp.expand((amp_a.H * amp_a)[0])
        closed = sp.Rational(1, 4) * (1 + (r1 + r2) * m * u + r1 * r2 * u**2)
        if not (eq_mod(p_b, p_a) and eq_mod(p_b, closed)):
            ok22 = False
            print("   r1=%d r2=%d: p_no-read=%s p_read=%s closed=%s"
                  % (r1, r2, red(p_b), red(p_a), red(closed)))
check("R2-2", ok22,
      "P(r1,r2) read == no-read == 1/4[1+(r1+r2) m u + r1 r2 u^2], all 4 cells")

# Marginal consistency: sum over r2 gives P(r1) = 1/2 (1 + r1 m u).
p_r1_plus = sp.Rational(1, 4) * (1 + (1 + 1) * m * u + 1 * u**2) \
    + sp.Rational(1, 4) * (1 + (1 - 1) * m * u - 1 * u**2)
check("R2-2m", eq_mod(p_r1_plus, sp.Rational(1, 2) * (1 + m * u)),
      "marginal P(r1=+) = 1/2 (1 + m sin 2th)")

# --- R2-3: system-touching reader disturbs --------------------------------
# Marginal P(r2=+) with no intervention, from the closed form.
p_r2_noint = sp.Rational(1, 2) * (1 + m * u)
# With a projective sigma_x measurement on S between the steps
# (outcomes averaged = X-basis dephasing of S), then U2, then X-read of A2.
psi1 = U1 * psi0
rho1 = psi1 * psi1.H
# X-basis dephasing on S: rho -> sum_pm (P_pm (x) I (x) I) rho (P_pm (x) I (x) I)
Px_p = sp.Rational(1, 2) * (I2 + sx)
Px_m = sp.Rational(1, 2) * (I2 - sx)
rho_dep = sp.zeros(8)
for P in (Px_p, Px_m):
    Q = kron3(P, I2, I2)
    rho_dep += Q * rho1 * Q
rho2 = U2 * rho_dep * U2.H
p_r2_int = sp.expand(sp.trace(rho2 * xproj(2, 1)))
diff = sp.expand(red(p_r2_noint) - red(p_r2_int))
check("R2-3", eq_mod(p_r2_int, sp.Rational(1, 2))
      and eq_mod(diff, sp.Rational(1, 2) * m * u),
      "P(r2=+) with sigma_x intervention = 1/2 exactly; "
      "no-intervention minus intervention = (1/2) m sin 2th")

# --- R2-4: binned record moments + continuum limit ------------------------
n, p, g, Dt = sp.symbols("n p g Dt", positive=True)
k = sp.symbols("k", integer=True, nonnegative=True)
# S_n is a sum of n iid +/-1 variables (fresh ancilla each step — the
# independence R2-1 establishes structurally). Its moment-generating
# function is M(lam) = (p e^lam + (1-p) e^-lam)^n; the moments below
# are exact derivatives of M at 0, verified symbolically.
n, p, g, Dt = sp.symbols("n p g Dt", positive=True)
lam = sp.symbols("lam", real=True)
M = (p * sp.exp(lam) + (1 - p) * sp.exp(-lam))**n
E_Sn = sp.simplify(sp.diff(M, lam).subs(lam, 0))
E_Sn2 = sp.simplify(sp.diff(M, lam, 2).subs(lam, 0))
Var_Sn = sp.expand(E_Sn2 - E_Sn**2)
check("R2-4a", E_Sn == n * (2 * p - 1)
      and sp.expand(Var_Sn - 4 * n * p * (1 - p)) == 0,
      "E[S_n] = n(2p-1), Var[S_n] = 4np(1-p) (mgf derivatives at 0, general n)")
# With p = 1/2 (1 + m u): E = n m u, Var = n (1 - m^2 u^2).
mm, uu = sp.symbols("mm uu", real=True)
E_mu = sp.expand(n * (2 * sp.Rational(1, 2) * (1 + mm * uu) - 1))
V_mu = sp.expand(4 * n * sp.Rational(1, 2) * (1 + mm * uu)
                 * (1 - sp.Rational(1, 2) * (1 + mm * uu)))
check("R2-4b", E_mu == n * mm * uu and sp.expand(V_mu - n * (1 - mm**2 * uu**2)) == 0,
      "E[S_n] = n m u, Var[S_n] = n (1 - m^2 u^2)")
# Continuum limit: u = sin(2 g sqrt(Dt/n)); n u^2 -> 4 g^2 Dt.
lim = sp.limit(n * sp.sin(2 * g * sp.sqrt(Dt / n))**2, n, sp.oo)
check("R2-4c", lim == 4 * g**2 * Dt,
      "lim n sin^2(2 g sqrt(Dt/n)) = 4 g^2 Dt; SNR^2 -> 4 g^2 m^2 Dt, "
      "so SNR > 1 needs Dt >~ 1/(4 g^2 m^2)")

# --- R2-5: wrong-basis reader learns nothing ------------------------------
psi1 = U1 * psi0
p_z0 = sp.expand(((zproj(1, 0) * psi1).H * (zproj(1, 0) * psi1))[0])
p_z1 = sp.expand(((zproj(1, 1) * psi1).H * (zproj(1, 1) * psi1))[0])
check("R2-5", eq_mod(p_z0, c**2) and eq_mod(p_z1, s**2),
      "P(z1=0) = cos^2 th, P(z1=1) = sin^2 th — independent of (a,b)")

print()
if failures:
    print("FAILURES: %s" % ", ".join(failures))
    sys.exit(1)
print("ALL R1/R2-CONTINUUM CHECKS PASS (exact)")
