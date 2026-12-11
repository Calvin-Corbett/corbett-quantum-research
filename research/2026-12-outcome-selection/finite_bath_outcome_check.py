"""Check finite-radius echoes and power-law gravitational clock tails."""

from math import pi

import numpy as np
from scipy.integrate import quad_vec, solve_ivp
from scipy.linalg import expm, norm
from scipy.special import roots_legendre


X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
ID = np.eye(2, dtype=complex)


def operator_at(size, factors):
    a = np.array([[1]], dtype=complex)
    for site in range(size):
        a = np.kron(a, factors.get(site, ID))
    return a


def verify_local_cocycle():
    size = 4
    dim = 2**size
    hamiltonian = sum(0.9 * operator_at(size, {j: X, j+1: X})
                      for j in range(size-1))
    hamiltonian += sum(0.7 * operator_at(size, {j: Z}) for j in range(size))
    perturbation = 0.52 * operator_at(size, {0: X}) + 0.78 * operator_at(size, {0: Z})
    spectrum, eigenbasis = np.linalg.eigh(hamiltonian)
    rotated = eigenbasis.conj().T @ perturbation @ eigenbasis
    differences = spectrum[:, None] - spectrum[None, :]
    rng = np.random.default_rng(412)
    witness = rng.normal(size=dim) + 1j * rng.normal(size=dim)
    witness /= np.linalg.norm(witness)
    checks = 0
    for t in (0.1, 0.5, 1.2):
        exact = expm(-1j*(hamiltonian + perturbation)*t) @ expm(1j*hamiltonian*t)

        def generator(s):
            return eigenbasis @ (np.exp(-1j*(t-s)*differences) * rotated) @ eigenbasis.conj().T

        for region in (1, 2, 3, 4):
            inside = 2**region
            outside = dim // inside

            def projected(s):
                local = np.trace(generator(s).reshape(inside, outside, inside, outside),
                                 axis1=1, axis2=3) / outside
                return np.kron(local, np.eye(outside))

            def ode(s, flat):
                return (-1j * projected(s) @ flat.reshape(dim, dim)).ravel()

            initial = np.eye(dim, dtype=complex).ravel()
            approx = solve_ivp(ode, (0, t), initial, atol=1e-12, rtol=1e-12,
                               t_eval=[t]).y[:, -1].reshape(dim, dim)
            tail = quad_vec(lambda s: norm(generator(s)-projected(s), 2), 0, t)[0]
            assert norm(exact - approx, 2) <= tail + 1e-10
            visibility = np.vdot(witness, approx.conj().T @ exact @ witness).real
            assert visibility + 1e-10 >= 1 - tail**2 / 2
            checks += 1
    print(f"{checks} relative dynamics and finite-radius echo controls passed")


def verify_clustered_phases():
    checks = 0
    n = np.arange(1, 140)
    for correlation in (-0.8, -0.3, 0, 0.4, 0.86):
        kernel_bound = (1 + abs(correlation))/(1 - abs(correlation))
        p_same = (1 + correlation)/2
        transition = np.array([[p_same, 1-p_same], [1-p_same, p_same]])
        for exponent in (0.8, 1.4, 2.5):
            for start in (0, 2, 8, 16):
                phase = 1.2*n[start:]**(-exponent)
                weights = np.array([0.5, 0.5], dtype=complex)
                for angle in phase:
                    weights = (weights * np.exp(1j * np.array([-angle, angle]))) @ transition
                visibility = weights.sum().real
                assert visibility + 1e-12 >= 1 - kernel_bound * (phase @ phase)/2
                checks += 1
    print(f"{checks} correlated clock-bath controls passed")


def verify_gravity_falloff():
    angle, weights = roots_legendre(12)
    q = np.diag([-1/2, -1/2, 1])
    angular = 2*pi * (weights @ ((3*angle**2 - 1)/2)**2)
    assert np.isclose(angular, 8*pi/15 * np.trace(q @ q))
    coordinate = np.arange(-49, 50)
    x, y, z = np.meshgrid(coordinate, coordinate, coordinate, indexing="ij", sparse=True)
    radius_squared = x*x + y*y + z*z
    retained = radius_squared > 0
    radius = np.sqrt(radius_squared[retained])
    polar_sq = np.broadcast_to(z*z, radius_squared.shape)[retained] / radius**2
    pattern = (3*polar_sq - 1)/2
    cutoff = 48
    checks = 0
    for exponent in (2, 3, 4, 5):
        outer_fix = angular * cutoff**(3-2*exponent) / (2*exponent-3)
        for radius_in in (7.0, 9.5, 14.0, 19.0):
            selected = (radius > radius_in) & (radius <= cutoff)
            coupling = pattern[selected] / radius[selected]**exponent
            shell_square = coupling @ coupling + outer_fix
            continuous = angular * radius_in**(3-2*exponent) / (2*exponent-3)
            assert abs(shell_square/continuous - 1) < 0.15
            for hold in (0.3, 1.8):
                phase = coupling * hold
                stable_log = -np.log1p(-2*np.sin(phase/2)**2).sum()
                assert np.isclose(stable_log, phase @ phase/2, rtol=0.001)
                checks += 1
    print(f"{checks} spatial multipole and square-phase controls passed")


def verify_retarded_radius():
    for radius in (4, 6, 9, 12):
        for time in (2.5, 4, 8.5, 14.25, 18.5):
            sites = np.arange(radius+1, 26)
            angles = (time-sites).clip(min=0) / sites**2
            captured = np.prod(np.cos(angles))
            if radius >= time:
                assert captured == 1
            assert captured >= 1 - (angles @ angles)/2 - 1e-14
    print("20 retarded radius controls passed")


if __name__ == "__main__":
    verify_local_cocycle()
    verify_clustered_phases()
    verify_gravity_falloff()
    verify_retarded_radius()
