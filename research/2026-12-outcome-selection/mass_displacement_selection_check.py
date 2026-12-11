"""Check gravity-noise bounds for reversible displacement and a spin ensemble."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.special import erf


G = 6.67430e-11
PLANCK = 6.62607015e-34
HBAR = PLANCK / (2 * math.pi)
RUBIDIUM_87 = 86.9091805310 * 1.66053906660e-27
MINIMUM_SMEARING = 4.5e-10


def echo_path(acceleration, pulse, coast):
    """Symmetric full-loop trajectory with no delay between reverse pulses."""
    durations = (pulse, coast, pulse, pulse, coast, pulse)
    accelerations = (acceleration, 0., -acceleration, -acceleration, 0., acceleration)
    position, velocity = 0., 0.
    pieces = []
    for dt, a in zip(durations, accelerations):
        pieces.append((dt, position, velocity, a))
        position += velocity * dt + .5 * a * dt ** 2
        velocity += a * dt
    assert abs(position) < 1e-18 and abs(velocity) < 1e-15
    return pieces


def dp_rate(mass, separation, smearing):
    """White Diósi–Penrose rate for a Gaussian-smeared point mass."""
    x = abs(separation) / (2 * smearing)
    scale = G * mass ** 2 / (math.sqrt(math.pi) * HBAR * smearing)
    if x < .01:
        # Use the series where subtracting nearly equal terms loses precision.
        return scale * (x ** 2 / 3 - x ** 4 / 10 + x ** 6 / 42)
    return scale * (1 - math.sqrt(math.pi) * erf(x) / (2 * x))


def rubidium_example():
    # Nominal symmetric path for Fig. 5 of the final published paper,
    # Margalit et al., doi:10.1126/sciadv.abg2879.
    acceleration, pulse, coast = 367., 5.4e-6, 350e-6
    pieces = echo_path(acceleration, pulse, coast)
    duration = sum(dt for dt, *_ in pieces)
    peak = pieces[3][1]
    assert abs(peak - acceleration * pulse * (pulse + coast)) < 1e-18
    exponent = 0.
    for dt, position, velocity, a in pieces:
        integral, _ = quad(
            lambda x: dp_rate(RUBIDIUM_87, position + velocity * x + .5 * a * x ** 2, MINIMUM_SMEARING),
            0., dt, epsabs=1e-30,
        )
        exponent += integral
    saturation = G * RUBIDIUM_87 ** 2 / (math.sqrt(math.pi) * HBAR * MINIMUM_SMEARING)
    assert .9 * saturation * duration < exponent < saturation * duration
    print(f"Rubidium echo: {duration * 1e6:.1f} us, peak separation {peak * 1e6:.6f} um")
    print(f"  integrated one-atom exponent {exponent:.7g}, saturated bound {saturation * duration:.7g}")


def mass_drive_coefficient(density, duration):
    return 4 * math.pi * G * density * duration ** 3 / (9 * HBAR)


def rigid_sphere_dp_energy(mass, radius, delta):
    s = delta / radius
    factor = .5 * s ** 2 - 3 / 16 * s ** 3 + s ** 5 / 160 if s <= 2 else 1.2 - 1 / s
    return G * mass ** 2 / radius * factor


def verify_energy_budget():
    density, duration, energy_per_branch = 2200., 18e-9, PLANCK * 4e9
    coefficient = mass_drive_coefficient(density, duration)
    for radius in np.geomspace(1e-9, .01, 64):
        mass = 4 * math.pi / 3 * density * radius ** 3
        relative_speed = 2 * math.sqrt(2 * energy_per_branch / mass)
        # The triangular trajectory is an upper envelope for a returned echo.
        integral, _ = quad(
            lambda t: rigid_sphere_dp_energy(mass, radius, relative_speed * t) / HBAR,
            0., duration / 2, epsabs=1e-31,
        )
        assert 2 * integral <= coefficient * energy_per_branch * (1 + 1e-10)
    print(f"Sphere echo exponent with h*4 GHz per branch: {coefficient * energy_per_branch:.7g}")
    print(f"  necessary kinetic budget per branch for exponent one: {1 / coefficient:.7g} J")
    print(f"  open displacement bound: {4 * coefficient * energy_per_branch:.7g}")
    print(f"  necessary open-displacement budget for exponent one: {1 / (4 * coefficient):.7g} J")


def second_quantize(matrix, atoms):
    """Two bosonic modes at fixed total atom number."""
    n = np.arange(atoms + 1)
    diagonal = np.diag(matrix[0, 0] * n + matrix[1, 1] * (atoms - n))
    raising = np.diag(np.sqrt((n[1:]) * (atoms - n[:-1])), -1)
    return diagonal + matrix[0, 1] * raising + matrix[1, 0] * raising.T


def commutator(a, b):
    return a @ b - b @ a


def verify_collective_readout():
    rng = np.random.default_rng(20261211)
    for atoms in (1, 2, 3, 6, 16):
        for _ in range(20):
            operators = rng.normal(size=(3, 2, 2)) + 1j * rng.normal(size=(3, 2, 2))
            mu, other, observable = operators + operators.conj().transpose((0, 2, 1))
            left, right, measured = (second_quantize(op, atoms) for op in (mu, other, observable))
            many_body = commutator(left, commutator(right, measured))
            lifted = second_quantize(commutator(mu, commutator(other, observable)), atoms)
            assert np.allclose(many_body, lifted, atol=1e-9)
    atoms = 8
    number = np.diag([1., 0.])
    raising = second_quantize(np.array([[0., 1.], [0., 0.]]), atoms)
    mass_contrast = second_quantize(number, atoms)
    for k in range(1, atoms + 1):
        coherence = np.linalg.matrix_power(raising, k)
        double = commutator(mass_contrast, commutator(mass_contrast, coherence))
        assert np.allclose(double, k ** 2 * coherence)
    print("Verified 100 one-body identities and eight common-noise coherence orders.")


if __name__ == "__main__":
    rubidium_example()
    verify_energy_budget()
    verify_collective_readout()
