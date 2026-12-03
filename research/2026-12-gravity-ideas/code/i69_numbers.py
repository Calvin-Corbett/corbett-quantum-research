"""I69: tonight's 'magic numbers'. Is there a real relationship, and how likely is a pattern by chance?

Step 1: drop numbers that carry units. 22 micrograms and 9,192,631,770 (Hz, the cesium definition of the
second) change value when the unit changes, so no unit-free law can relate them to the rest.
Step 2: for the dimensionless numbers, list the relationships that are DERIVED (so not coincidences):
  2/3   : maximum of M sqrt(1 - 2GM/Rc^2) (calculus, i47_rate.py)
  9/8   : Buchdahl bound for static fluid balls (GR theorem)
  pi^2  : ratio 4 pi / (4/pi) from i47 (geometry of the formulas)
  1e17  : M_Planck / m_W (power counting, i56)
  4.2e42: e^2/(4 pi eps0 G m_e^2) = (alpha) (M_P/m_e)^2 exactly  -> checked below
  1e120 : rho_vacuum(Planck cutoff) / rho_Lambda(observed), and ~ (M_P / H0-scale) ratios
Step 3: search all pairs of the remaining log-sizes for 'a = b^(p/q)' with small p, q, and estimate by Monte
Carlo how often random numbers spread over the same range produce at least as many hits.
"""
import itertools
import math
import numpy as np
from const import G, c, hbar, e, eps0, m_e, m_planck

alpha = e**2 / (4 * math.pi * eps0 * hbar * c)
ratio = e**2 / (4 * math.pi * eps0 * G * m_e**2)
print(f"check: e^2/(4pi eps0 G m_e^2) = {ratio:.4e};  alpha (M_P/m_e)^2 = {alpha * (m_planck / m_e)**2:.4e}  (identity)")

nums = {"2/3": 2 / 3, "9/8": 9 / 8, "pi^2": math.pi**2, "1e17": 1e17, "4.2e42": 4.17e42, "1e120": 1e120}
logs = {k: math.log10(v) for k, v in nums.items()}


def hits(lv, tol=0.02, maxpq=4):
    """count pairs (a, b) with |log a - (p/q) log b| < tol * |log a| for small integers; only big numbers."""
    big = [x for x in lv if abs(x) > 1]
    n = 0
    found = []
    for a, b in itertools.permutations(range(len(big)), 2):
        for p in range(1, maxpq + 1):
            for q in range(1, maxpq + 1):
                if math.gcd(p, q) != 1 or p == q:
                    continue
                if abs(big[a] - p / q * big[b]) < tol * abs(big[a]):
                    n += 1
                    found.append((a, b, p, q))
    return n, found


names = [k for k in logs if abs(logs[k]) > 1]
lv = [logs[k] for k in names]
n_obs, found = hits(lv)
print(f"\nlarge numbers (log10): {dict(zip(names, [round(x, 2) for x in lv]))}")
print(f"power relations a ~ b^(p/q), p,q <= 4, within 2% in the exponent: {n_obs}")
for a, b, p, q in found:
    print(f"   {names[a]} ~ ({names[b]})^({p}/{q}):  10^{lv[a]:.1f} vs 10^{p / q * lv[b]:.1f}")

rng = np.random.default_rng(0)
trials = 20000
ge = ge1 = 0
for _ in range(trials):
    k = hits(list(rng.uniform(10, 130, size=len(lv))))[0]
    ge += k >= n_obs
    ge1 += k >= 1
print(f"Monte Carlo, {trials} sets of {len(lv)} random exponents uniform in [10, 130]:")
print(f"  P(at least one such relation by chance) = {ge1 / trials:.3f}   (baseline: how cheap a 'hit' is)")
print(f"  P(>= observed {n_obs}) = {ge / trials:.3f}")
print("Small numbers: 2/3, 9/8 and pi^2 are each derived (see docstring). Any two small rationals combine into")
print("others ((2/3)*(9/8) = 3/4, (9/8)/(2/3) = 27/16 ...), so relations among them carry no information.")
print("Known, cited coincidence: Dirac's large numbers (1937): ~1e40 and ~1e80 (~(1e40)^2), and 1e120 ~ (1e40)^3")
print("in some Lambda discussions. Those use the proton-electron ratio (2.3e39), not tonight's 4.2e42.")
