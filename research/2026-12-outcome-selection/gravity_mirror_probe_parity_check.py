"""Verify the mirror-force parity and ideal nanoparticle benchmark."""

from math import comb, exp, expm1, isclose, pi, sin

from scipy.constants import G, hbar
from scipy.integrate import quad


def oscillator_dark_readout(gap_in_widths, coherence, transmission):
    """Construct the dark-state number populations and propagate number loss."""
    amplitude = gap_in_widths / 4
    dark_probability = 0.0
    joint_parity = 0.0
    poisson_weight = exp(-amplitude**2)
    for input_number in range(70):
        input_parity = (-1) ** input_number
        dark_weight = poisson_weight * (1 - coherence * input_parity) / 2
        dark_probability += dark_weight
        for output_number in range(input_number + 1):
            loss_probability = (
                comb(input_number, output_number)
                * transmission**output_number
                * (1 - transmission) ** (input_number - output_number)
            )
            joint_parity += dark_weight * loss_probability * (-1) ** output_number
        poisson_weight *= amplitude**2 / (input_number + 1)
    return dark_probability, joint_parity


def verify_parity():
    for gap in (0.125, 0.5, 2.0, 4.0, 8.0):
        overlap = exp(-gap**2 / 8)
        for coherence in (0.0, 0.25, 0.9, 1.0):
            for eta in (0.0, 0.25, 0.5, 0.8, 1.0):
                dark, parity = oscillator_dark_readout(gap, coherence, eta)
                assert isclose(dark, (1 - coherence * overlap) / 2, abs_tol=1e-13)
                expected = (overlap**eta - coherence * overlap ** (1 - eta)) / 2
                assert isclose(parity, expected, abs_tol=1e-13)
                if eta <= 0.5:
                    assert parity >= -1e-13
                if coherence == 1 and eta == 1:
                    assert isclose(parity, -dark, abs_tol=1e-13)


def optical_benchmark():
    alpha = 1.4
    transmission = 1 - 0.46
    herald_rate, raw_parity = oscillator_dark_readout(4 * alpha, 1.0, transmission)
    predicted = raw_parity / herald_rate
    measured = -0.016 * pi
    measured_error = 0.004 * pi
    assert abs(predicted - measured) < measured_error
    print(f"Optical parity: modeled {predicted:.3f}, reported {measured:.3f} +/- {measured_error:.3f}")


def exterior_gravity_benchmark():
    source_mass = 1e-14
    probe_mass = 1e-20
    diamond_density = 3515
    center_distance = 2e-6
    width = 0.5e-6
    hold_time = 1.2
    radius = (3 * source_mass / (4 * pi * diamond_density)) ** (1 / 3)
    potential_phase_length = G * source_mass * probe_mass * hold_time / hbar
    gap = 2 * potential_phase_length * width / center_distance**2
    linear_dark = -expm1(-gap**2 / 8) / 2

    # The symmetric cutoff leaves both source spheres outside probe support.
    extent = 4.2
    position_std = width / 2
    assert extent * position_std < center_distance - radius

    def dark_density(z):
        position = z * position_std
        phase_gap = potential_phase_length * (2 * position) / (
            center_distance**2 - position**2
        )
        return exp(-z**2 / 2) * sin(phase_gap / 2) ** 2

    norm = quad(lambda z: exp(-z**2 / 2), -extent, extent)[0]
    integrated_dark = quad(dark_density, -extent, extent, epsabs=1e-22)[0] / norm
    assert isclose(gap, 1.8986758099e-5, rel_tol=1e-8)
    assert isclose(linear_dark, 2.2531061445e-11, rel_tol=1e-8)
    assert isclose(integrated_dark, 2.49109584e-11, rel_tol=1e-8)

    arm_separation = 2 * center_distance
    assert arm_separation > 2 * radius
    dp_rate = G * source_mass**2 / hbar * (6 / (5 * radius) - 1 / arm_separation)
    assert isclose(dp_rate, 70.57804225, rel_tol=1e-8)
    assert 2.0**-22 < 2.87e-7 < 2.0**-21
    print(f"Mirror-source impulse gap: {gap:.3e} probe momentum widths")
    print(f"Ideal dark fraction: {linear_dark:.3e} (linear impulse)")
    print(f"Ideal dark fraction: {integrated_dark:.3e} (exterior phase)")
    print(f"Mean attempts for 22 ideal dark heralds: {22 / linear_dark:.3e}")
    print(f"Source-only DP rate: {dp_rate:.2f}/s, visibility {exp(-dp_rate * hold_time):.3e}")


if __name__ == "__main__":
    verify_parity()
    print("Verified joint parity, visibility limits, and loss in 100 oscillator checks.")
    optical_benchmark()
    exterior_gravity_benchmark()
