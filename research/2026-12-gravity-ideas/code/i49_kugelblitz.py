"""I49: a black hole made of light (kugelblitz).

GR: any energy E inside radius R_s = 2 G E / c^4 forms a horizon. For light confined in a ball of radius R,
the average energy density needed is u = E / (4/3 pi R^3) with E = R c^4 / (2G).
The equivalent RMS electric field (u = eps0 E_rms^2, counting electric + magnetic energy equally) is compared
with the Schwinger critical field E_S = m_e^2 c^3 / (e hbar), above which the vacuum makes electron-positron
pairs copiously. This is a rough necessary-condition check, not the full calculation of
Alvarez-Dominguez et al. (PRL 2024), which the report cites for the real argument.
"""
import math
from const import G, c, hbar, e, m_e, eps0, sci

E_S = m_e**2 * c**3 / (e * hbar)
print(f"Schwinger critical field E_S = {sci(E_S)} V/m")
print(f"{'R (m)':>10s} {'E needed (J)':>14s} {'mass equiv (kg)':>16s} {'u (J/m^3)':>12s} {'E_rms/E_S':>12s}")
for R in (1e-35, 1e-20, 1e-15, 1e-10, 1e-5, 1.0, 1e3, 1e6, 1e9, 1e12):
    E = R * c**4 / (2 * G)
    u = E / (4 / 3 * math.pi * R**3)
    Erms = math.sqrt(u / eps0)
    print(f"{R:10.0e} {E:14.3e} {E / c**2:16.3e} {u:12.3e} {Erms / E_S:12.3e}")
R_eq = math.sqrt(3 * c**4 / (8 * math.pi * G * eps0 * E_S**2))
print(f"\nfield needed equals E_S when R = {sci(R_eq, 2)} m. Below that radius the needed fields exceed the")
print("Schwinger field (pair production expected); above it they are below E_S on average.")
print("So a crude field estimate only threatens kugelblitzes smaller than ~this size; the 2024 PRL's")
print("claim covers a range set by its own dissipation calculation; see report.")
