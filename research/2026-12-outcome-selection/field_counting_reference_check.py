"""Check a causal two-count receiver for additive two-bit dephasing."""

import numpy as np
from scipy.integrate import quad
from scipy.stats import poisson


SIGNS = np.array([[1, 1], [-1, -1], [1, -1], [-1, 1]])


def field_vectors(local_strength, correlation):
    plus = np.sqrt(2 * local_strength * (1 + correlation))
    minus = np.sqrt(2 * local_strength * (1 - correlation))
    return np.array([[plus, 0], [-plus, 0], [0, minus], [0, -minus]])


def finite_reference_success(signal, reference_number):
    last = int(poisson.ppf(1 - 1e-14, signal))
    numbers = np.arange(last + 1)
    signed_signal = poisson.pmf(numbers, signal) * (-1.0)**numbers
    twirled_overlaps = np.convolve(signed_signal, reference_number)
    return 1 - abs(twirled_overlaps).sum()


def receiver_success(time, first, second):
    if second == 0 or first == 0:
        return 0.0
    if np.isclose(first, second, rtol=1e-9, atol=0):
        return -np.expm1(-first * time) - first * time * np.exp(-first * time)
    survival = (second * np.exp(-first * time) - first * np.exp(-second * time))
    return 1 - survival / (second - first)


def coherent_reference_checks(rng):
    for _ in range(80):
        signal, reference = np.exp(rng.uniform(-3, 3, 2))
        count = np.arange(int(poisson.ppf(1 - 1e-14, reference)) + 1)
        block_success = finite_reference_success(signal, poisson.pmf(count, reference))
        expected = -np.expm1(-2 * min(signal, reference))
        assert np.isclose(block_success, expected, atol=6e-13, rtol=0)

        common = np.sqrt(min(signal, reference) / 2)
        u = common / np.sqrt(signal)
        v = common / np.sqrt(reference)
        rows = np.array([[u, v], [-u, v]])
        remainder = np.diag(np.sqrt(np.maximum(1 - np.diag(rows.T @ rows), 0)))
        network = np.vstack((rows, remainder))
        assert np.allclose(network.T @ network, np.eye(2))
        inputs = np.array([[np.sqrt(signal), np.sqrt(reference)],
                           [-np.sqrt(signal), np.sqrt(reference)]])
        outputs = (network @ inputs.T).T
        assert np.allclose(abs(outputs[:, :2])**2,
                           2 * min(signal, reference) * np.eye(2))
        assert np.allclose(outputs @ outputs.T, inputs @ inputs.T)

    for spectrum in ([1], [0, 1], [0.4, 0, 0.6]):
        assert abs(finite_reference_success(5, spectrum)) < 2e-13
    for signal in np.geomspace(0.1, 80, 28):
        exact = finite_reference_success(signal, [0.5, 0.5])
        assert np.isclose(exact, 1 - poisson.pmf(np.floor(signal), signal), atol=2e-13)
    print("80 coherent-reference and interferometer checks, 28 one-quantum checks, "
          "and 3 number-parity controls passed")


def timing_checks(rng):
    largest_relative_error = 0
    for _ in range(96):
        k = np.exp(rng.uniform(-2, 1))
        correlation = rng.uniform(-0.98, 0.98)
        covariance = k * np.array([[1, correlation], [correlation, 1]])
        time, reference_flux = np.exp(rng.uniform(-3, 2, 2))
        fields = field_vectors(k, correlation)
        assert np.allclose(fields @ fields.T, SIGNS @ covariance @ SIGNS.T)
        rates = np.array([2*k*(1 + correlation), 2*k*(1 - correlation)])
        rho_rates = np.maximum(np.diag(fields @ fields.T), 0)
        assert np.allclose(rho_rates, np.repeat(rates, 2))
        for first in rates:
            second = 2 * min(first, reference_flux)
            explicit = receiver_success(time, first, second)
            integrated = quad(
                lambda u: first*np.exp(-first*u) * -np.expm1(-second*(time-u)),
                0, time, epsabs=1e-13,
            )[0]
            assert np.isclose(explicit, integrated, atol=3e-11, rtol=0)
            matched_rates = receiver_success(time, first, first)
            assert np.isclose(matched_rates, poisson.sf(1, first*time), atol=3e-14)

        early_time = 1e-5 / k
        abundant_reference = np.mean(np.expm1(-rates*early_time)**2)
        upper_leading = 4*k*k*(1 + correlation**2) * early_time**2
        error = abs(abundant_reference / upper_leading - 1)
        largest_relative_error = max(error, largest_relative_error)
        assert error < 4e-5

        # Exact receiver yields a physical residual Gram matrix at arbitrary time.
        distance = fields[:, None, :] - fields[None, :, :]
        gram = np.exp(-time*np.sum(distance**2, axis=2)/2)
        probabilities = [receiver_success(time, a, 2 * min(a, reference_flux))
                         for a in rho_rates]
        assert np.linalg.eigvalsh(gram - np.diag(probabilities))[0] > -1e-12
    print("96 causal timing and residual controls passed "
          f"(maximum early relative error {largest_relative_error:.3g})")


def budgeted_success(time, rate, reference_photons):
    exposure = rate * time
    if exposure <= reference_photons:
        return np.expm1(-exposure)**2
    return -np.expm1(-2*reference_photons) + 2*np.exp(-exposure)*np.expm1(-reference_photons)


def budget_checks(rng):
    for _ in range(36):
        time, rate, reference_photons = np.exp(rng.uniform(-3, 2, 3))
        expected = quad(
            lambda u: rate*np.exp(-rate*u)
            * -np.expm1(-2*min(rate*(time-u), reference_photons)),
            0, time, points=[max(0, time-reference_photons/rate)],
            epsabs=1e-13,
        )[0]
        assert np.isclose(budgeted_success(time, rate, reference_photons), expected, atol=1e-12)
    print("36 finite stored-reference timing controls passed")


def record_controls(rng):
    for _ in range(48):
        flux = rng.uniform(.05, 6)
        time = rng.uniform(.02, 2)
        efficiency = rng.uniform(0, 1)
        monitored = efficiency * flux * time
        lost = (1-efficiency) * flux * time
        # The coherent states of lost modes carry the remaining sign information.
        half_difference_of_means = np.sqrt(lost)
        loss_overlap = np.exp(-2*half_difference_of_means**2)
        cutoff = max(int(poisson.ppf(1-1e-14, monitored)), 1)
        accepted = np.arange(1, cutoff+1)
        weights = poisson.pmf(accepted, monitored)
        signs = (-1.0)**accepted
        # Each surviving count gives the same corrected sign coherence.
        observed = np.dot(weights*signs, signs*loss_overlap) / weights.sum()
        assert np.isclose((1+observed)/2, (1+np.exp(-2*lost))/2, atol=1e-14)
    print("48 corrected sign-coherence and loss controls passed")


def example():
    k = 0.5
    correlation = 0.5
    time = 1.0
    fields = field_vectors(k, correlation)
    distance = fields[:, None, :] - fields[None, :, :]
    gram = np.exp(-time*np.sum(distance**2, axis=2)/2)
    rates = np.diag(fields @ fields.T)[::2]
    for reference_flux in (0.0, 0.2, 1.5):
        success = [float(receiver_success(time, a, 2*min(a, reference_flux))) for a in rates]
        print(f"reference={reference_flux:.2f}: exact {success}, mean {np.mean(success):.8f}")
    print("Fixed-deadline common optimum", np.linalg.eigvalsh(gram)[0])


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    coherent_reference_checks(rng)
    timing_checks(rng)
    budget_checks(rng)
    record_controls(rng)
    example()
