"""I64: why the early universe was 'tidy'. Penrose's number and the CMB.

Penrose: if all ~1e80 baryons of the observable universe were in one black hole, its Bekenstein-Hawking
entropy would be ~1e123 k. The chance of the actual low-entropy start, by phase-space volume, is ~ exp(-1e123),
usually quoted as 1 in 10^(10^123). This script recomputes the 1e123 and compares with the entropy now in the
CMB photons and the number of species argument ('only two ingredients').
"""
import math
from const import G, c, hbar, k_B, m_p, sci

N_b = 1e80
M = N_b * m_p
S_bh = 4 * math.pi * G * M**2 / (hbar * c)
print(f"M = 1e80 m_p = {sci(M, 2)} kg;  S_BH/k = {sci(S_bh, 2)}  (Penrose: ~1e123)")
print(f"log10(S_BH/k) = {math.log10(S_bh):.2f}  -> odds ~ 1 in 10^(10^{math.log10(S_bh / math.log(10)):.1f})")

T_cmb = 2.7255
s_gamma = 4 * math.pi**2 / 45 * (k_B * T_cmb / (hbar * c))**3   # photon entropy density / k
R_obs = 4.4e26
S_cmb = s_gamma * 4 / 3 * math.pi * R_obs**3
print(f"CMB photon entropy in observable universe: S/k ~ {sci(S_cmb, 1)}  (literature ~1e88-1e89)")
print(f"so today's entropy is ~10^{math.log10(S_bh) - math.log10(S_cmb):.0f} times below the black-hole maximum.")

print("\n'Only two ingredients' check: the entropy of an ideal gas depends on how many particles and how")
print("spread out they are, not on how many SPECIES. Mixing a second species adds at most ~ln 2 per particle:")
print(f"  ideal mixing entropy for a 92:8 H:He number mix = {-(0.92*math.log(0.92)+0.08*math.log(0.08)):.3f} k per particle")
print("  versus ~1e9 photons per baryon (~1e9 k per baryon in CMB photons). The species count is a rounding error.")
print("What made the start low-entropy is gravitational smoothness (delta T/T ~ 1e-5), not the ingredient count.")
