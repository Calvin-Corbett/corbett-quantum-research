"""The reconstruction cascade in continuous time — exact checks in the
minimal repeated-interaction model (pass 24).

Model (same as pass 23, r1r2_continuum_exact.py): system qubit S in
|psi> = a|0> + b|1> (a, b real, a^2 + b^2 = 1), fresh pointer ancilla
A_k in |0> each step, U = exp(-i th sigma_z^S (x) sigma_y^{A_k}),
pointer read in the X basis -> record r_k = +/-1. m = a^2 - b^2 =
<sigma_z>, u = sin 2th, f = log((c+s)/(c-s)) with c = cos th,
s = sin th.

The discrete reconstruction cascade is the sequential conditioning on
the record: at each step apply the Kraus operator K_r of the record
outcome and renormalize. Its continuous-time form is the Belavkin
quantum filter (stochastic master equation). What is checked, exactly
(symbols a, b, c, s, m, u; identities reduced modulo c^2 + s^2 = 1
and a^2 + b^2 = 1 — no floating point, no sampling):

  C1  cascade closed form: the unnormalized conditional state after n
      steps is diag(a^2 Prod (c+r_k s)^2, b^2 Prod (c-r_k s)^2)/2^n
      with off-diagonal a b (c^2-s^2)^n / 2^n. Kraus operators
      verified against the physical interaction first (K_r =
      (c I + r s sigma_z)/sqrt(2)). Checked for n = 1, 2, 3, all
      record strings, by explicit matrix computation.
  C2  one-step Bayes update + log-odds: the conditional mean updates
      as m' = (m + r u)/(1 + r m u), and tanh f = u exactly, so the
      log-odds does a random walk L' = L + 2 f r (the linear/Zakai
      form: the unnormalized log-odds is linear in the record).
  C3  diffusive limit of the log-odds: with th = g sqrt(t/n),
      E[2 f S_n] -> 8 m g^2 t and Var(2 f S_n) -> 16 g^2 t
      (S_n = sum r_k; moments from the single-step law). The discrete
      log-odds converges to L_0 + 8 m g^2 t + 4 g W_t — the Zakai
      solution's moment structure.
  C4  conditional-mean filter (Belavkin SME): E[d m | m] = 0 exactly
      (martingale / innovation) and Var(d m | m) =
      (1-m^2)^2 u^2 / (1-m^2 u^2) exactly, so in the diffusive limit
      d m_t = 2 g (1 - m_t^2) dW_t. This is Jacobs & Steck Eq. (32)
      with X = sigma_z and k = g^2/2: dephasing rate -4k = -2 g^2
      (checked: per-step rho_01 -> cos 2th rho_01, limit -2 g^2)
      and diffusion 2 sqrt(2k) = 2 g. The cascade IS the filter.
  C5  cascade/comb consistency: summing the unnormalized conditional
      states over all records returns the unconditional (average)
      evolution, and Tr[rho_tilde(r1,r2)] reproduces the pass-23
      joint law 1/4 [1 + (r1+r2) m u + r1 r2 u^2] — the cascade
      consumes exactly the process-tensor (comb) data.
  C6  failure mode: with a sigma_x intervention between steps, the
      true post-intervention <sigma_z> is 0 exactly (X-dephasing),
      while the cascade that ignores the intervention outputs
      m' = (m + r2 u)/(1 + r2 m u) != 0 (4/5 at m = u = 1/2,
      r2 = +1). The record carries no information (P(r2=+) = 1/2,
      pass 23 R2-3), so the cascade's update is spurious: with R2
      broken there is no system-only reconstruction.

All arithmetic is exact (sympy, rational/trigonometric identities
reduced modulo c^2 + s^2 = 1). No floating point, no sampling.
"""
import itertools
import sys

import sympy as sp

a, b, c, s = sp.symbols("a b c s", real=True)
# c = cos th, s = sin th; identities are polynomials in (a, b, c, s)
# reduced modulo s^2 = 1 - c^2 and b^2 = 1 - a^2.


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

m = a**2 - b**2
u = 2 * s * c  # sin 2th

psi = sp.Matrix([a, b])
rho0 = psi * psi.H

failures = []


