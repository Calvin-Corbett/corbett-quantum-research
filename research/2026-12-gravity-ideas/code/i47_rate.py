"""I47: the gas pedal (Margolus-Levitin) and the brake (gravitational redshift).

Recomputes every number from the 2 Dec 2026 conversation, then checks whether the
"rate peak at r_s/R = 2/3" survives when the redshift is done with general relativity
instead of one surface factor applied to the whole mass.

Three ways to count the operations per second of a ball of radius R, seen from far away:
  (a) conversation:  2 M c^2/(pi hbar) * sqrt(1 - r_s/R)        (all energy redshifted by the SURFACE factor)
  (b) Killing energy: 2 M c^2/(pi hbar)                         (M = the mass seen from outside already
                                                                  includes gravitational redshift/binding)
  (c) redshifted rest energy of a uniform-density star (interior Schwarzschild solution):
        (2/(pi hbar)) * integral rho c^2 N(r) dV_proper
      i.e. Margolus-Levitin applied locally to each piece, each piece's rate slowed by its own lapse N(r).
(b) and (c) are standard GR bookkeeping (Tolman 1930); only their use here as an operations count is new to
this file, and that use is Lloyd's (2000) in spirit.
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.optimize import minimize_scalar
from const import G, c, hbar, M_saturn, m_planck, sci

print("=== Gas pedal: Margolus-Levitin, 2E/(pi hbar) ===")
ml_per_kg = 2 * c**2 / (math.pi * hbar)
print(f"max ops/s per kg of energy (E = mc^2): {sci(ml_per_kg)}   (conversation: 5.4e50)")

print("\n=== (a) Conversation's rate M*sqrt(1 - 2GM/(R c^2)) at fixed R ===")
print("d/dM [M sqrt(1-aM)] = 0  ->  aM = 2/3, i.e. r_s/R = 2/3 (analytic)")
R = 1.0
M_peak = R * c**2 / (3 * G)
rate_peak = ml_per_kg * M_peak * math.sqrt(1 - 2 / 3)
print(f"R = 1 m: M_peak = R c^2/(3G) = {sci(M_peak)} kg = {M_peak / M_saturn:.3f} Saturn masses")
print(f"         ops/s at peak = {sci(rate_peak)}   (conversation: ~1e77)")
a = 2 * G / (R * c**2)
res = minimize_scalar(lambda M: -M * math.sqrt(max(1 - a * M, 0)), bounds=(0, 1 / a), method="bounded",
                      options={"xatol": 1e10})
print(f"         numeric argmax r_s/R = {a * res.x:.6f}  (control: must be 0.666667)")

print("\n=== Lloyd comparison: ops/s x light-crossing time of r_s, vs Bekenstein-Hawking entropy ===")
# ops/s = 2Mc^2/(pi hbar); t = r_s/c = 2GM/c^3  ->  N = 4 G M^2/(pi hbar c) = (4/pi)(M/m_P)^2
N_coef = 4 / math.pi
S_coef = 4 * math.pi
print(f"N_ops = (4/pi) (M/m_P)^2 = {N_coef:.4f} (M/m_P)^2   (conversation: ~1.3)")
print(f"S_BH/k = 4 pi (M/m_P)^2 = {S_coef:.4f} (M/m_P)^2")
print(f"ratio S/N = pi^2 = {S_coef / N_coef:.4f}  -> the 'factor of about 10' is exactly pi^2, a product of the")
print("   pi in Margolus-Levitin and the 4 pi in the horizon area; it carries no extra physics.")
Msun = 1.989e30
print(f"check with one solar mass: N = {sci(N_coef * (Msun / m_planck)**2)}, S/k = {sci(S_coef * (Msun / m_planck)**2)}")

print("\n=== Buchdahl vs the 2/3 peak ===")
print("Buchdahl (1959): static fluid ball needs R >= (9/8) r_s, i.e. r_s/R <= 8/9 = 0.8889.")
print("The 2/3 peak is inside the allowed range (R = 1.5 r_s), so Buchdahl does not forbid it.")


def integrand(x, s):
    """Uniform-density interior Schwarzschild. x = r/R, s = r_s/R. N(x) * dV_proper/(R^3 dx)."""
    A = math.sqrt(1 - s)
    B = math.sqrt(1 - s * x * x)
    N = 1.5 * A - 0.5 * B
    return N * 4 * math.pi * x * x / B


def redshifted_rest_energy_fraction(s):
    """integral rho N dV_proper / M  for uniform rho (rho = 3M/(4 pi R^3), M defined with coordinate volume)."""
    val, _ = quad(integrand, 0, 1, args=(s,))
    return val * 3 / (4 * math.pi)


print("\n=== (c) GR version: each piece slowed by its own lapse N(r), uniform-density star ===")
print(" r_s/R   surface lapse   central lapse   (c) fraction of Mc^2 rate   (a) fraction")
for s in [0.001, 0.1, 0.3, 0.5, 2 / 3, 0.8, 0.85, 0.88, 8 / 9 - 1e-9]:
    N0 = 1.5 * math.sqrt(1 - s) - 0.5
    print(f" {s:6.4f}  {math.sqrt(1 - s):12.4f}  {N0:13.4f}  {redshifted_rest_energy_fraction(s):24.4f}"
          f"  {math.sqrt(1 - s):12.4f}")
print("control: at r_s/R -> 0 the (c) fraction must -> 1 (no gravity, no slowdown).")
sc = np.linspace(1e-4, 8 / 9 - 1e-9, 4001)
fc = np.array([s * redshifted_rest_energy_fraction(s) for s in sc])
i = int(np.argmax(fc))
print(f"(c) rate at fixed R (proportional to s * fraction) peaks at r_s/R = {sc[i]:.4f} (grid step "
      f"{sc[1] - sc[0]:.5f}); value at the Buchdahl edge = {fc[-1] / fc[i]:.4f} of the peak")
fa = sc * np.sqrt(1 - sc)
print(f"(a) control on the same grid peaks at r_s/R = {sc[int(np.argmax(fa))]:.4f} (must be ~0.6667)")
print("(b) Killing energy: rate = 2Mc^2/(pi hbar) grows with M all the way to the Buchdahl limit; no peak.")
