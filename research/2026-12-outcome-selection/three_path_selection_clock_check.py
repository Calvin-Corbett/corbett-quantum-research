"""Check the finite-interval and continuous bounds on sharp three-path jumps."""

import numpy as np


def zero_sum_basis(size):
    """Columns are an orthonormal basis perpendicular to the all-ones vector."""
    contrasts = np.eye(size)[:, :-1] - np.eye(size)[:, -1, None]
    return np.linalg.qr(contrasts)[0]


def compressed(matrix):
    basis = zero_sum_basis(len(matrix))
    return basis.conj().T @ matrix @ basis


def collapse_generator(rates):
    rates = np.asarray(rates)
    return np.diag(rates) - (rates[:, None] + rates[None, :]) / 2


def ordinary_generator(couplings, phases):
    gram = couplings @ couplings.conj().T
    norms = gram.diagonal().real
    return gram - (norms[:, None] + norms[None, :]) / 2 + 1j * (phases[:, None] - phases)


def check_decomposition():
    random = np.random.default_rng(20261210)
    for size in (3, 4, 5):
        for _ in range(12):
            couplings = random.normal(size=(size, 3)) + 1j * random.normal(size=(size, 3))
            phases = random.uniform(-1, 1, size)
            ordinary = ordinary_generator(couplings, phases)
            rates = random.uniform(0, 1, size)
            measured = ordinary + collapse_generator(rates)
            remaining = compressed(measured - np.diag(rates))
            np.testing.assert_allclose(remaining, compressed(ordinary), atol=4e-14)

            duration = 0.13
            interval = np.exp(duration * measured)
            clean = np.exp(duration * ordinary)
            survival = np.exp(-duration * rates / 2)
            declared = 1 - survival**2
            np.testing.assert_allclose(interval,
                                       survival[:, None] * clean * survival + np.diag(declared),
                                       atol=1e-13)
            assert np.linalg.eigvalsh(interval - np.diag(declared))[0] >= -1e-13

            common = np.linalg.eigvalsh(interval)[0]
            assert np.linalg.eigvalsh(interval - (common + 1e-5) * np.eye(size))[0] < -1e-6
            local = np.linalg.eigvalsh(compressed(measured))[0]
            removed = measured - collapse_generator(np.full(size, local + 1e-4))
            assert np.linalg.eigvalsh(compressed(removed))[0] < -5e-5


def arm_filter(correlation, transmissions, phases):
    amplitudes = np.sqrt(transmissions) * np.exp(1j * phases) / np.sqrt(len(transmissions))
    unnormalized = amplitudes[:, None] * correlation * amplitudes.conj()
    return unnormalized / np.trace(unnormalized)


def normalized_correlation(state):
    populations = state.diagonal().real
    return state / np.sqrt(populations[:, None] * populations)


def one_field_benchmark():
    coordinates = np.array([[-1.0], [0.0], [1.0]])
    phase_noise = ordinary_generator(coordinates, np.zeros(3))
    np.testing.assert_allclose(np.linalg.eigvalsh(compressed(phase_noise)), [0, 2], atol=1e-14)
    contrast = np.array([1, -2, 1]) / np.sqrt(6)
    np.testing.assert_allclose(contrast @ phase_noise @ contrast, 0, atol=1e-14)
    np.testing.assert_allclose(contrast**2, [1 / 6, 4 / 6, 1 / 6])
    assert np.all(phase_noise[np.triu_indices(3, 1)] < 0)

    background = 0.12
    injected = collapse_generator(np.full(3, background))
    measured = phase_noise + injected
    np.testing.assert_allclose(np.linalg.eigvalsh(compressed(measured))[0], background, atol=1e-14)

    print("bin width     max common probability    accumulated hazard (unit duration)")
    old = 1.0
    for divisions in (5, 20, 100, 500, 2000):
        step = 1 / divisions
        interval = np.exp(phase_noise * step)
        maximum = np.linalg.eigvalsh(interval)[0]
        inner = np.exp(-2 * step)
        stable_formula = 2 * np.expm1(-step)**2 / (2 + inner + np.sqrt(inner**2 + 8 * np.exp(-step)))
        np.testing.assert_allclose(maximum, stable_formula, atol=1e-15, rtol=1e-8)
        accumulated = -divisions * np.log1p(-maximum)
        assert accumulated < old
        old = accumulated
        print(f"{step:9.5f} {maximum:24.9f} {accumulated:35.9f}")
    np.testing.assert_allclose(old / (1 / 2000), 1 / 3, rtol=1e-3)

    start = normalized_correlation(arm_filter(np.exp(measured * 0.17),
                                              np.array([0.2, 0.83, 0.12]),
                                              np.array([0.3, 2.2, -0.8])))
    end = normalized_correlation(arm_filter(np.exp(measured * 0.47),
                                            np.array([0.77, 0.15, 0.5]),
                                            np.array([3.3, -0.2, 1.7])))
    np.testing.assert_allclose(np.linalg.eigvalsh(end / start),
                               np.linalg.eigvalsh(np.exp(measured * 0.30)), atol=1e-13)
    revival = np.exp(-phase_noise * 0.30)
    assert np.linalg.eigvalsh(revival)[0] < 0
    return phase_noise


def counting_example(generator):
    shots = 1_000_000
    confidence_failure = 0.05
    duration = 0.20
    interval = np.exp(generator * duration)
    estimate = np.eye(3, dtype=complex)
    rng = np.random.default_rng(20261210)
    for i, j in zip(*np.triu_indices(3, 1)):
        truth = np.array([interval[i, j].real, interval[i, j].imag])
        observations = 2 * rng.binomial(shots, (1 + truth) / 2) / shots - 1
        estimate[i, j] = observations[0] + 1j * observations[1]
        estimate[j, i] = estimate[i, j].conjugate()
    coordinate_error = np.sqrt(2 * np.log(12 / confidence_failure) / shots)
    spectral_error = 2 * np.sqrt(2) * coordinate_error
    confidence_limit = min(1.0, np.linalg.eigvalsh(estimate)[0] + spectral_error)
    actual_limit = np.linalg.eigvalsh(interval)[0]
    pair_limit = 1 - max(abs(interval[np.triu_indices(3, 1)]))
    assert actual_limit < confidence_limit < pair_limit
    print(f"simulated finite-shot ceiling {confidence_limit:.8f}, exact ceiling {actual_limit:.8f}, "
          f"best two-arm ceiling {pair_limit:.8f}")


def published_fit():
    # Yurtalan et al., supplementary text following Eq. (S2). Units are microseconds.
    fitted_inverse_times = np.array([[0, 0.2041, 0.1818],
                                     [0.2041, 0, 0.2381],
                                     [0.1818, 0.2381, 0]])
    gaussian = -(fitted_inverse_times**2)
    coefficients = np.linalg.eigvalsh(compressed(gaussian))
    assert coefficients[0] > 0
    print(f"published Gaussian fit compressed coefficients {coefficients[0]:.8f}, "
          f"{coefficients[1]:.8f} per microsecond squared")
    for duration in (0.5, 1.0, 2.0):
        trajectory_bound = -np.expm1(-coefficients[0] * duration**2)
        snapshot_bound = np.linalg.eigvalsh(np.exp(gaussian * duration**2))[0]
        assert trajectory_bound <= snapshot_bound + 1e-13
        print(f"at {duration:.1f} microseconds, model-fit clock cap {trajectory_bound:.8f}, "
              f"single-time cap {snapshot_bound:.8f}")


def main():
    check_decomposition()
    generator = one_field_benchmark()
    counting_example(generator)
    published_fit()


if __name__ == "__main__":
    main()
