"""Check the force-readout bound when gravity and DP noise share a kernel."""

import numpy as np
from scipy.constants import G, c, hbar
from scipy.integrate import quad
from scipy.special import erf, ndtr, ndtri


RNG = np.random.default_rng(643)


def smeared_coulomb(distance, width):
    distance = np.abs(np.asarray(distance, dtype=float))
    diagonal = np.full_like(distance, 1 / (np.sqrt(np.pi) * width))
    return np.divide(erf(distance / (2*width)), distance, out=diagonal, where=distance != 0)


def verify():
    checks = 0
    for num_modes in (2, 4, 9):
        for num_probes in range(1, num_modes + 1):
            for redundant in (False, True):
                coupling = RNG.normal(size=(num_modes, num_probes))
                if redundant:
                    coupling = np.column_stack([coupling, coupling[:, 0] * 2])
                source = RNG.normal(size=num_modes)
                covariance = coupling.T @ coupling
                force = coupling.T @ source
                dispersion = np.linalg.pinv(covariance, hermitian=True)
                projector = coupling @ np.linalg.pinv(coupling)
                signal_norm = force @ dispersion @ force
                assert np.isclose(signal_norm, np.linalg.norm(projector @ source)**2)
                assert signal_norm <= np.linalg.norm(source)**2 + 1e-10
                assert np.allclose(covariance @ dispersion @ force, force)
                checks += 3

    # The local force noise can diverge with probe mass in absolute units
    # while the acceleration noise and its inference ceiling stay fixed.
    mass_scale, width = 1e-12, 1e-6
    expected = hbar * G / (6 * np.sqrt(np.pi) * width**3)
    for multiplier in (0.01, 1, 1e3, 1e6):
        mass = mass_scale * multiplier
        for relative_offset in (0.03, 0.05, 0.07):
            d = width * relative_offset
            rate = G * mass**2 / hbar * (
                smeared_coulomb(0, width) - smeared_coulomb(d, width))
            force_variance = 2 * rate * hbar**2 / d**2
            assert np.isclose(force_variance / mass**2, expected, rtol=0.0005, atol=0)
            checks += 1

    for visibility in (0.8, 0.97, 0.99, 0.999):
        max_success = ndtr(np.sqrt(-np.log(visibility) / 2))
        assert np.isclose(np.exp(-2 * ndtri(max_success)**2), visibility)
        checks += 1

    # Reuse the balanced-pair pulse geometry, including both offset beads.
    bead_mass, arm, peak, time, radius = 1e-14, 5e-5, 5e-6, 1e-3, 5e-4
    assert radius / c < 1e-7 * time
    delta_pulse = 3 * G * (8 * bead_mass * arm * peak) / radius**4
    area = delta_pulse * time * 16/35
    shape_norm = 4900/3003
    fisher = shape_norm * area**2 / (time * expected)
    advantage = erf(np.sqrt(fisher) / (2*np.sqrt(2))) / 2

    def source_rate(u):
        motion = peak * (1 - u*u)**3
        positions = np.array([arm + motion, -arm - motion, arm - motion, -arm + motion])
        weights = bead_mass * np.array([1, 1, -1, -1])
        kernel = smeared_coulomb(positions[:, None] - positions[None, :], width)
        return G / (2 * hbar) * (weights @ kernel @ weights)

    bare_exponent = quad(source_rate, -1, 1, epsabs=1e-8)[0] * time/2
    assert fisher <= 2 * bare_exponent
    assert 1e-9 < advantage < 1e-7
    checks += 3
    print(f"Matched-kernel ceiling at source visibility 0.99: "
          f"{100 * ndtr(np.sqrt(-np.log(0.99) / 2)):.4f}% success.")
    print(f"Source visibility at 99% optimized probe success can be no higher than "
          f"{np.exp(-2 * ndtri(0.99)**2):.6g} with the probe omitted.")
    print(f"Balanced-pair example: local probe advantage <= {advantage:.6e}; "
          f"bare DP exponent = {bare_exponent:.6f}.")
    print(f"{checks} cases passed (kernel projections, diffusion, and calibrated force).")


if __name__ == "__main__":
    verify()
