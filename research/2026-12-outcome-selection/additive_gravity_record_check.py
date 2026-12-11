"""Check finite-time exact record bounds for additive gravitational dephasing."""

import itertools

import cvxpy as cp
import mpmath as mp
import numpy as np


def labels(bits):
    return np.array(list(itertools.product((-1, 1), repeat=bits)))


def rate_matrix(covariance):
    signs = labels(len(covariance))
    difference = signs[:, None, :] - signs[None, :, :]
    return np.einsum("abi,ij,abj->ab", difference, covariance, difference) / 2


def short_time_coefficient(covariance):
    bits = len(covariance)
    return 2**bits * sum(
        np.prod(covariance[range(bits), permutation])
        for permutation in itertools.permutations(range(bits))
    )


def gram_eigenpair(rates, time):
    gram = mp.matrix([[mp.exp(-time * mp.mpf(x)) for x in row] for row in rates])
    values, vectors = mp.eigsy(gram)
    smallest = values[0]
    uniform_upper = smallest / (len(rates) * min(vectors[i, 0]**2 for i in range(len(rates))))
    return smallest, uniform_upper


def random_covariance(bits, rng):
    factor = rng.normal(size=(bits, bits))
    raw = factor @ factor.T / bits + 0.5 * np.eye(bits)
    normalized = raw / np.sqrt(np.outer(raw.diagonal(), raw.diagonal()))
    spread = rng.uniform(0.28, 0.64, size=bits)
    return normalized * np.outer(spread, spread)


def verify_short_times(rng):
    mp.mp.dps = 65
    largest_error = 0
    for bits in range(1, 6):
        for _ in range(12):
            covariance = random_covariance(bits, rng)
            # Use exact high-precision subtraction of frozen covariance entries.
            signs = labels(bits)
            frozen = mp.matrix([[mp.mpf(float(x)) for x in row] for row in covariance])
            rates = []
            for a in signs:
                row = []
                for b in signs:
                    difference = mp.matrix([int(x) for x in a - b])
                    row.append((difference.T * frozen * difference)[0] / 2)
                rates.append(row)
            time = mp.mpf("0.00001")
            expected = short_time_coefficient(covariance) * time**bits
            lower, upper = gram_eigenpair(rates, time)
            error = max(float(abs(lower / expected - 1)), float(abs(upper / expected - 1)))
            assert error < 2e-4, (bits, covariance, error)
            largest_error = max(error, largest_error)
    print(f"60 high-precision asymptotic checks passed (maximum relative error {largest_error:.3g})")


def verify_finite_time_instruments(rng):
    for _ in range(42):
        bits = int(rng.integers(1, 4))
        covariance = random_covariance(bits, rng)
        time = rng.uniform(0.5, 3.0)
        gram = np.exp(-time * rate_matrix(covariance))
        diagonal, vectors = np.linalg.eigh(gram)
        smallest = diagonal[0]
        upper = smallest / (len(gram) * np.min(vectors[:, 0]**2))
        success = cp.Variable(len(gram), nonneg=True)
        problem = cp.Problem(cp.Maximize(cp.sum(success) / len(gram)),
                             [gram - cp.diag(success) >> 0])
        best = problem.solve(solver="CLARABEL")
        assert smallest - 2e-7 <= best <= upper + 2e-7
        assert np.linalg.eigvalsh(gram - np.diag(success.value))[0] > -2e-7
        # The constructive residual is a Gram matrix of diagonal Kraus operators.
        residual = gram - smallest * np.eye(len(gram))
        values, basis = np.linalg.eigh(residual)
        amplitudes = basis * np.sqrt(np.maximum(values, 0))
        assert np.allclose(amplitudes @ amplitudes.T + smallest * np.eye(len(gram)), gram)
    print("42 independent finite-time instrument optimizations passed")


def verify_physical_controls():
    signs = labels(2)
    phase = signs[:, 0] * signs[:, 1]
    orthogonal = np.column_stack((signs, phase))
    for index in range(1, 25):
        r = (index - 12) / 12
        covariance = np.array([[0.4, 0.4 * r], [0.4 * r, 0.4]])
        # Both explicit jump instruments have the same unread dephasing.
        base_rates = rate_matrix(covariance)
        parity_jumps = [
            np.sqrt(0.2 * (1+r)) * (signs[:, 0]+signs[:, 1]),
            np.sqrt(0.2 * (1-r)) * (signs[:, 0]-signs[:, 1]),
        ]
        local_jumps = [
            np.sqrt(0.8 * (1-abs(r))) * (signs[:, k] == label)
            for k in range(2) for label in (-1, 1)
        ]
        common = np.sqrt(0.4 * abs(r)) * (signs[:, 0] + np.sign(r)*signs[:, 1])
        for operators in (parity_jumps, local_jumps + [common]):
            rates = sum((operator[:, None] - operator[None, :])**2 / 2
                        for operator in operators)
            assert np.allclose(rates, base_rates)
        # A shared parity displacement is an independent physical contrast in this control.
        epsilon = 1e-3 * index
        metric = np.zeros((3, 3))
        metric[:2, :2] = covariance
        metric[2, 2] = epsilon**2
        diff = orthogonal[:, None, :] - orthogonal[None, :, :]
        rates = np.einsum("abi,ij,abj->ab", diff, metric, diff) / 2
        centered = np.eye(4) - np.ones((4, 4)) / 4
        projected = orthogonal.T @ (-centered @ rates @ centered) @ orthogonal / 4
        assert np.allclose(projected, 4 * metric)
    independent = np.diag([0.23, 0.45, 0.32])
    for time in np.linspace(.01, 3, 21):
        gram = np.exp(-time * rate_matrix(independent))
        from_clocks = np.prod(-np.expm1(-2*time*independent.diagonal()))
        assert np.isclose(np.linalg.eigvalsh(gram)[0], from_clocks, rtol=2e-9, atol=1e-14)
    coincident = np.full((2, 2), 0.4)
    gram = np.exp(-rate_matrix(coincident))
    assert np.array_equal(gram[1], gram[2])
    assert np.linalg.eigvalsh(gram)[0] < 1e-14
    print("24 parity and local jump controls, 21 independent-clock controls and a degeneracy passed")


def verify_shared_translation():
    radial, radial_weights = np.polynomial.hermite.hermgauss(40)
    cosine, angular_weights = np.polynomial.legendre.leggauss(48)
    axial_wave_number = np.outer(radial, cosine)
    weights = np.outer(radial_weights, angular_weights) / (2 * np.pi)
    for a in (1e-5, 1e-4, 1e-3, 0.01, 0.1, 0.3, 1):
        for b in (1e-5, 1e-3, 0.1, 0.7):
            actual = np.sum(weights * np.sin(a*axial_wave_number)**2
                                   * np.sin(b*axial_wave_number)**2)
            limit = 3 * a**2 * b**2 / (20 * np.sqrt(np.pi))
            assert 0 < actual <= limit * (1 + 1e-12)
            if max(a, b) <= 1e-3:
                assert abs(actual / limit - 1) < 2e-6
    print("28 shared-displacement kernel controls passed")


def example():
    for correlation in (0, 0.5, 0.9):
        covariance = np.array([[0.5, correlation/2], [correlation/2, 0.5]])
        gram = np.exp(-0.01 * rate_matrix(covariance))
        common = np.linalg.eigvalsh(gram)[0]
        single = -np.expm1(-0.01)
        print(f"r={correlation:.1f}, single={single:.8g}, joint={common:.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    verify_short_times(rng)
    verify_finite_time_instruments(rng)
    verify_physical_controls()
    verify_shared_translation()
    example()
