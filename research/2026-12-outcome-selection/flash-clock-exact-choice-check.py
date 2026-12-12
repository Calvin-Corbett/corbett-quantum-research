"""Check the flash-clock examples using the linked trapped-ion source PDF."""

import argparse
import hashlib
import re
from pathlib import Path

import fitz
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.constants import atomic_mass, hbar
from scipy.integrate import quad, simpson
from scipy.optimize import brentq
from scipy.special import erf
from scipy.stats import norm


PDF_SHA256 = "d8d3577bdc4262737c529108fbd04a7bfce3e0c3b01f55f3a184c96ff42e3234"
MAX_AGE = 2 * np.pi
SMEARING_NM = 100.0
RMS_TIMING_PS = 10.0


def read_ion_parameters(pdf):
    assert hashlib.sha256(pdf).hexdigest() == PDF_SHA256
    with fitz.open(stream=pdf, filetype="pdf") as paper:
        source = " ".join(" ".join(page.get_text().split()) for page in paper)
    mass_number = int(re.search(r"single (\d+)Yb\+ ion", source)[1])
    frequency = float(re.search(r"ω/2π = ([\d.]+) MHz", source)[1]) * 1e6
    separation = float(re.search(r"spacial separation of ([\d.]+) nm", source)[1])
    omega = 2 * np.pi * frequency
    width = np.sqrt(hbar / (2 * mass_number * atomic_mass * omega)) * 1e9
    return omega, separation / 2, width


def crossing_example(omega, displacement, ground_width):
    def momentum_coefficient(age):
        return age * np.cos(age) - np.sin(age)

    def location_width(age):
        return np.hypot(SMEARING_NM, ground_width * np.hypot(1, age))

    def signed_bias(age):
        return erf(displacement * momentum_coefficient(age) / (np.sqrt(2) * location_width(age)))

    switch = brentq(momentum_coefficient, np.pi, 1.5 * np.pi)
    tagged_bias = quad(lambda age: abs(signed_bias(age)), 0, MAX_AGE, points=[switch])[0] / MAX_AGE
    age_nodes, age_weights = leggauss(144)
    ages = MAX_AGE * (age_nodes + 1) / 2
    means = displacement * momentum_coefficient(ages)
    widths = location_width(ages)
    locations = np.linspace(-2600, 2600, 16001)
    plus_density = norm.pdf(locations[:, None], means, widths) @ (age_weights / 2)
    np.testing.assert_allclose(simpson(plus_density, x=locations), 1, atol=2e-12)
    hidden_bias = simpson(abs(plus_density - plus_density[::-1]), x=locations) / 2
    whole_sign_bias = abs(quad(signed_bias, 0, MAX_AGE)[0]) / MAX_AGE
    assert 0 < whole_sign_bias < hidden_bias < tagged_bias < 1

    # Integrate in jitter standard deviations to resolve the narrow crossing region.
    jitter = RMS_TIMING_PS * 1e-12 * omega
    loss = quad(lambda offset: abs(signed_bias(switch + offset * jitter)) * norm.sf(abs(offset)),
                -12, 12, points=[0], epsabs=1e-15)[0] * jitter / MAX_AGE
    lipschitz = (np.sqrt(2 / np.pi) * displacement
                 * (MAX_AGE + (1 + MAX_AGE) / 2) / np.hypot(SMEARING_NM, ground_width))
    loss_bound = lipschitz * jitter**2 / (2 * MAX_AGE)
    assert 0 < loss < loss_bound

    print(f"Sign switch at {switch / omega * 1e6:.9f} us.")
    print(f"Best hidden age: {(1 + hidden_bias) / 2:.8%}.")
    print(f"Best exact age: {(1 + tagged_bias) / 2:.8%}.")
    print(f"At {RMS_TIMING_PS:g} ps RMS, timing-rule loss {loss:.4g}, bound {loss_bound:.4g}.")