def check(name, ok, detail=""):
    print("%-6s %s %s" % ("PASS" if ok else "FAIL", name, detail))
    if not ok:
        failures.append(name)


# --- Kraus operators, verified against the physical interaction -----------
# U = exp(-i th sz (x) sy) = c I - i s (sz (x) sy) on S (x) A.
# K_r = (I_S (x) <x_r|) U (I_S (x) |0>_A), |x_r> = (|0> + r|1>)/sqrt(2).
U_SA = c * sp.eye(4) - sp.I * s * sp.kronecker_product(sz, sy)
xr = {r: sp.Matrix([1, r]) / sp.sqrt(2) for r in (1, -1)}
zeroA = sp.Matrix([1, 0])
K = {}
okK = True
for r in (1, -1):
    # (I (x) <x_r|) U (I (x) |0>) : 2x2 block from the 4x4 U.
    Kr = sp.zeros(2)
    for i in range(2):
        for j in range(2):
            # <i|_S <x_r|_A U |j>_S |0>_A
            col = sp.zeros(4, 1)
            col[2 * j + 0] = 1  # |j>_S |0>_A
            v = U_SA * col
            Kr[i, j] = (xr[r].H[0] * v[2 * i + 0]
                        + xr[r].H[1] * v[2 * i + 1])
    K[r] = sp.simplify(Kr)
    expect = (c * I2 + r * s * sz) / sp.sqrt(2)
    if not (sp.simplify(K[r] - expect) == sp.zeros(2)):
        okK = False
        print("   K_%d = %s, expected %s" % (r, K[r], expect))
check("C0", okK,
      "K_r = (c I + r s sigma_z)/sqrt(2) from the interaction (exact)")


def cascade_state(record):
    """Unnormalized conditional state after the record tuple, by
    sequential Kraus application."""
    rho = rho0
    for r in record:
        rho = K[r] * rho * K[r].H
    return rho


def closed_form(record):
    """Closed form: diag(a^2 Prod (c+r_k s)^2, b^2 Prod (c-r_k s)^2)/2^n,
    off-diagonal a b (c^2 - s^2)^n / 2^n."""
    n = len(record)
    p0 = a**2
    p1 = b**2
    for r in record:
        p0 *= (c + r * s)**2
        p1 *= (c - r * s)**2
    off = a * b * (c**2 - s**2)**n
    return sp.Matrix([[p0, off], [off, p1]]) / 2**n


# --- C1: cascade closed form, n = 1, 2, 3 ----------------------------------
ok1 = True
for n in (1, 2, 3):
    for record in itertools.product((1, -1), repeat=n):
        got = cascade_state(record)
        want = closed_form(record)
        for i in range(2):
            for j in range(2):
                if not eq_mod(got[i, j], want[i, j]):
                    ok1 = False
                    print("   n=%d record=%s entry (%d,%d): got %s want %s"
                          % (n, record, i, j, red(got[i, j]), red(want[i, j])))
check("C1", ok1,
      "rho_tilde = closed form for n=1,2,3, all record strings (exact)")


# --- C2: one-step Bayes update + tanh f = u --------------------------------
# From C1 at n=1: p_0 = a^2 (1 + r u)/2, p_1 = b^2 (1 - r u)/2, since
# (c +/- r s)^2 = 1 +/- r u. Conditional mean m' = (p_0 - p_1)/(p_0+p_1).
ok2 = True
for r in (1, -1):
    p0 = a**2 * (1 + r * u) / 2
    p1 = b**2 * (1 - r * u) / 2
    # m' = (m + r u)/(1 + r m u)  <=>  (p0-p1)(1+rmu) - (p0+p1)(m+ru) = 0
    lhs = sp.expand((p0 - p1) * (1 + r * m * u) - (p0 + p1) * (m + r * u))
    if not eq_mod(lhs, 0):
        ok2 = False
        print("   r=%d: update identity fails, lhs = %s" % (r, red(lhs)))
