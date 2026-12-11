"""Replay dual-isotope orbital data and test the matched-mass-moment control.

Usage: python matched_isotope_gravity_check.py PATH_TO_DRYAD_VERSION_ARCHIVE
Source: https://doi.org/10.5061/dryad.4xgxd25rg (version 453064)
"""

import argparse
import hashlib
import math
import zipfile
from io import BytesIO
from pathlib import Path

import mpmath as mp
import numpy as np


HBAR = 1.054571817e-34
GRAVITATIONAL_CONSTANT = 6.67430e-11
ATOMIC_MASS_UNIT = 1.66053906892e-27
MASS_87 = 86.909180531 * ATOMIC_MASS_UNIT
MASS_85 = 84.911789738 * ATOMIC_MASS_UNIT
DATA_SHA256 = "42c2e2bed98b81133c3d4efe55d490ba86976e0bb57c468f6b4c5a86f4049c73"


def read_orbit_data(path):
    with zipfile.ZipFile(path) as archive:
        inner = archive.read("data_for_aeh0529.zip")
    assert hashlib.sha256(inner).hexdigest() == DATA_SHA256
    names = ["2e-f/pha185.txt", "2e-f/pha187.txt", "2e-f/pha1dif.txt", "2g/vpha1.txt"]
    with zipfile.ZipFile(BytesIO(inner)) as archive:
        return [np.loadtxt(BytesIO(archive.read("data for aeh0529/data for Fig " + name))) for name in names]


def check_orbit_data(path):
    phase_85, phase_87, differential, accelerometer = read_orbit_data(path)
    assert len(phase_85) == len(phase_87) == len(differential) == 3223
    assert len(accelerometer) == 5084
    assert np.max(abs(np.angle(np.exp(1j * (phase_85 - phase_87 - differential))))) < 2e-14
    wrapped = np.count_nonzero(abs(phase_85 - phase_87) > np.pi)
    assert wrapped == 339
    print(f"Verified {len(differential)} recorded pair differences modulo 2pi ({wrapped} wrap corrections).")
    for label, values in [("Rb-85", phase_85), ("Rb-87", phase_87),
                          ("difference", differential), ("accelerometer prediction", accelerometer)]:
        spread = np.std(values, ddof=1)
        concentration = abs(np.exp(1j * values).mean())
        print(f"{label:24s} n={len(values)}; raw SD={spread:.6f} rad; circular concentration={concentration:.6f}")


def smeared_coulomb(separation, smoothing):
    if separation == 0:
        return 1 / (mp.sqrt(mp.pi) * smoothing)
    return mp.erf(separation / (2 * smoothing)) / separation


def density_norm(mass_heavy, mass_light, heavy_gap, light_gap, smoothing, orientation, offset=(0, 0)):
    # Offset is the separation of the midpoints, perpendicular and parallel
    # to the splitting axis. Each density is an isotropic Gaussian.
    transverse, longitudinal = map(mp.mpf, offset)
    centers = ((0, +heavy_gap / 2), (0, -heavy_gap / 2),
               (transverse, longitudinal + light_gap / 2),
               (transverse, longitudinal - light_gap / 2))
    masses = (mass_heavy, -mass_heavy, orientation * mass_light, -orientation * mass_light)
    return mp.fsum(masses[i] * masses[j] * smeared_coulomb(
        mp.sqrt((centers[i][0] - centers[j][0])**2 + (centers[i][1] - centers[j][1])**2), smoothing)
        for i in range(4) for j in range(4))


def check_small_displacements():
    with mp.workdps(50):
        mass_heavy = mp.mpf("86.909180531")
        mass_light = mp.mpf("84.911789738")
        heavy_gap = mp.mpf("0.001")
        light_gap = heavy_gap * mass_heavy / mass_light
        plus = density_norm(mass_heavy, mass_light, heavy_gap, light_gap, 1, 1)
        minus = density_norm(mass_heavy, mass_light, heavy_gap, light_gap, 1, -1)
        leading = mp.mpf(5) / 7168 * (heavy_gap**2 - light_gap**2)**2
        assert abs((minus / plus) / leading - 1) < mp.mpf("0.00001")
        exact_zero = density_norm(mass_heavy, mass_heavy, heavy_gap, heavy_gap, 1, -1)
        assert abs(exact_zero) < mp.mpf("1e-40")
        for offset, factor in [((heavy_gap, 0), mp.mpf(3) / 40), ((0, heavy_gap), mp.mpf(9) / 40)]:
            plus = density_norm(mass_heavy, mass_light, heavy_gap, light_gap, 1, 1, offset)
            minus = density_norm(mass_heavy, mass_light, heavy_gap, light_gap, 1, -1, offset)
            assert abs((minus / plus) / (factor * heavy_gap**2) - 1) < mp.mpf("0.00001")


def check_example_scales():
    pulse_spacing = 0.05
    wavenumber = 4 * math.pi / 780e-9
    heavy_gap = HBAR * wavenumber * pulse_spacing / MASS_87
    light_gap = HBAR * wavenumber * pulse_spacing / MASS_85
    print(f"Equal kicks: max gaps Rb-87={heavy_gap * 1e3:.6f} mm, Rb-85={light_gap * 1e3:.6f} mm")
    nodes, weights = np.polynomial.legendre.leggauss(128)
    with mp.workdps(40):
        def integrate_norm(smoothing, orientation, offset):
            return float(mp.fsum(
                density_norm(mp.mpf(MASS_87), mp.mpf(MASS_85), mp.mpf(heavy_gap) * (node + 1) / 2,
                             mp.mpf(light_gap) * (node + 1) / 2, mp.mpf(smoothing), orientation, offset)
                * weight / 2 for node, weight in zip(nodes, weights)
            ))

        for smoothing, offset in [(1e-7, (0, 0)), (1e-3, (0, 0)), (1e-3, (1e-5, 0)), (1e-2, (0, 0))]:
            plus = integrate_norm(smoothing, 1, offset)
            minus = integrate_norm(smoothing, -1, offset)
            ratio = minus / plus
            exponent = GRAVITATIONAL_CONSTANT * pulse_spacing / HBAR * plus
            print(f"sigma={smoothing:.4g} m, center offset={offset[0]:.3g} m: opposed/aligned={ratio:.6g}, "
                  f"aligned exponent={exponent:.6g}")
        smooth = 1e-2
        observed = integrate_norm(smooth, -1, (0, 0)) / integrate_norm(smooth, 1, (0, 0))
        asymptotic = 15 / 50176 * ((heavy_gap**2 - light_gap**2) / smooth**2)**2
        assert abs(observed / asymptotic - 1) < 0.004


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_archive", type=Path)
    check_orbit_data(parser.parse_args().data_archive)
    check_small_displacements()
    check_example_scales()


if __name__ == "__main__":
    main()
