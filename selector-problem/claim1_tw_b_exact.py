"""Exact checks for the (b) fiber-constancy criterion (pass 25).

Claim 1's reverse inclusion fails in the continuum for exactly one
reason, (b) (pass 7, claim1-tw-linearity.md): for the record r = x^2
on one bath oscillator, rdot takes different values at the two
preimages, so no closed velocity guidance law for r exists. This
script proves the general criterion behind that example and checks
its instances exactly.

Lemma (fiber constancy). Let x(t) follow the guidance law
xdot = v(x, t) with v = j/rho, and let r(t) = g(x(t)) for smooth g.
Then rdot = grad(g)(x) . v(x, t). A closed guidance law
rdot = F(r, t) exists iff grad(g).v is constant on each fiber
g^{-1}(r) (all r in range, all t). Proof: (=>) if F exists, rdot at
any two preimages of r both equal F(r, t); (<=) define F(r, t) as
the common fiber value. The lemma is a chain-rule observation; the
script verifies its instances, not the two-line proof.

Checks (all symbolic, sympy exact):
  B0  current formula for psi = E*(1 + q(x) e^{-it}), E = exp(-x^2/2):
      j = -E^2 sin(t) q'(x), hence rdot = -2 x sin(t) q'(x) / D
      with D = (1 + q cos t)^2 + q^2 sin^2 t.
  B1  symmetric psi, q = x^2: rdot(+1, t) == rdot(-1, t) for all t
      (fiber diagnostic D(t) == 0 identically); at t = pi/4 both equal
      2 - 2*sqrt(2). The record x^2 DOES admit a closed law here:
      the obstruction is psi-dependent, not g-dependent.
  B2  pass-7 psi, q = x: rdot(+1, pi/4) = 1 - sqrt(2),
      rdot(-1, pi/4) = 1 + sqrt(2), diagnostic D = 2*sqrt(2) != 0.
      Recomputes pass 7's numbers (-0.4142 vs +2.4142) exactly.
  B3  time-dependence control: pass-7 psi at t = 0 is real, so v == 0
      and D(0) = 0. The diagnostic fires at pi/4 and vanishes at 0:
      it is a genuine time-dependent diagnostic, not vacuous.
  B4  injective record g(x) = x^3: fibers are singletons, so the
      fiber-constancy condition holds vacuously. Verified via the
      factorization x1^3 - x2^3 = (x1 - x2)(x1^2 + x1 x2 + x2^2) with
      the quadratic factor a positive-definite form (zero only at
      x1 = x2 = 0). Exhibited: rdot for g = x^3 at x = 1, t = pi/4
      for the pass-7 psi is 3*(1 - sqrt(2))/2.
  B5  sabotage control: psi_eps with q = x^2 + eps*x. D(eps=0, t) == 0
      identically; D(1, pi/4) = (12 + 2*sqrt(2))/17 != 0; D(eps, 0) = 0.
      The diagnostic tracks the odd asymmetry and vanishes with it.
"""
import sympy as sp

x, t, eps = sp.symbols("x t eps", real=True)
x1, x2 = sp.symbols("x1 x2", real=True)

E = sp.exp(-x**2 / 2)
c, s = sp.cos(t), sp.sin(t)


def rdot_for_q(q):
    """rdot = 2x * v(x,t) for psi = E*(1 + q(x) e^{-it}), g(x) = x^2.

    v = j/rho with j = u v_x - v u_x, rho = u^2 + v^2, where
    u = E(1 + q cos t), v = -E q sin t. Returns (rdot, j, rho).
    """
    u = E * (1 + q * c)
    v = -E * q * s
    j = sp.simplify(u * sp.diff(v, x) - v * sp.diff(u, x))
    rho = sp.simplify(u**2 + v**2)
    return sp.simplify(2 * x * j / rho), j, rho


def check(name, ok, detail=""):
    print(f"{name}: {'PASS' if ok else 'FAIL'}  {detail}")
    return bool(ok)


results = []

