"""I54: two 80 kg people, centres 1 m apart, at rest in empty space. How long until they touch?

Two-body problem reduced to relative motion under G(m1+m2)/d^2.
Exact radial free-fall time from d0 to d (start at rest):
    t(d) = sqrt(d0^3 / (2 G M)) * [ sqrt(x(1-x)) + arccos(sqrt(x)) ],   x = d/d0,  M = m1+m2
(standard result; checked here against direct numerical integration).
Bodies modelled as uniform spheres of water density (crude), and as people facing each other whose
centres are 0.25-0.35 m apart at contact. Gravity outside a sphere is exact; for people it is approximate.
"""
import math
from scipy.integrate import solve_ivp
from const import G

m1 = m2 = 80.0
M = m1 + m2
d0 = 1.0


def t_analytic(d):
    x = d / d0
    return math.sqrt(d0**3 / (2 * G * M)) * (math.sqrt(x * (1 - x)) + math.acos(math.sqrt(x)))


def t_numeric(d):
    ev = lambda t, y: y[0] - d
    ev.terminal = True
    sol = solve_ivp(lambda t, y: [y[1], -G * M / y[0]**2], (0, 1e6), [d0, 0.0], events=ev,
                    rtol=1e-11, atol=1e-14)
    return sol.t_events[0][0]


R_sphere = (3 * 80 / (4 * math.pi * 1000)) ** (1 / 3)
cases = [("point masses to zero separation", 0.0),
         (f"water-density spheres touch (centres {2 * R_sphere:.3f} m)", 2 * R_sphere),
         ("people facing, centres 0.35 m", 0.35),
         ("people facing, centres 0.25 m", 0.25)]
print(f"m1 = m2 = {m1} kg, start at rest, centres {d0} m apart")
for name, d in cases:
    ta = t_analytic(d)
    tn = t_numeric(d) if d > 0 else float("nan")
    print(f"{name:52s} t = {ta:7.0f} s = {ta / 3600:4.2f} h   (numeric control: {tn:7.0f} s)")
v_touch = math.sqrt(2 * G * M * (1 / (2 * R_sphere) - 1 / d0))
print(f"relative speed at sphere contact: {v_touch * 1000:.3f} mm/s")