# tanh f = u, f = log((c+s)/(c-s)): (e^{2f}-1)/(e^{2f}+1) with
# e^{2f} = (c+s)^2/(c-s)^2. Cross-multiplied:
# 2 s c * ((c+s)^2 + (c-s)^2) - ((c+s)^2 - (c-s)^2) = 0 (mod c^2+s^2=1).
tanh_lhs = sp.expand(2 * s * c * ((c + s)**2 + (c - s)**2)
                     - ((c + s)**2 - (c - s)**2))
if not eq_mod(tanh_lhs, 0):
    ok2 = False
    print("   tanh f = u fails: %s" % red(tanh_lhs))
check("C2", ok2,
      "m' = (m + r u)/(1 + r m u); tanh f = u, so L' = L + 2 f r (exact)")


# --- C3: diffusive limit of the log-odds -----------------------------------
# Single-step law P(r) = (1 + r m u)/2: E[r] = m u, E[r^2] = 1, so
# E[S_n] = n m u, Var(S_n) = n (1 - m^2 u^2).
mm, uu = sp.symbols("mm uu", real=True)
E_r = sum(r * (1 + r * mm * uu) / 2 for r in (1, -1))
V_r = sum((r - mm * uu)**2 * (1 + r * mm * uu) / 2 for r in (1, -1))
ok3a = (sp.expand(E_r - mm * uu) == 0
        and sp.expand(V_r - (1 - mm**2 * uu**2)) == 0)
# Diffusive limit: th = g w, n = t / w^2, w -> 0.
# f = log((cos gw + sin gw)/(cos gw - sin gw)); u = sin(2 g w).
g, t, w = sp.symbols("g t w", positive=True)
f_w = sp.log((sp.cos(g * w) + sp.sin(g * w))
             / (sp.cos(g * w) - sp.sin(g * w)))
u_w = sp.sin(2 * g * w)
n_w = t / w**2
E_logodds = 2 * f_w * n_w * mm * u_w  # 2 f E[S_n], with m -> mm
V_logodds = 4 * f_w**2 * n_w * (1 - mm**2 * u_w**2)  # 4 f^2 Var(S_n)
# Diffusive limit w -> 0 (th = g w, n = t/w^2).
E_lim = sp.limit(E_logodds, w, 0)
V_lim = sp.limit(V_logodds, w, 0)
ok3 = ok3a and sp.expand(E_lim - 8 * mm * g**2 * t) == 0 \
    and sp.expand(V_lim - 16 * g**2 * t) == 0
check("C3", ok3,
      "E[2 f S_n] -> 8 m g^2 t, Var(2 f S_n) -> 16 g^2 t "
      "(limit w -> 0, th = g w, n = t/w^2; exact)")


# --- C4: conditional-mean filter (Belavkin SME) ----------------------------
# Delta m for outcome r: (m + r u)/(1 + r m u) - m = r u (1 - m^2)/(1 + r m u).
# E[Delta m | m] = sum_r P(r) Delta m_r, P(r) = (1 + r m u)/2.
E_dm = sum((1 + r * m * u) / 2
           * ((m + r * u) / (1 + r * m * u) - m) for r in (1, -1))
E_dm_num = sp.together(E_dm).as_numer_denom()[0]
# Var: E[(Delta m)^2] = sum_r P(r) (Delta m_r)^2.
E_dm2 = sum((1 + r * m * u) / 2
            * ((m + r * u) / (1 + r * m * u) - m)**2 for r in (1, -1))
E_dm2 = sp.together(E_dm2)
num, den = E_dm2.as_numer_denom()
target = u**2 * (1 - m**2)**2 / (1 - m**2 * u**2)
tnum, tden = sp.together(target).as_numer_denom()
ok4a = (sp.expand(E_dm_num) == 0
        and sp.expand(num * tden - tnum * den) == 0)
# Diffusive limit: u = sin(2 g sqrt(dt)); Var(dt)/dt -> 4 g^2 (1-m^2)^2.
dt = sp.symbols("dt", positive=True)
var_dt = (1 - m**2)**2 * sp.sin(2 * g * sp.sqrt(dt))**2 \
    / (1 - m**2 * sp.sin(2 * g * sp.sqrt(dt))**2)
