"""I45 / I55: process slowdown near mass, as numbers.

Part 1 (I45): GPS budget and optical-clock height resolution, from the weak-field rate formula
           d tau / dt = 1 + Phi/c^2 - v^2/(2c^2).
Part 2 (I45, a different rule): "energy nearby slows processes" read literally as LOCAL ENERGY DENSITY
           instead of gravitational POTENTIAL. The two rules disagree in a known measurement.
Part 3 (I55): fractional slowdown from a person, from Earth, and the averaging time a clock would need.
"""
import math
from const import G, c, GM_earth, R_earth, day, year, sci

print("=== Part 1: GPS ===")
a_gps = 26_561.75e3            # m, GPS semi-major axis (nominal)
grav = GM_earth / c**2 * (1 / R_earth - 1 / a_gps) * day
v = math.sqrt(GM_earth / a_gps)
vel = -v**2 / (2 * c**2) * day
print(f"gravitational term: +{grav * 1e6:.2f} us/day   (prompt: +45)")
print(f"velocity term:      {vel * 1e6:.2f} us/day   (prompt: -7)")
print(f"net:                {(grav + vel) * 1e6:.2f} us/day  (standard quoted value ~ +38.6; Ashby 2003)")

g0 = GM_earth / R_earth**2
print(f"\noptical clock: fractional shift per metre of height = g/c^2 = {sci(g0 / c**2)} /m")
print(f"  a 1e-18 clock resolves {1e-18 / (g0 / c**2) * 100:.2f} cm of height")

print("\n=== Part 2: potential rule vs local-energy-density rule ===")
print("GR (weak field): rate = 1 + Phi/c^2. Depends on the potential, which is nonzero in empty space near mass.")
print("Alternative literal rule: rate = 1 - kappa * u_local (u = energy density AT the clock).")
print("Test: Bothwell et al. 2022 compared parts of one atomic sample separated by ~1 mm vertically.")
print("Both parts sit in the same vacuum chamber with the same local energy density (the atoms themselves).")
dz = 1e-3
print(f"  GR prediction for 1 mm: {sci(g0 / c**2 * dz)} (the measured gradient agreed with GR)")
print("  local-density rule prediction: 0 (same density at both heights) -> KILLED by that measurement.")
print("  Same for GPS: satellites sit in near-vacuum, yet their clocks run fast relative to ground by the")
print("  POTENTIAL difference; a density rule cannot give +45 us/day with the right altitude dependence.")

print("\n=== Part 3 (I55): how much a person slows nearby processes ===")
m_person, r = 80.0, 1.0
person = G * m_person / (r * c**2)
earth = GM_earth / (R_earth * c**2)
print(f"80 kg person at 1 m:  Phi/c^2 = {sci(person)}   (conversation: 6e-26)")
print(f"Earth's surface:      Phi/c^2 = {sci(earth)}   (conversation: 7e-10)")
clock = 1e-19   # Lu+ references, Nature 658, 60 (2026): accuracy near 1e-19
print(f"clocks at ~{clock:.0e}: short by a factor {sci(clock / person, 2)}   (conversation used 1e-18 clocks -> ~1e7)")
print("\nCaution: a clock measures a DIFFERENCE of potential (two clocks, or one clock with and without the")
print("person). Required averaging time if the clock instability is sigma_1/sqrt(tau):")
for s1 in (4.8e-16, 1e-16, 9.7e-18, 1e-18):
    tau = (s1 / person) ** 2
    print(f"  sigma_1 = {s1:.1e} /sqrt(Hz): tau = {sci(tau, 2)} s = {sci(tau / year, 2)} years")
print("(4.8e-16: Lu+ 2026; 9.7e-18: Zheng et al. 2022 multiplexed Sr; 1e-16, 1e-18 for scale.)")
