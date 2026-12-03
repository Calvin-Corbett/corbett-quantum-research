"""I67 / I52 / I58: in a BMV-type two-mass experiment, which is faster -- the gravitational entangling phase
or Diosi-Penrose (DP) self-decoherence of each superposition?

Geometry (BMV-type, linear): mass A in superposition at x = -dx/2, +dx/2; mass B at D - dx/2, D + dx/2.
Entangling phase (Newtonian, quantum-superposed sources, standard BMV calculation):
    Phi(t) = (G m^2 t / hbar) * (1/(D - dx) + 1/(D + dx) - 2/D)
DP decoherence rate of one mass's own superposition: Gamma = E_G / hbar, E_G from i58_penrose (uniform sphere),
with the DP smoothing length R0 entering as an effective radius R_eff = max(R, R0) (a common simplification;
the exact smeared-density E_G differs by O(1) factors).

Question: for which R0 does DP decoherence (1/Gamma) outlast the time to reach Phi = 1 rad? A positive BMV result
then requires R0 above that threshold if DP is true. Trillo & Navascues (PRD 111, L121101 (2025)) show DP gravity
itself produces some entanglement below a separation cutoff proportional to R0; this file does NOT include that
DP-generated entanglement, only the competition between the standard phase and DP self-decoherence.
"""
import math
from i58_penrose import EG_closed
from const import G, hbar

m = 1e-14                      # kg (BMV-type microdiamond)
rho = 3500.0
R = (m / (4 / 3 * math.pi * rho)) ** (1 / 3)
dx = 250e-6                    # superposition size
D = 450e-6                     # centre distance (closest approach D - dx = 200 um)
rate = G * m**2 / hbar * (1 / (D - dx) + 1 / (D + dx) - 2 / D)
t_ent = 1 / rate
print(f"m = {m} kg, R = {R:.3e} m, dx = {dx} m, D = {D} m")
print(f"entangling phase rate = {rate:.3e} rad/s -> 1 rad after {t_ent:.2f} s")
print(f"\n{'R0 (m)':>10s} {'R_eff (m)':>10s} {'DP 1/Gamma (s)':>15s} {'(1/Gamma)/t_ent':>16s}")
for R0 in (1e-15, 1e-10, 4e-10, 1e-9, 1e-8, 1e-7, R, 1e-5, 3e-5, 1e-4, 2.5e-4):
    Reff = max(R, R0)
    Gam = EG_closed(m, Reff, dx) / hbar
    print(f"{R0:10.1e} {Reff:10.2e} {1 / Gam:15.3e} {1 / Gam / t_ent:16.3e}")
lo, hi = R, 1.0
for _ in range(200):
    mid = math.sqrt(lo * hi)
    if 1 / (EG_closed(m, mid, dx) / hbar) < t_ent:
        lo = mid
    else:
        hi = mid
print(f"\nDP self-decoherence is slower than the 1-rad entangling time only if R_eff > {hi:.3e} m")
print("(control: with R_eff = R, the ratio must come out < 1, i.e. DP would destroy the superposition first)")
print("Reading: if DP holds with any smoothing length below ~this value, a BMV-type run with these parameters")
print("sees no entanglement. A positive result would push R0 above it (or kill DP), independent of the")
print("quantum-vs-classical-mediator argument.")
