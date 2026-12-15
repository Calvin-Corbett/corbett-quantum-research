"""Check the two-ancillary-photon temporal receiver with number-state amplitudes."""

from itertools import combinations_with_replacement, permutations
from math import factorial

import numpy as np
from scipy.integrate import quad
from scipy.linalg import null_space


PAIRS = tuple(combinations_with_replacement(range(4), 2))
ORDERS = tuple(permutations(range(4)))


def target_matrix(angle, sign):
    c = np.cos(angle)
    return np.array([[1, 0, sign * c, 0],
                     [0, 0, .5, -.5],
                     [sign * c, .5, 0, .5],
                     [0, -.5, .5, 0]])


def complete_receiver(angle, sign):
    q, v = np.linalg.eigh(target_matrix(angle, sign))
    m, u = np.linalg.eigh((np.ones((4, 4)) - np.eye(4)) / 2)
    signal = u @ np.diag(np.sqrt((q/m).astype(complex))) @ v.T
    highest = abs(q[-1]) / 1.5
    other = 2 * np.max(np.abs(q[:-1]))
    ancillary = np.sqrt(max(highest, other - highest) / 4)
    block = np.column_stack((signal, np.full(4, ancillary)))
    scaling = 1 / np.linalg.svd(block, compute_uv=False)[0]
    block *= scaling
    eigenvalues, modes = np.linalg.eigh(np.eye(4) - block @ block.conjugate().T)
    assert eigenvalues.min() > -1e-13
    extra = (modes * np.sqrt(np.maximum(eigenvalues, 0))) @ modes.conjugate().T
    rows = np.column_stack((block, extra))
    return np.vstack((rows, null_space(rows).conjugate().T)), ancillary, scaling


def four_count_bra(device):
    bra = []
    for first, second in PAIRS:
        columns = device[:4, [first, second, 4, 4]]
        permanent = sum(np.prod(columns[np.arange(4), order]) for order in ORDERS)
        photon_numbers = np.bincount([first, second, 4, 4])
        bra.append(permanent / np.sqrt(np.prod([factorial(n) for n in photon_numbers])))
    return np.array(bra)


def two_photon_component(field):
    return np.array([field[i] * field[j] / np.sqrt(2 if i == j else 1)
                     for i, j in PAIRS])


def path_field(angle, sign, switch_time, initial_bit):
    fraction = np.clip(3 * switch_time - np.arange(3), 0, 1)
    signal = sign * (np.cos(angle) + 1j * initial_bit * np.sin(angle) * (2 * fraction - 1))
    return np.concatenate(([1], signal)) / 2


def check_circuits():
    rng = np.random.default_rng(20261215)
    for angle in rng.uniform(.1, 1.45, 36):
        np.testing.assert_allclose(np.linalg.det(target_matrix(angle, 1)),
                                   -np.sin(angle)**2/4, atol=1e-13)
        for sign in (-1, 1):
            device, a, g = complete_receiver(angle, sign)
            np.testing.assert_allclose(device @ device.conjugate().T, np.eye(9), atol=1e-13)
            bra = four_count_bra(device)
            field = rng.normal(size=4) + 1j * rng.normal(size=4)
            predicted = np.sqrt(2) * g**4 * a**2 * (field @ target_matrix(angle, sign) @ field)
            np.testing.assert_allclose(bra @ two_photon_component(field), predicted, atol=1e-13)
            for time in np.linspace(0, 1, 7):
                wrong = path_field(angle, -sign, time, 1)
                np.testing.assert_allclose(bra @ two_photon_component(wrong), 0, atol=1e-13)
    print("Checked 72 optical completions and all four-count amplitudes by direct permanents.")


def check_example():
    angle = np.pi / 4
    device, ancillary, scaling = complete_receiver(angle, 1)
    bra = four_count_bra(device)

    def prob(switch_time):
        field = path_field(angle, 1, switch_time, 1)
        incident = np.vdot(field, field).real
        return np.exp(-incident) * abs(bra @ two_photon_component(field))**2 / 2

    rate, _ = quad(prob, 0, 1, points=[1/3, 2/3])
    np.testing.assert_allclose(rate, 10 * scaling**8 * ancillary**4 * .01774674137149208,
                               atol=1e-13)
    print(f"Example acceptance {rate:.10f}, objective returned coherence {(1-rate)**2:.10f}.")


if __name__ == "__main__":
    check_circuits()
    check_example()
