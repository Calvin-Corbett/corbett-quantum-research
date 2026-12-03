"""I56, I57, I62: the scales where gravity hides.

I56: power counting. Fermi's constant has units GeV^-2; its inverse square root marks where the weak
     interaction's new physics (W, Z) sits. Newton's constant in the same units marks the Planck energy.
I57: Planck mass, and the 'quantum size = black-hole size' crossing.
I62: electric vs gravitational force between two electrons (and proton-electron for reference).
"""
import math
from const import G, c, hbar, GeV, e, eps0, m_e, m_p, amu, m_planck, sci

print("=== I56: power counting ===")
G_F = 1.1663788e-5            # GeV^-2 (PDG)
v = 1 / math.sqrt(math.sqrt(2) * G_F)
E_P = m_planck * c**2 / GeV
G_N = 1 / E_P**2              # natural units: G = 1/M_P^2
print(f"G_F = {G_F:.4e} GeV^-2  ->  1/sqrt(G_F) = {1 / math.sqrt(G_F):.1f} GeV; Higgs vev v = {v:.1f} GeV")
print(f"G_N = {G_N:.3e} GeV^-2  ->  1/sqrt(G_N) = Planck energy = {E_P:.4e} GeV")
for name, scale in [("1/sqrt(G_F)", 1 / math.sqrt(G_F)), ("v", v), ("m_W = 80.37 GeV", 80.37)]:
    print(f"  Planck / {name:16s} = {sci(E_P / scale, 2)}  (10^{math.log10(E_P / scale):.1f})")
print(f"reduced Planck energy sqrt(hbar c^5/(8 pi G)) = {E_P / math.sqrt(8 * math.pi):.3e} GeV")

print("\n=== I57: Planck mass and the Compton = Schwarzschild crossing ===")
print(f"sqrt(hbar c/G) = {m_planck:.4e} kg = {m_planck * 1e9:.2f} micrograms")
m_cross = math.sqrt(hbar * c / (2 * G))   # hbar/(mc) = 2Gm/c^2
print(f"hbar/(mc) = 2Gm/c^2 at m = sqrt(hbar c/2G) = {m_cross * 1e9:.2f} micrograms (factor-of-2 version)")
for label, sup, src in [("conversation's figures (Fein 2019; Westphal 2021)", 25_000 * amu, 90e-6),
                         ("current records (Pedalino 2026; An 2026)", 170_000 * amu, 7.6e-6)]:
    print(label)
    print(f"  heaviest interference {sup:.3e} kg: {math.log10(m_planck / sup):.1f} orders below m_P")
    print(f"  lightest gravity source {src:.1e} kg: {math.log10(src / m_planck):.1f} orders above m_P")
    print(f"  total gap: {math.log10(src / sup):.1f} orders of magnitude")

print("\n=== I62: electric / gravitational force ===")
ee = e**2 / (4 * math.pi * eps0 * G * m_e**2)
pe = e**2 / (4 * math.pi * eps0 * G * m_e * m_p)
print(f"electron-electron: {ee:.3e}   (conversation: ~1e42)")
print(f"proton-electron:   {pe:.3e}   (Dirac's large number ~1e39-1e40)")
