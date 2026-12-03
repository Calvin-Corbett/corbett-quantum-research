"""I57: heaviest object put in a spatial superposition vs lightest object whose gravity was measured, by year.

Data (sources and verification in REPORT.md, I57):
  interference (spatial matter-wave): 1999 C60 720 u; 2011 6,910 u; 2013 10,000 u; 2019 25,000 u; 2026 170,000 u
  gravity source mass: 1798 158 kg; 1988 0.7 g; 2021 90 mg; 2026 7.6 mg
Straight-line fits of log10(mass) vs year, extrapolated to where they meet (and to the Planck mass).
THE EXTRAPOLATION IS A GUESS: five and four points, different technologies, no reason for trends to stay linear.
Phonon 'cat' states (Bild 2023, 16 ug, displacement 2e-18 m) are a different kind of superposition and are
shown as a separate marker, not fitted.
"""
import math
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from const import amu, m_planck

sup = np.array([[1999, 720], [2011, 6910], [2013, 10000], [2019, 25000], [2026, 170000]], float)
sup[:, 1] *= amu
src = np.array([[1798, 158.0], [1988, 0.7e-3], [2021, 90e-6], [2026, 7.6e-6]])

def fit(d):
    p = np.polyfit(d[:, 0], np.log10(d[:, 1]), 1)
    return p

ps = fit(sup)
pg_all = fit(src)
pg_mod = fit(src[1:])          # 1988 onward only (control: does the old Cavendish point drive the fit?)
print(f"interference trend: {ps[0]:+.3f} decades/yr  (x10 every {1 / ps[0]:.1f} yr)")
for name, pg in [("source trend, all points incl. 1798", pg_all), ("source trend, 1988-2026 only", pg_mod)]:
    yr = (pg[1] - ps[1]) / (ps[0] - pg[0])
    m = 10 ** np.polyval(ps, yr)
    print(f"{name}: {pg[0]:+.4f} decades/yr; lines meet ~{yr:.0f} at ~{m:.1e} kg")
yr_p = (math.log10(m_planck) - ps[1]) / ps[0]
print(f"interference trend reaches the Planck mass (2.2e-8 kg) around {yr_p:.0f}")
print("GUESS, not a forecast: the fits rest on 4-5 points each.")

fig, ax = plt.subplots(figsize=(7, 4.5))
yrs = np.linspace(1790, 2200, 400)
ax.semilogy(sup[:, 0], sup[:, 1], "o", color="#1f77b4", label="heaviest spatial interference")
ax.semilogy(src[:, 0], src[:, 1], "s", color="#d62728", label="lightest measured gravity source")
ax.semilogy(yrs, 10 ** np.polyval(ps, yrs), "--", color="#1f77b4", lw=1)
ax.semilogy(yrs, 10 ** np.polyval(pg_mod, yrs), "--", color="#d62728", lw=1, label="straight-line guess (1988+)")
ax.semilogy([2023], [16.2e-9], "^", color="gray", label="phonon cat, 16 ug (different kind)")
ax.axhline(m_planck, color="k", lw=0.8)
ax.text(1800, m_planck * 2, "Planck mass 22 ug")
ax.set_xlim(1790, 2200); ax.set_ylim(1e-26, 1e4)
ax.set_xlabel("year"); ax.set_ylabel("mass (kg)")
ax.set_title("Quantum side vs gravity side (extrapolation is a guess)")
ax.legend(fontsize=8, loc="upper right")
fig.tight_layout()
fig.savefig("../results/i57_chart.png", dpi=130)
print("chart written to results/i57_chart.png")
