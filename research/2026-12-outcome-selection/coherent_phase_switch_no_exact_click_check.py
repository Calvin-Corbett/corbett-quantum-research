"""Check the coherent pulse filter and telegraph occupation-time calculation."""

import numpy as np
from scipy.integrate import quad
from scipy.special import beta
from scipy.stats import poisson


def check_weak_waveforms():
    # Two relaxed phase averages implemented by finer alternating finite paths.
    averages = np.array([.5, -.25])
    points = (np.arange(65536) + .5) / 65536
    local = (2 * points) % 1
    selected = (2 * points).astype(int)
    amplitude = (1 + points / 3) * np.exp(.2j * points)
    bra = np.exp(-.7j * points) * (1 - points**2)
    target = np.mean(bra.conjugate() * amplitude * (.8 + .6j * averages[selected]))
    errors = []
    for partitions in (4, 16, 64, 256):
        time_in_cell = (partitions * local) % 1
        bits = np.where(time_in_cell < (1 + averages[selected]) / 2, 1, -1)
        average = np.mean(bra.conjugate() * amplitude * (.8 + .6j * bits))
        errors.append(abs(np.exp(average) - np.exp(target)))
    assert all(first > second for first, second in zip(errors, errors[1:]))
    assert errors[-1] < errors[0] / 40
    print("Overlaps with a coherent test converge under faster alternating phase waveforms.")


def polynomial_probabilities(mean, angle, occupation):
    c, u = np.cos(angle), np.sin(angle)
    signal = c + 1j * u * occupation
    collected = mean * (1 + abs(signal)**2) / 2
    scale = mean**2 * np.exp(-collected) / 32
    return np.array([scale * abs(signal**2 + 2 * c * signal + 1)**2,
                     scale * u**4 * (1 - occupation**2)**2])


def two_photon_vector(signal, reference):
    no_count_amplitude = np.exp(-(abs(signal)**2 + abs(reference)**2) / 2)
    return no_count_amplitude * np.array([reference**2 / np.sqrt(2),
                                          reference * signal, signal**2 / np.sqrt(2)])


def unit_null(vectors):
    return np.linalg.svd(np.array(vectors).conjugate())[2][-1].conjugate()


def check_report_effects():
    rng = np.random.default_rng(20261215)
    for mean, angle, occupation in rng.uniform([.05, .1, -1], [3, 1.45, 1], (96, 3)):
        reference = np.sqrt(mean / 2)
        effects = []
        for sign in (-1, 1):
            wrong_pair = [two_photon_vector(sign * reference * np.exp(1j * bit * angle), reference)
                          for bit in (-1, 1)]
            null = unit_null(wrong_pair)
            effects.append(np.outer(null, null.conjugate()))
        weight = 1 / np.linalg.eigvalsh(sum(effects))[-1]
        sample = two_photon_vector(reference * (np.cos(angle) + 1j * np.sin(angle) * occupation),
                                   reference)
        direct = [weight * np.vdot(sample, e @ sample).real for e in effects]
        np.testing.assert_allclose(direct, polynomial_probabilities(mean, angle, occupation),
                                   atol=1e-14)
    print("Checked 96 filtered pulse effects against direct coherent-state vectors.")


def integrate_histories(mean, angle, switches):
    result = poisson.pmf(0, switches) * polynomial_probabilities(mean, angle, 1)
    for flips in range(1, 20):
        positive, negative = (flips + 2) // 2, (flips + 1) // 2
        weight = poisson.pmf(flips, switches) / beta(positive, negative)
        for label in range(2):
            integral, _ = quad(lambda p: p**(positive - 1) * (1 - p)**(negative - 1)
                              * polynomial_probabilities(mean, angle, 2 * p - 1)[label], 0, 1)
            result[label] += weight * integral
    assert poisson.sf(19, switches) < 1e-15
    return result


def check_phase_averages():
    angle = np.pi / 4
    report = integrate_histories(1, angle, .1)
    error = report[1] / report.sum()
    print(f"Reporting {report.sum():.8f}, conditional error {error:.8f}, "
          f"projection echo {(1-report.sum())**2:.8f}.")
    small = integrate_histories(.001, angle, .001)
    leading = .001 * np.sin(angle)**4 / (30 * np.cos(angle)**2)
    np.testing.assert_allclose(small[1] / small.sum(), leading, rtol=.002)
    # Test the beta spacings against independently sorted uniform switch times.
    rng = np.random.default_rng(20261216)
    for flips in range(1, 8):
        times = np.sort(rng.random((30000, flips)), axis=1)
        spacings = np.diff(np.column_stack((np.zeros(len(times)), times, np.ones(len(times)))),
                           axis=1)
        positive_time = spacings[:, ::2].sum(axis=1)
        positive, negative = (flips + 2) // 2, (flips + 1) // 2
        np.testing.assert_allclose(np.mean(positive_time**2),
                                   positive * (positive + 1) / ((flips + 1) * (flips + 2)),
                                   atol=.004)


if __name__ == "__main__":
    check_weak_waveforms()
    check_report_effects()
    check_phase_averages()