# ---- B0: current formula for generic q(x) -------------------------------
qfun = sp.Function("q")(x)
u0 = E * (1 + qfun * c)
v0 = -E * qfun * s
j0 = sp.simplify(u0 * sp.diff(v0, x) - v0 * sp.diff(u0, x))
expect_j0 = -E**2 * s * sp.diff(qfun, x)
b0 = sp.simplify(j0 - expect_j0) == 0
results.append(check("B0", b0, "j = -E^2 sin(t) q'(x) for generic q"))

# ---- B1: symmetric psi, q = x^2 -----------------------------------------
rdot_sym, _, _ = rdot_for_q(x**2)
d_sym = sp.simplify(rdot_sym.subs(x, 1) - rdot_sym.subs(x, -1))
val_sym = sp.simplify(rdot_sym.subs({x: 1, t: sp.pi / 4}))
b1 = (d_sym == 0) and (val_sym == 2 - 2 * sp.sqrt(2))
results.append(check("B1", b1,
                     f"D(t)==0 identically; rdot(+-1, pi/4) = {val_sym}"))

# ---- B2: pass-7 psi, q = x ---------------------------------------------
rdot7, _, _ = rdot_for_q(x)
r7p = sp.simplify(rdot7.subs({x: 1, t: sp.pi / 4}))
r7m = sp.simplify(rdot7.subs({x: -1, t: sp.pi / 4}))
d7 = sp.simplify(r7p - r7m)
b2 = (r7p == 1 - sp.sqrt(2)) and (r7m == 1 + sp.sqrt(2)) \
    and (d7 == -2 * sp.sqrt(2))
results.append(check("B2", b2,
                     f"rdot(+1)={r7p}, rdot(-1)={r7m}, D={d7}"))

# ---- B3: time-dependence control ----------------------------------------
r7_t0_p = sp.simplify(rdot7.subs({x: 1, t: 0}))
r7_t0_m = sp.simplify(rdot7.subs({x: -1, t: 0}))
b3 = (r7_t0_p == 0) and (r7_t0_m == 0)
results.append(check("B3", b3,
                     "pass-7 psi real at t=0: rdot=0 at both preimages"))

# ---- B4: injective record g(x) = x^3 ------------------------------------
# (x1^3 - x2^3) = (x1 - x2)(x1^2 + x1 x2 + x2^2); the quadratic factor
# is (x1 + x2/2)^2 + 3 x2^2/4, zero only at x1 = x2 = 0.
quad = x1**2 + x1 * x2 + x2**2
quad_form = (x1 + x2 / 2)**2 + sp.Rational(3, 4) * x2**2
b4a = sp.expand(quad - quad_form) == 0
# rdot for g = x^3 is 3x^2 * v; v(1, pi/4) = (1 - sqrt(2))/2 from B2.
v7_1 = sp.simplify(r7p / 2)  # rdot = 2x v, x = 1
rdot_cubic = sp.simplify(3 * v7_1)
b4b = rdot_cubic == sp.Rational(3, 2) * (1 - sp.sqrt(2))
b4 = bool(b4a and b4b)
results.append(check("B4", b4,
                     f"x^3 fibers singleton (quad form {quad_form}); "
                     f"rdot_cubic(1, pi/4) = {rdot_cubic}"))

# ---- B5: sabotage control, q = x^2 + eps*x ------------------------------
rdot_eps, _, _ = rdot_for_q(x**2 + eps * x)
d_eps = sp.simplify(rdot_eps.subs(x, 1) - rdot_eps.subs(x, -1))
d_eps_0 = sp.simplify(d_eps.subs(eps, 0))
d_eps_1 = sp.simplify(d_eps.subs({eps: 1, t: sp.pi / 4}))
d_eps_t0 = sp.simplify(d_eps.subs(t, 0))
b5 = (d_eps_0 == 0) and (d_eps_1 == (12 + 2 * sp.sqrt(2)) / 17) \
    and (d_eps_t0 == 0)
results.append(check("B5", b5,
                     f"D(0,t)=0; D(1,pi/4)={d_eps_1}; D(eps,0)=0"))

print()
if all(results):
    print("B0-B5 ALL PASS")
else:
    raise SystemExit("FAILURES PRESENT")
