"""Check the angular receiver, recoil controls, and hydrogen rate estimate."""

import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.constants import G, alpha, c, e, epsilon_0, hbar, m_e
from scipy.integrate import quad


NORMALIZATION = 5 / (8 * np.pi)


def components(cosine):
    return np.array([((1 + cosine) / 2)**2, ((1 - cosine) / 2)**2])


def effects(cosine):
    positive = components(cosine)
    negative = positive[::-1]
    norm = np.linalg.norm(positive)
    overlap = np.vdot(positive, negative) / norm**2
    dark_for_negative = np.array([negative[1], -negative[0]]) / norm
    dark_for_positive = np.array([-positive[1], positive[0]]) / norm
    return (np.outer(dark_for_negative, dark_for_negative) / (1 + overlap),
            np.outer(dark_for_positive, dark_for_positive) / (1 + overlap))


def check_polarizations():
    for cosine in (-1., -.72, -.08, 0., .51, 1.):
        theta = np.arccos(cosine)
        phi = .81
        e_theta = np.array([cosine * np.cos(phi), cosine * np.sin(phi), -np.sin(theta)])
        e_phi = np.array([-np.sin(phi), np.cos(phi), 0.])
        helicities = np.array([(e_theta + sign * 1j * e_phi) / np.sqrt(2) for sign in (1, -1)])
        source_plus = np.array([1., 1j, 0.]) / np.sqrt(2)
        projected = (helicities.conj() @ source_plus)**2
        np.testing.assert_allclose(projected, components(cosine) * np.exp(2j * phi), atol=2e-15)

        plus, minus = effects(cosine)
        f_plus = projected
        f_minus = projected[::-1].conj()
        np.testing.assert_allclose(np.vdot(f_minus, plus @ f_minus), 0, atol=2e-16)
        np.testing.assert_allclose(np.vdot(f_plus, minus @ f_plus), 0, atol=2e-16)
        np.testing.assert_allclose(np.vdot(f_plus, plus @ f_plus), cosine**2, atol=1e-15)
        assert np.min(np.linalg.eigvalsh(np.eye(2) - plus - minus)) > -2e-15

        # The two linear polarizers erase the label after a known angular phase correction.
        common_recoil_factor = np.exp(-1j * (6.2 * cosine - 3 * np.sin(theta)))
        for sign in (1., -1.):
            polarizer = np.array([1., sign]) / np.sqrt(2)
            amp_plus = np.vdot(polarizer, f_plus) * common_recoil_factor
            amp_minus = np.vdot(polarizer, f_minus) * common_recoil_factor
            np.testing.assert_allclose(amp_plus, sign * np.exp(4j * phi) * amp_minus, atol=1e-15)

    density = lambda z: NORMALIZATION * 2 * np.pi * np.sum(components(z)**2)
    np.testing.assert_allclose(quad(density, -1, 1)[0], 1)
    for lower in (-1., 0., np.cos(np.pi / 6)):
        probability = quad(lambda z: NORMALIZATION * 2 * np.pi * z**2, lower, 1)[0]
        np.testing.assert_allclose(probability, 5 / 12 * (1 - lower**3))
    wrong_circular = 2 * quad(lambda z: 2 * np.pi * NORMALIZATION * components(z)[1]**2, 0, 1)[0]
    np.testing.assert_allclose(wrong_circular, 1 / 32)
    print("Verified a zero-error 5/6 full-sky yield and a 1/32 error for direction plus circular helicity.")


def check_unresolved_boost():
    cosines, weights = leggauss(100)
    floor = 5 / 16 * np.sum(weights * (1 - cosines**2)**4 / (1 + cosines**2)**2)

    def false_probability(beta):
        aberrated = (cosines - beta) / (1 - beta * cosines)
        jacobian = (1 - beta**2) / (1 - beta * cosines)**2
        wrong = components(aberrated)[::-1].T
        values = np.array([state @ effects(cosine)[0] @ state for cosine, state in zip(cosines, wrong)])
        return NORMALIZATION * 2 * np.pi * np.sum(weights * jacobian * values)

    for speed in (.003, .001):
        total = (false_probability(speed) + false_probability(-speed)) / 2
        np.testing.assert_allclose(total / speed**2, floor, rtol=2e-5)

    direction = .4
    alternatives = np.array([components((direction - speed) / (1 - speed * direction))[::-1]
                             for speed in (-.02, .02)])
    mixed = alternatives.T @ alternatives / 2
    assert np.linalg.eigvalsh(mixed)[0] > 0
    print(f"Unresolved small z boosts give a false label at {floor:.7f} times mean beta squared.")


def check_hydrogen_rates():
    radius = hbar / (m_e * c * alpha)
    hartree = m_e * (c * alpha)**2

    def r32(r):
        return (2 / 3)**1.5 / np.sqrt(720) * np.exp(-r / 3) * (2 * r / 3)**2

    quad_radial = quad(lambda r: 2 * np.exp(-r) * r32(r) * r**4, 0, np.inf)[0]
    quad_matrix = m_e * radius**2 * np.sqrt(2 / 15) * quad_radial
    omega31 = hartree / (2 * hbar) * (1 - 1 / 9)
    gravity_rate = 2 * G * omega31**5 * quad_matrix**2 / (5 * hbar * c**5)
    published_formula = alpha**6 * G * m_e**3 * c / (360 * hbar**2)
    np.testing.assert_allclose(gravity_rate / published_formula, 1., rtol=1e-12)

    dipole_radial = quad(lambda r: r * np.exp(-r / 2) / (2 * np.sqrt(6)) * r32(r) * r**3, 0, np.inf)[0]
    electric_dipole = e * radius * np.sqrt(2 / 5) * dipole_radial
    omega32 = hartree / (2 * hbar) * (1 / 4 - 1 / 9)
    light_rate = omega32**3 * electric_dipole**2 / (3 * np.pi * epsilon_0 * hbar * c**3)
    np.testing.assert_allclose(light_rate, 6.47e7, rtol=.002)
    emission_branch = gravity_rate / (gravity_rate + light_rate)
    print(f"Hydrogen rates: graviton {gravity_rate:.5g}/s, electric dipole photon {light_rate:.5g}/s.")
    print(f"Ideal 4pi direction/polarization conclusive probability per preparation: {5 / 6 * emission_branch:.5g}.")


if __name__ == "__main__":
    check_polarizations()
    check_unresolved_boost()
    check_hydrogen_rates()
