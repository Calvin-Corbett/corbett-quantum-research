"""Check the initial-temperature term with a passive meter and bath dilation."""

from math import atanh, exp, expm1, log1p, sqrt

import numpy as np
from numpy.testing import assert_allclose


def base_loop(force, damping, target):
    half = damping / 2
    maximum = force / half
    scaled = target / maximum
    write = -log1p(-scaled) / half
    erase = log1p(scaled) / half
    occupation = 2 * maximum**3 / force * (atanh(scaled) - scaled)
    initial_mode = 2 * target**2 / (maximum + target)
    return write, erase, occupation, initial_mode


def propagate(pulses, damping, samples):
    output, rotations = [], []
    meter = 0.0
    for duration, force in pulses:
        step = duration / samples
        transmission = exp(-damping * step / 2)
        reflection = sqrt(-expm1(-damping * step))
        for _ in range(samples):
            meter += force * step / 2
            output.append(-reflection * meter)
            meter = transmission * meter + force * step / 2
            rotations.append((transmission, reflection))
    return meter, np.array(output), rotations


def initial_basis(meter, output, rotations):
    # Undo only the passive transformations on the final displacement
    # vector. The drive is already encoded in that vector.
    incoming = output.copy()
    for index in range(len(output) - 1, -1, -1):
        transmission, reflection = rotations[index]
        meter, incoming[index] = (
            transmission * meter - reflection * incoming[index],
            reflection * meter + transmission * incoming[index],
        )
    return meter, incoming


def check_echo(force, damping, target, initial_heat, bath_heat, show=False):
    write, erase, single_integral, base_initial_mode = base_loop(force, damping, target)
    separation = write + erase
    beta = exp(-damping * separation / 2)
    combined_integral = (1 + beta**2) * single_integral
    two_loop_powers = []
    for sign in (-1, 1):
        pulses = [(write, sign * beta * force), (erase, -sign * beta * force),
                  (write, force), (erase, -force)]
        meter, output, rotations = propagate(pulses, damping, 500)
        two_loop_powers.append(abs(output)**2)
        returned, incoming = initial_basis(meter, output, rotations)
        wanted = (1 + sign) * beta * base_initial_mode
        assert_allclose(meter, 0, atol=7e-7)
        assert_allclose(returned, wanted, atol=7e-7)
        assert_allclose(np.dot(output, output), damping * combined_integral, atol=7e-7)
        output_norm = meter**2 + np.dot(output, output)
        input_norm = returned**2 + np.dot(incoming, incoming)
        assert_allclose(output_norm, input_norm, atol=1e-12)

        exponent_from_inputs = 2 * ((2 * initial_heat + 1) * returned**2
                                    + (2 * bath_heat + 1) * np.dot(incoming, incoming))
        formula = (2 * (2 * bath_heat + 1) * damping * combined_integral
                   + 4 * (initial_heat - bath_heat) * wanted**2)
        assert_allclose(exponent_from_inputs, formula, atol=1e-5)
        if show:
            fidelity = (1 + exp(-formula)) / 2
            print(f"first loop sign={sign:+d}: initial-mode displacement={wanted:.9f}, "
                  f"ordinary Bell fidelity={fidelity:.9f}")
    assert_allclose(*two_loop_powers, atol=1e-9)
    if show:
        print(f"same integrated meter occupation: {combined_integral:.9f} s")
    return separation + write


def conditional_mark(initial_heat, damping, target, read_time):
    survival = exp(-damping * read_time)
    inverse_squeeze = sqrt(survival * initial_heat / (initial_heat + 1))
    normalization = sqrt(1 - inverse_squeeze**2)

    # Meter and idler marginals were prepared by two-mode squeezing.
    # The signal is attenuated into vacuum while the idler is retained.
    meter_noise_creation = sqrt(survival * initial_heat)
    idler_annihilation = sqrt(initial_heat + 1)
    residual = (meter_noise_creation - inverse_squeeze * idler_annihilation) / normalization
    assert_allclose(residual, 0, atol=1e-13)
    beta = target * inverse_squeeze / normalization
    fraction = -expm1(-2 * beta**2)
    print(f"same exact report probability at the second loop: {fraction:.9f}")
    print(f"projection-at-mark Bell ceiling: {1 - fraction / 2:.9f}")


if __name__ == "__main__":
    t_read = check_echo(1, 0.1, 1, 20, 0, show=True)
    check_echo(1.2, 0.4, 0.6, 2, 0.7)
    check_echo(0.9, 0.3, 0.5, 0.2, 1.3)
    conditional_mark(20, 0.1, 1, t_read)
    print("All warm-meter double-echo checks passed.")
