"""Verify phase-switch discrimination and report clocks."""

import numpy as np
from scipy.integrate import quad
from scipy.linalg import eigh, expm
from scipy.optimize import brentq


def photon(sign, phase):
    return np.array([1, sign * np.exp(1j * phase)]) / np.sqrt(2)


def projector(ket):
    return np.outer(ket, ket.conjugate())


def two_photon_states(angle, flip):
    states = []
    for path in (1, -1):
        states.append(sum((flip if a != b else 1 - flip) / 2
                          * projector(np.kron(photon(path, a * angle),
                                              photon(path, b * angle)))
                          for a in (-1, 1) for b in (-1, 1)))
    return states


def read_probabilities(angle, flipped):
    # Each first click eliminates the named phase. The next tests its partner.
    input_first = photon(1, angle)
    input_second = photon(1, -angle if flipped else angle)
    output = {}
    for path in (1, -1):
        probability = 0.
        for bit in (1, -1):
            reject_first = photon(-path, bit * angle)
            reject_second = photon(-path, -bit * angle)
            probability += abs(np.vdot(reject_first, input_first))**2 / 2 * abs(
                np.vdot(reject_second, input_second))**2
        output[-path] = probability
    return output[1], output[-1]


def check_receiver():
    rng = np.random.default_rng(20261215)
    for angle, exposure in rng.uniform([.1, .001], [1.45, 3], size=(72, 2)):
        flip = -np.expm1(-2 * exposure) / 2
        positive, negative = two_photon_states(angle, flip)
        assert np.linalg.eigvalsh(positive)[0] > 0
        assert np.linalg.eigvalsh(negative)[0] > 0
        best = eigh(positive - negative, positive + negative, eigvals_only=True)[-1]
        c = np.cos(angle)
        d = np.sin(angle)**4
        analytic = 2 * c / np.sqrt(4 * c**2 - np.expm1(-4 * exposure) * d)
        np.testing.assert_allclose(best, analytic, atol=1e-12)
        held = np.array(read_probabilities(angle, False))
        changed = np.array(read_probabilities(angle, True))
        average = (1 - flip) * held + flip * changed
        np.testing.assert_allclose(average, [c**2 + d * flip / 2, d * flip / 2], atol=1e-13)
        assert average[1] / average.sum() >= (1 - best) / 2
    print("Checked two-photon confidence and both sequential click probabilities in 72 cases.")


def gated_integrals(rate, switching, cutoff):
    elapsed = -np.expm1(-rate * cutoff)
    flipped = (elapsed + rate / (rate + 2 * switching)
               * np.expm1(-(rate + 2 * switching) * cutoff)) / 2
    return elapsed, flipped


def check_clock():
    rate, switching, correct_if_held, change_term = 1., 1., .5, .25

    def acceptance(cutoff):
        elapsed, flipped = gated_integrals(rate, switching, cutoff)
        success = correct_if_held * elapsed + change_term * flipped
        return success, change_term * flipped / (2 * success)

    cutoff = brentq(lambda x: acceptance(x)[1] - .01, 1e-6, 5)
    success, error = acceptance(cutoff)
    direct, _ = quad(lambda g: rate * np.exp(-rate * g) *
                     (correct_if_held - change_term * np.expm1(-2 * switching * g) / 2),
                     0, cutoff, epsabs=1e-14)
    np.testing.assert_allclose(success, direct, atol=1e-13)
    print(f"Lag cutoff {cutoff:.8f}, mean report {2/(rate*success):.8f}, error {error:.4%}.")

    for switching in (0, .3, 1., 4.):
        generator = np.array([[-rate, rate, 0],
                              [rate * (1 - correct_if_held), -rate - switching, switching],
                              [rate * (1 - correct_if_held - change_term),
                               switching, -rate - switching]])
        mean = np.linalg.solve(-generator, np.ones(3))[0]
        success = correct_if_held + change_term * switching / (rate + 2 * switching)
        np.testing.assert_allclose(mean, 2 / (rate * success), atol=1e-13)
        for z in (.2, 1.1, 2.3):
            factor = rate / (rate + z)
            a = factor**2 * (correct_if_held + change_term * switching / (rate + z + 2 * switching))
            renewal = a / (1 - factor**2 + a)
            analytic = 1 - z * np.linalg.solve(z * np.eye(3) - generator, np.ones(3))[0]
            np.testing.assert_allclose(renewal, analytic, atol=1e-13)
        if switching in (0, 1):
            survives = np.sum(expm(2 * generator)[0])
            print(f"Switching {switching}: report by time 2 {1-survives:.8f}, "
                  f"objective echo {survives**2:.8f}.")


if __name__ == "__main__":
    check_receiver()
    check_clock()
