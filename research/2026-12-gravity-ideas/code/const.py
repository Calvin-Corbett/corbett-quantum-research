"""Shared constants (CODATA 2018 via scipy.constants) and small helpers for the gravity-ideas scripts."""
import math
from scipy import constants as C

G = C.G                  # m^3 kg^-1 s^-2
c = C.c                  # m s^-1
hbar = C.hbar            # J s
h = C.h
k_B = C.k
e = C.e
eps0 = C.epsilon_0
mu0 = C.mu_0
m_e = C.m_e
m_p = C.m_p
amu = C.atomic_mass
GeV = 1e9 * C.e          # J

GM_earth = 3.986004418e14  # m^3 s^-2 (WGS84)
R_earth = 6.371e6        # m, mean radius
GM_sun = 1.32712440018e20
R_sun = 6.957e8
M_sun = GM_sun / G
M_saturn = 5.6834e26     # kg
day = 86400.0
year = 365.25 * day

m_planck = math.sqrt(hbar * c / G)
l_planck = math.sqrt(hbar * G / c**3)
t_planck = l_planck / c
E_planck_GeV = m_planck * c**2 / GeV


def sci(x, p=3):
    return f"{x:.{p}e}"
