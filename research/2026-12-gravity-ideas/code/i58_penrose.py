"""I58: Diosi-Penrose collapse time tau = hbar / E_G.

E_G for a uniform sphere of mass m, radius R, superposed at two positions a distance d apart
(standard form, e.g. Howl, Penrose & Fuentes, NJP 21, 043047 (2019); authors differ by factors of 2):
    lambda = d / (2R)
    E_G = (G m^2 / R) * (2 lambda^2 - 3/2 lambda^3 + 1/5 lambda^5)      for lambda <= 1
    E_G = (G m^2 / R) * (6/5 - 1/(2 lambda))                             for lambda >= 1
Control: the closed form is checked against a Monte Carlo evaluation of
    E_G = (G/2) * integral integral [rho1-rho2](x) [rho1-rho2](y) / |x-y|.

Caveat: for molecules the mass sits in nuclei and the DP value depends on a smoothing length R0 that
experiments now constrain (Donadi et al. 2021). Uniform-sphere numbers are the textbook illustration.
"""
import math
import numpy as np
from const import G, hbar, amu, year, sci


def EG_closed(m, R, d):
    lam = d / (2 * R)
    f = 2 * lam**2 - 1.5 * lam**3 + 0.2 * lam**5 if lam <= 1 else 1.2 - 1 / (2 * lam)
    return G * m**2 / R * f


def EG_mc(m, R, d, n=1_000_000, seed=1):
    rng = np.random.default_rng(seed)

    def ball(k):
        v = rng.normal(size=(k, 3))
        v /= np.linalg.norm(v, axis=1)[:, None]
        return v * R * rng.random(k)[:, None] ** (1 / 3)
    a, b = ball(n), ball(n)
    same = np.mean(1 / np.linalg.norm(a - b, axis=1))
    cross = np.mean(1 / np.linalg.norm(a - (b + np.array([d, 0, 0])), axis=1))
    return G * m**2 * (same - cross)


if __name__ == "__main__":
    print("Control: closed form vs Monte Carlo (m = 1 kg, R = 1 m), units of G m^2/R")
    for d in (0.5, 1.0, 2.0, 5.0):
        print(f"  d = {d}: closed {EG_closed(1, 1, d) / G:.4f}   MC {EG_mc(1, 1, d) / G:.4f}")

    print("\nCollapse times tau = hbar / E_G (uniform-sphere illustration):")
    print(f"{'case':56s} {'mass kg':>9s} {'R m':>9s} {'d m':>9s}  tau")
    rad = lambda m, rho: (m / (4 / 3 * math.pi * rho)) ** (1 / 3)
    cases = [
        ("~25,000 amu molecule, R~2 nm, d~266 nm", 25_000 * amu, 2e-9, 266e-9),
        ("172 kDa Na cluster (Pedalino 2026), R~4 nm, d~133 nm", 172_000 * amu, 4e-9, 133e-9),
        ("BMV-type microdiamond 1e-14 kg, d = 250 um", 1e-14, rad(1e-14, 3500), 250e-6),
        ("silica sphere 1e-17 kg, d = 2R", 1e-17, rad(1e-17, 2200), None),
        ("silica sphere 1e-15 kg, d = 2R", 1e-15, rad(1e-15, 2200), None),
        ("silica sphere 1e-12 kg, d = 2R", 1e-12, rad(1e-12, 2200), None),
        ("16 ug phonon cat (Bild 2023), displacement 2.1e-18 m", 16.2e-9, rad(16.2e-9, 3980), 2.1e-18),
    ]
    for name, m, R, d in cases:
        d = 2 * R if d is None else d
        tau = hbar / EG_closed(m, R, d)
        extra = f" ({sci(tau / year, 1)} yr)" if tau > year else ""
        print(f"{name:56s} {m:9.2e} {R:9.2e} {d:9.2e}  {sci(tau, 2)} s{extra}")
