"""Check density records, ordered density correlations and a current loop.

Requires NumPy. The current and timing scale are from Knee et al.,
doi:10.1038/ncomms13253. The circular one-micron geometry is illustrative.
"""

import numpy as np


G = 6.67430e-11
C = 299792458.0
ELECTRON_MASS = 9.1093837139e-31
ELEMENTARY_CHARGE = 1.602176634e-19
FLUX_QUBIT_CURRENT = 170e-9


def block_test():
    """A density kernel sees the total source, including cross terms."""
    samples, blocks = 512, 16
    source = np.eye(blocks).repeat(samples // blocks, axis=1)
    differences = np.roll(source, 7, axis=1) - np.roll(source, -7, axis=1)
    spectra = np.fft.rfft(differences, axis=1)[:, 1:] / samples
    # A positive, smoothed kernel for the ring example. The cancellation
    # follows pointwise and applies to any linear smearing and kernel.
    modes = np.arange(1, samples // 2 + 1)
    weighted = spectra * np.exp(-modes ** 2 / 240) / modes
    energies = (weighted @ weighted.conj().T).real
    diagonal = np.trace(energies)
    assert diagonal > 0
    assert abs(energies.sum()) < 1e-14 * diagonal
    return diagonal, energies.sum() - diagonal


def verify_ring_density_correlations():
    """Compare the boost identity with an explicit momentum representation."""
    momenta = np.arange(-30, 31)
    energy = momenta ** 2 / 2
    opposite_boosts = (-3, 3)
    phases = np.exp(1j * 2 * np.pi * np.outer(momenta, np.arange(128)) / 128)
    indices = [np.where(momenta == boost)[0][0] for boost in opposite_boosts]
    assert np.allclose(abs(phases[indices[0]]) ** 2, abs(phases[indices[1]]) ** 2)

    test_times = np.linspace(0, 3, 29)
    count = 0
    for q in range(-9, 10):
        # M_q = exp(-iq theta) lowers momentum by q.
        density_q = (momenta[:, None] == momenta[None, :] - q).astype(float)
        for boost, index in zip(opposite_boosts, indices):
            source = np.eye(len(momenta))[:, index]
            kicked = density_q.T @ source
            for t in test_times:
                moved = np.exp(-1j * energy * t) * kicked
                bra = np.exp(-1j * energy * t) * source
                correlation = np.vdot(bra, density_q @ moved)
                expected = np.exp(-1j * (q ** 2 / 2 + q * boost) * t)
                assert abs(correlation - expected) < 1e-12
                count += 1
    return count


def frame_dragging(radius, z, mass_current):
    """Axial spin precession for a stationary thin circular mass current."""
    return (4 * np.pi * G / C ** 2) * mass_current * radius ** 2 / (radius ** 2 + z ** 2) ** 1.5


def verify_frame_dragging():
    radius = 1e-6
    delta_current = 2 * ELECTRON_MASS * FLUX_QUBIT_CURRENT / ELEMENTARY_CHARGE
    second_radius = 2 * radius
    second_current = -delta_current * (radius / second_radius) ** 2
    assert delta_current * radius ** 2 + second_current * second_radius ** 2 == 0

    # Direct Biot-Savart-type integration of curl h_0 at z = R.
    theta = 2 * np.pi * np.arange(4096) / 4096
    displacement = radius * np.column_stack((-np.cos(theta), -np.sin(theta), np.ones(len(theta))))
    tangent = radius * np.column_stack((-np.sin(theta), np.cos(theta), np.zeros(len(theta))))
    curls = np.cross(tangent, displacement) / np.linalg.norm(displacement, axis=1)[:, None] ** 3
    integrated = (2 * G / C ** 2) * delta_current * 2 * np.pi * curls[:, 2].mean()
    assert abs(integrated / frame_dragging(radius, radius, delta_current) - 1) < 1e-14

    def compensated(z):
        return frame_dragging(radius, z, delta_current) + frame_dragging(second_radius, z, second_current)

    z = 500 * radius
    assert abs(compensated(z) / compensated(2 * z) - 32) < .001
    angular_momentum = 2 * np.pi * radius ** 2 * delta_current
    assert abs(frame_dragging(radius, z, delta_current) / (2 * G * angular_momentum / (C ** 2 * z ** 3)) - 1) < 1e-5

    print(f"Electron mass-current contrast: {delta_current:.7g} kg/s")
    print(f"One-loop center precession contrast: {frame_dragging(radius, 0, delta_current):.7g} rad/s")
    at_radius = frame_dragging(radius, radius, delta_current)
    print(f"One-loop precession contrast at z=R: {at_radius:.7g} rad/s")
    print(f"At z=R for 18 ns: {at_radius * 18e-9:.7g} rad")
    print(f"Ideal spin-1/2 discrimination advantage: {.5 * abs(np.sin(at_radius * 18e-9 / 2)):.7g}")
    print(f"Compensated/uncompensated precession at z=10R: {compensated(10 * radius) / frame_dragging(radius, 10 * radius, delta_current):.6f}")


def main():
    diagonal, cross = block_test()
    print(f"Artificial block contribution: {diagonal:.7g}; omitted cross terms: {cross:.7g}")
    print(f"Verified boosted ordered density correlations: {verify_ring_density_correlations()}")
    verify_frame_dragging()


if __name__ == "__main__":
    main()