def check_clock_support():
    # Equally prepared clocks with finite positive energy, E/hbar = 0, 1, 3.
    frequencies = np.array([0, 1, 3])

    def clock(age):
        return np.exp(-1j * np.asarray(age)[..., None] * frequencies) / np.sqrt(3)

    nodes, weights = leggauss(80)
    ages = .6 + .4 * nodes
    clock_samples = clock(ages)
    left_weight = 1 + .5 * np.sin(ages)
    right_weight = 1 - .4 * np.cos(ages)
    left_continuous = np.einsum("s,si,sj->ij", weights * left_weight / 2,
                                clock_samples, clock_samples.conj())
    right_continuous = np.einsum("s,si,sj->ij", weights * right_weight / 2,
                                 clock_samples, clock_samples.conj())

    atom = clock(2.3)
    left_atom = np.outer(atom, atom.conj())
    zero_on_atom = np.eye(3) - left_atom
    epsilon = 1e-4
    left = (1 - epsilon) * left_atom + epsilon * left_continuous
    right = epsilon * right_continuous
    np.testing.assert_allclose(np.trace(zero_on_atom @ left_atom), 0, atol=1e-14)
    assert np.trace(zero_on_atom @ left).real > 0
    assert np.trace(zero_on_atom @ right).real > 0

    # Allow an arbitrary joint receiver on the two stored clocks. Nonseparable
    # weights mimic a branch posterior that changes with the earlier mark.
    joint_samples = np.einsum("si,tj->stij", clock_samples, clock_samples).reshape(80, 80, 9)
    joint_weight = 1 + .3 * np.sin(ages[:, None] * ages)
    joint_floor = np.einsum("s,t,st,sti,stj->ij", weights / 2, weights / 2,
                            joint_weight, joint_samples, joint_samples.conj())
    joint_eigenvalue = np.linalg.eigvalsh(joint_floor)[0]
    assert min(np.linalg.eigvalsh(left)[0], np.linalg.eigvalsh(right)[0], joint_eigenvalue) > 0

    # A separate origin flag admits a genuinely zero-background effect.
    atomic_flag = np.array([1., 0.])
    continuous_flag = np.array([0., 1.])
    atom_effect = np.kron(np.outer(atomic_flag, atomic_flag), np.eye(3))
    assert np.vdot(np.kron(continuous_flag, atom), atom_effect @ np.kron(continuous_flag, atom)) == 0
    np.testing.assert_allclose(np.vdot(np.kron(atomic_flag, atom), atom_effect @ np.kron(atomic_flag, atom)), 1.)
    print(f"Clock mixtures and joint clock stream retain full support; joint minimum eigenvalue {joint_eigenvalue:.4g}.")
    print("An independent orthogonal trigger flag has exactly zero response to the continuous channel.")


def check_active_phase_compensation():
    dimension = 10
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), k=1)
    eigenvalues, eigenvectors = np.linalg.eigh((lowering + lowering.T) / np.sqrt(2))
    negative_packet = eigenvectors[:, 0]
    positive_packet = eigenvectors[:, -1]
    input_state = np.sqrt(.37) * negative_packet + np.sqrt(.63) * positive_packet
    radius = .5

    for age in (.17, 1.3, 3.7):
        angle = np.arctan(age) - age
        phase = np.diag(np.exp(1j * angle * np.arange(dimension)))
        scaled_position = eigenvalues * np.hypot(1, age)
        # Probability of a positive location with unit-integral triangular smearing.
        scaled = np.clip(scaled_position / radius, -1, 1)
        positive_probability = .5 + scaled - scaled * abs(scaled) / 2
        rotated_basis = phase @ eigenvectors
        positive_effect = (rotated_basis * positive_probability) @ rotated_basis.conj().T
        compensated = phase.conj().T @ positive_effect @ phase
        for state, expected in ((negative_packet, 0), (positive_packet, 1), (input_state, .63)):
            np.testing.assert_allclose(np.vdot(state, compensated @ state), expected, atol=2e-15)

    assert np.vdot(negative_packet, positive_effect @ negative_packet).real > 0
    print("Phase-compensated positive-port probabilities: 0, 1 and .63 at all three tested ages.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pdf", type=Path)
    pdf = parser.parse_args().pdf.read_bytes()
    crossing_example(*read_ion_parameters(pdf))
    check_clock_support()
    check_active_phase_compensation()


if __name__ == "__main__":
    main()
