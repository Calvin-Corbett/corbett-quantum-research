"""Independent verification of the I67 BMV statement (3 December 2026).

Recomputes every number in i67_bmv_dp.py / results/i67_bmv_dp.txt from scratch:
the entangling-phase time, the Diosi-Penrose collapse time, the R0 threshold,
the direct table, the Gaussian-smearing convention cross-check, and the
Trillo & Navascués E_- criterion at the BMV geometry. No repo code is imported;
all formulas are re-derived here. See ../i67_bmv_verification.md for the verdict.
Run: python i67_verification.py  (needs numpy, scipy; CPU, seconds)
"""

import math
import numpy as np
from scipy import constants as C
from scipy import integrate, special

G = C.G
HBAR = C.hbar
print(f"G = {G:.6e}  hbar = {HBAR:.6e}  (CODATA 2018)")

# ---------------------------------------------------------------- geometry
m = 1e-14
rho = 3500.0
R = (m / (4 / 3 * math.pi * rho)) ** (1 / 3)
dx = 250e-6
D = 450e-6
print(f"\nR = {R:.4e} m   dx = {dx:.3e} m   D = {D:.3e} m   closest = {D - dx:.3e} m")

# ---------------------------------------------------------------- (1) entangling phase
# BMV phase: Phi(t) = (G m^2 t / hbar) * (1/(D-dx) + 1/(D+dx) - 2/D)
# (four branch distances D-dx, D, D, D+dx; relative phase of the two pairings)
bracket = 1 / (D - dx) + 1 / (D + dx) - 2 / D
rate = G * m**2 / HBAR * bracket
t_ent = 1 / rate
print(f"\nbracket = {bracket:.4f} 1/m")
print(f"phase rate = {rate:.4e} rad/s  ->  1 rad after t_ent = {t_ent:.3f} s   [repo: 7.96 s]")
# cross-check via Trillo & Navascu\u00e9s Eq.(7) form: phase/2pi = (G m^2 t / 2pi hbar) * bracket
print(f"TN Eq.7 check: phase/2pi per second = {rate / (2 * math.pi):.4e} cycles/s")

# ---------------------------------------------------------------- (4) E_G closed form, my own implementation
# Uniform sphere, mass m, radius R, branches separated by d; lam = d/(2R).
# E_G = (G m^2 / R) * f(lam); f = 2 lam^2 - 3/2 lam^3 + 1/5 lam^5 (lam<=1);
# f = 6/5 - 1/(2 lam) (lam>=1).  (Howl, Penrose & Fuentes 2019, NJP 21, 043047.)
def EG_closed(mass, rad, d):
    lam = d / (2 * rad)
    if lam <= 1:
        f = 2 * lam**2 - 1.5 * lam**3 + 0.2 * lam**5
    else:
        f = 1.2 - 1 / (2 * lam)
    return G * mass**2 / rad * f

# analytic limit checks (m = 1, R = 1, units G m^2 / R)
print("\nE_G closed-form limit checks (m=1, R=1):")
print(f"  lam->0 (d=1e-6): {EG_closed(1, 1, 1e-6) / G:.3e}  (must -> 0)")
print(f"  lam=1 from below (d=1.999999): {EG_closed(1, 1, 1.999999) / G:.6f}")
print(f"  lam=1 from above (d=2.000001): {EG_closed(1, 1, 2.000001) / G:.6f}  (both must be 0.7)")
print(f"  lam->inf (d=1e6): {EG_closed(1, 1, 1e6) / G:.6f}  (must -> 6/5 = 1.2)")

# deterministic quadrature check of the cross term:
# E_G = G m^2 (S_same - S_cross), S_same = <1/|a-b|> = 6/(5R) for a ball,
# S_cross = <1/|a-b'|> with b' in the displaced ball.  Compute S_cross by
# integrating the uniform-sphere potential over ball 1 (2-D Gauss quadrature).
def S_cross_quad(R, d):
    # u(s) = potential kernel of ball 2 at distance s from its centre, / (G m):
    #   (1/R)(3/2 - s^2/(2R^2)) for s<=R ; 1/s for s>=R
    def u(s):
        s = np.asarray(s, dtype=float)
        inside = s <= R
        out = np.empty_like(s)
        out[inside] = (1 / R) * (1.5 - s[inside]**2 / (2 * R**2))
        out[~inside] = 1 / np.maximum(s[~inside], 1e-300)
        return out
    # S = (3/(4 pi R^3)) * 2 pi * int_0^R r^2 dr int_0^pi sin(th) dth u(s(r,th))
    def inner(r):
        th = np.linspace(0, math.pi, 4001)
        s = np.sqrt(r**2 + d**2 - 2 * r * d * np.cos(th))
        return np.trapz(np.sin(th) * u(s), th)
    r = np.linspace(0, R, 2001)
    vals = np.array([inner(ri) for ri in r])
    return (3 / (4 * math.pi * R**3)) * 2 * math.pi * np.trapz(r**2 * vals, r)

