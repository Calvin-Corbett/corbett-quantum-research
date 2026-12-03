"""I63: what does fusion confinement say about gravity?

Compares the Sun's core with reactor plasmas: temperature, density, pressure, confinement time, and the
Lawson triple product n T tau_E. Then the one place G really enters: the virial estimate of a star's core
temperature, k T ~ G M m_p mu / R, which ties temperature to G for a self-gravitating ball (Eddington).
Solar values are standard-solar-model figures (cited in the report); reactor values are representative.
"""
import math
from const import G, k_B, m_p, M_sun, R_sun, year, sci

keV = 1.602176634e-16
print("=== Sun's core vs reactors (representative values) ===")
rows = [
    # name, T (K), n (m^-3), tau_E (s), particles per n (n_total = f * n)
    # Sun: n = all particles, rho / (mu m_p) with rho = 1.5e5 kg/m^3, mu = 0.62 -> f = 1
    ("Sun core", 1.57e7, 1.5e5 / (0.62 * m_p), 1e7 * year, 1),
    # reactors: n = ion density, electrons double the particle count -> f = 2
    ("tokamak (JET/ITER class)", 1.5e8, 1e20, 3.0, 2),
    ("laser ICF hot spot (NIF class)", 6e7, 1e31, 1e-10, 2),
]
print(f"{'system':32s} {'T (keV)':>9s} {'n (m^-3)':>10s} {'tau_E (s)':>10s} {'nT tau (keV s m^-3)':>20s} {'pressure (Pa)':>14s}")
for name, T, n, tau, f in rows:
    TkeV = k_B * T / keV
    P = f * n * k_B * T
    print(f"{name:32s} {TkeV:9.2f} {n:10.2e} {tau:10.2e} {n * TkeV * tau:20.2e} {P:14.2e}")
print("Lawson ignition (D-T): n T tau_E >~ 3e21 keV s m^-3. The Sun's 'confinement time' is the photon-diffusion /")
print("Kelvin-Helmholtz scale (~1e7 yr), so it clears any Lawson-type bound by a huge margin while its fusion")
print("power density is tiny (~276 W/m^3 at the centre, standard solar model).")

print("\n=== Where G enters: virial temperature ===")
mu = 0.62
T_vir = G * M_sun * mu * m_p / (k_B * R_sun)
print(f"G M_sun mu m_p / (k R_sun) = {sci(T_vir, 2)} K  (order-of-magnitude core temperature; SSM central T = 1.57e7 K)")
P_scale = G * M_sun**2 / R_sun**4
print(f"G M^2 / R^4 = {sci(P_scale, 2)} Pa  (pressure scale; SSM central pressure ~2.3e16 Pa)")
print("The ratio of reactor confinement pressure to stellar pressure only re-expresses these virial relations;")
print("you can back out G from a star's (M, R, T), but the reactor contributes nothing to that.")