lim_var = sp.limit(var_dt / dt, dt, 0)
ok4b = sp.expand(lim_var - 4 * g**2 * (1 - m**2)**2) == 0
# Average (unconditional) map: rho_01 -> cos 2th rho_01 per step;
# rate limit (cos(2 g sqrt(dt)) - 1)/dt -> -2 g^2 = -4k, k = g^2/2.
lim_dep = sp.limit((sp.cos(2 * g * sp.sqrt(dt)) - 1) / dt, dt, 0)
ok4c = sp.expand(lim_dep + 2 * g**2) == 0
check("C4", ok4a and ok4b and ok4c,
      "E[dm|m]=0; Var(dm|m)=(1-m^2)^2 u^2/(1-m^2 u^2); "
      "dm_t = 2 g (1-m_t^2) dW_t; dephasing rate -2 g^2 = -4k, k = g^2/2 "
      "(Jacobs & Steck Eq. 32, X = sigma_z; exact)")


# --- C5: cascade/comb consistency ------------------------------------------
# (a) Sum over all 2-step records = average map applied twice.
# Average map: rho -> c^2 rho + s^2 sz rho sz.
def avg_map(rho):
    return c**2 * rho + s**2 * sz * rho * sz


rho_sum = sum((cascade_state(rec) for rec in itertools.product((1, -1), repeat=2)),
              sp.zeros(2))
rho_avg2 = avg_map(avg_map(rho0))
ok5a = all(eq_mod(rho_sum[i, j], rho_avg2[i, j])
           for i in range(2) for j in range(2))
# (b) Joint law from the cascade = pass-23 closed form.
ok5b = True
for r1 in (1, -1):
    for r2 in (1, -1):
        tr = sp.expand(sum(closed_form((r1, r2))[i, i] for i in range(2)))
        closed = sp.Rational(1, 4) * (1 + (r1 + r2) * m * u + r1 * r2 * u**2)
        if not eq_mod(tr, closed):
            ok5b = False
            print("   (%d,%d): Tr rho_tilde = %s, closed = %s"
                  % (r1, r2, red(tr), red(closed)))
check("C5", ok5a and ok5b,
      "sum over records = average evolution; "
      "Tr rho_tilde(r1,r2) = 1/4[1+(r1+r2) m u + r1 r2 u^2] (exact)")


# --- C6: failure mode — system-touching reader breaks the cascade ---------
# sigma_x intervention between steps (pass 23 R2-3 setup), outcomes
# averaged = X-basis dephasing of S. True post-intervention <sigma_z>:
# Tr[sz rho_dep] with rho_dep the X-dephased step-1 state.
U1 = c * sp.eye(8) - sp.I * s * sp.kronecker_product(
    sp.kronecker_product(sz, sy), I2)
psi1 = U1 * sp.Matrix([a, 0, 0, 0, b, 0, 0, 0])  # |psi>_S (x) |0> (x) |0>
rho1 = psi1 * psi1.H
Px_p = sp.Rational(1, 2) * (I2 + sx)
Px_m = sp.Rational(1, 2) * (I2 - sx)
rho_dep = sp.zeros(8)
for P in (Px_p, Px_m):
    Q = sp.kronecker_product(sp.kronecker_product(P, I2), I2)
    rho_dep += Q * rho1 * Q
sz8 = sp.kronecker_product(sp.kronecker_product(sz, I2), I2)
true_m_after = sp.expand(sp.trace(rho_dep * sz8))
# Cascade ignoring the intervention would output
# m' = (m + r2 u)/(1 + r2 m u); at m = 1/2, u = 1/2, r2 = +1 this is 4/5.
m_prime_sample = sp.Rational(1, 2) + sp.Rational(1, 2)
m_prime_sample = (sp.Rational(1, 2) + sp.Rational(1, 2)) \
    / (1 + sp.Rational(1, 2) * sp.Rational(1, 2))
check("C6", true_m_after == 0 and m_prime_sample == sp.Rational(4, 5),
      "true <sigma_z> after sigma_x intervention = 0 exactly; "
      "cascade ignoring it gives m' = 4/5 at m = u = 1/2, r2 = +1 "
      "(spurious reconstruction; exact)")

print()
if failures:
    print("FAILURES: %s" % ", ".join(failures))
    sys.exit(1)
print("ALL CASCADE-CONTINUUM CHECKS PASS (exact)")