print("\nE_G: closed form vs deterministic potential quadrature (m=1, R=1):")
for d in (0.5, 1.0, 1.5, 2.0, 3.0, 5.0):
    closed = EG_closed(1, 1, d) / G
    quad = (6 / 5 - S_cross_quad(1.0, d))  # E_G/G = S_same - S_cross, S_same=6/5
    print(f"  d={d}: closed {closed:.6f}  quad {quad:.6f}  rel diff {abs(closed-quad)/closed:.2e}")

# independent Monte Carlo (different seeds/method from the repo's EG_mc):
# E_G = G m^2 (<1/|a-b|> - <1/|a-b'|>), a,b uniform in ball 1, b' in ball 2.
def EG_mc(mass, rad, d, n=2_000_000, seed=12345):
    rng = np.random.default_rng(seed)
    def ball(k):
        v = rng.normal(size=(k, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        return v * rad * rng.random(k)[:, None] ** (1 / 3)
    a, b = ball(n), ball(n)
    same = np.mean(1 / np.linalg.norm(a - b, axis=1))
    cross = np.mean(1 / np.linalg.norm(a - (b + np.array([d, 0, 0])), axis=1))
    # standard errors
    s_same = np.std(1 / np.linalg.norm(a - b, axis=1), ddof=1) / math.sqrt(n)
    s_cross = np.std(1 / np.linalg.norm(a - (b + np.array([d, 0, 0])), axis=1), ddof=1) / math.sqrt(n)
    return G * mass**2 * (same - cross), G * mass**2 * math.sqrt(s_same**2 + s_cross**2)

print("\nE_G: closed form vs independent Monte Carlo (m=1, R=1, n=2e6, seed=12345):")
for d in (0.5, 1.0, 2.0, 5.0):
    closed = EG_closed(1, 1, d)
    mc, err = EG_mc(1, 1, d)
    print(f"  d={d}: closed {closed / G:.4f}  MC {mc / G:.4f} +- {err / G:.4f}  "
          f"rel diff {abs(closed - mc) / closed * 100:.2f}%  (diff/err = {abs(closed - mc) / err:.2f})")

# ---------------------------------------------------------------- (2) DP collapse time
EG = EG_closed(m, R, dx)
tau = HBAR / EG
print(f"\nE_G (m=1e-14, R={R:.3e}, d=250um) = {EG:.4e} J   (lam = {dx / (2 * R):.1f})")
print(f"DP tau = hbar/E_G = {tau:.4e} s   [repo: 1.162e-02 s]")
print(f"tau / t_ent = {tau / t_ent:.3e}   [repo: 1.460e-03]")
print(f"joint coherence (both masses decohere): tau/2 = {tau / 2:.4e} s; "
      f"suppression at t_ent: exp(-t_ent/(tau/2)) = e^-{t_ent / (tau / 2):.0f}")

# ---------------------------------------------------------------- (3) threshold, independent bisection
def tau_of_Reff(Reff):
    return HBAR / EG_closed(m, Reff, dx)
lo, hi = R, 1.0
for _ in range(200):
    mid = math.sqrt(lo * hi)
    if tau_of_Reff(mid) < t_ent:
        lo = mid
    else:
        hi = mid
print(f"\nthreshold R_eff (tau == t_ent): {hi:.4e} m   [repo: 2.079e-04 m]")
print("direct-table reproduction (repo R0 grid):")
for R0 in (1e-15, 1e-10, 4e-10, 1e-9, 1e-8, 1e-7, R, 1e-5, 3e-5, 1e-4, 2.5e-4):
    Reff = max(R, R0)
    print(f"  R0={R0:9.1e}  tau={tau_of_Reff(Reff):10.3e} s  ratio={tau_of_Reff(Reff) / t_ent:9.3e}")

# ---------------------------------------------------------------- Gaussian-smearing convention
# Exact E_G for Gaussian-smeared point masses (Diosi's convention, sigma = R0):
# E_G = (2 G m^2 / pi) * int_0^inf (1 - sin(k d)/(k d)) exp(-sigma^2 k^2) dk
# (Fourier derivation; d -> inf gives G m^2 / (sqrt(pi) sigma).)
def EG_gauss(mass, sigma, d):
    # exact closed form: E_G = G m^2 (f~(0) - f~(d)), f~(z) = erf(z/2 sigma)/z
    # (Trillo & Navascués Eq. (14)); d -> inf gives G m^2/(sqrt(pi) sigma).
    if d == 0:
        return 0.0
    return G * mass**2 * (1 / (sigma * math.sqrt(math.pi)) - special.erf(d / (2 * sigma)) / d)


# cross-check: closed form vs direct Fourier integral at two points
def EG_gauss_quad(mass, sigma, d):
    def integrand(k):
        kd = k * d
        return (1 - np.sin(kd) / np.where(kd == 0, 1, kd)) * np.exp(-(sigma * k) ** 2)
    val, _ = integrate.quad(integrand, 0, np.inf, limit=300)
    return 2 * G * mass**2 / math.pi * val
for _s in (5e-5, 2e-4):
    _a, _b = EG_gauss(m, _s, dx), EG_gauss_quad(m, _s, dx)
    print(f"Gaussian closed form vs quad (sigma={_s:.0e}): {_a:.4e} vs {_b:.4e}  rel diff {abs(_a - _b) / _a:.2e}")

print("\nGaussian-smearing E_G check (point mass, d=250um):")
for sigma in (1e-4, 2e-4):
    eg = EG_gauss(m, sigma, dx)
    print(f"  sigma={sigma:.0e}: E_G = {eg:.3e} J, tau = {HBAR / eg:.3e} s")
# large-d limit check: E_G -> G m^2 / (sqrt(pi) sigma)
eg_inf = EG_gauss(m, 1e-4, 1.0)
print(f"  d -> inf limit check: E_G = {eg_inf:.3e} vs G m^2/(sqrt(pi) sigma) = "
      f"{G * m**2 / (math.sqrt(math.pi) * 1e-4):.3e}")
# Gaussian-convention threshold
def tau_gauss(sigma):
    return HBAR / EG_gauss(m, sigma, dx)
lo, hi = 1e-5, 1.0
for _ in range(60):
    mid = math.sqrt(lo * hi)
    if tau_gauss(mid) < t_ent:
        lo = mid
    else:
        hi = mid
print(f"Gaussian-convention threshold sigma: {hi:.4e} m  (repo effective-radius convention: 2.079e-04 m)")

# ---------------------------------------------------------------- Trillo & Navascu\u00e9s E_- at the BMV geometry
# TN Eq.(20): E_- = (G m^2 / 2 hbar) * (1/(sqrt(pi) sigma) - f~(L)
#   - (1/sqrt(2)) |f~(d+2L) + f~(d) - 2 f~(L+d)|),  f~(z) = erf(z/2sigma)/z.
# TN coordinates: branches at 0, L and d+L, d+2L; d = inner-branch gap.
# BMV: L = dx = 250 um, d = D - dx = 200 um (inner gap), outer gap 700 um.
def ftilde(z, sigma):
    if z == 0:
        return 1 / (sigma * math.sqrt(math.pi))
    return special.erf(z / (2 * sigma)) / z
def Eminus(sigma, L=dx, d=D - dx):
    return (G * m**2 / (2 * HBAR)) * (
        1 / (math.sqrt(math.pi) * sigma) - ftilde(L, sigma)
        - abs(ftilde(d + 2 * L, sigma) + ftilde(d, sigma) - 2 * ftilde(L + d, sigma)) / math.sqrt(2))
print("\nTN E_- at BMV geometry (E_- < 0 <=> DP entangles; > 0 <=> no DP entanglement):")
for sigma in (1e-10, 1e-7, 1e-5, 1e-4, 1.5e-4, 2e-4, 2.5e-4, 5e-4, 1e-3):
    print(f"  sigma={sigma:9.1e}  E_- = {Eminus(sigma):+.3e} 1/s   d_c = 0.850872 sigma = {0.850872 * sigma:.3e} m")
print("  (BMV inner gap d = 200 um; centre distance D = 450 um)")
# where does E_- change sign?
los, his = 1e-4, 1.0
for _ in range(100):
    mid = math.sqrt(los * his)
    if Eminus(mid) > 0:
        los = mid
    else:
        his = mid
print(f"E_- changes sign at sigma = {his:.4e} m")

# Sperzel rate bound at BMV geometry: Gamma_ent/Gamma_sat <= 0.12 sigma_eff/d
print("\nSperzel rate bound Gamma_ent/Gamma_sat <= 0.12 sigma_eff/d (d = 200 um inner gap):")
for sigma in (5e-10, 1e-7, 1e-4, 2e-4):
    seff = max(R, sigma)
    print(f"  sigma={sigma:9.1e}: bound = {0.12 * seff / (D - dx):.3e}")
print("\nDONE")
