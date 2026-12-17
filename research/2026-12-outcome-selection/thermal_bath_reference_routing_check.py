"""Check purified thermal attenuation, reference routing and return fidelity."""

from math import cos, expm1, sin, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import expm


def operator_coefficients(occupations, signal_weights):
    # Vacuum inputs ordered as meter, meter idler, bath, bath idler, tap.
    signal = np.zeros((2, 5))
    idlers = []
    for index, (occupation, weight) in enumerate(zip(occupations, signal_weights, strict=True)):
        pair = 2 * index
        signal[0, pair] = sqrt(weight * (occupation + 1))
        signal[1, pair + 1] = sqrt(weight * occupation)
        idler = np.zeros_like(signal)
        idler[0, pair + 1] = sqrt(occupation + 1)
        idler[1, pair] = sqrt(occupation)
        idlers.append(idler)
    return signal, np.array(idlers)


def retained_reference(idlers, mode, efficiency):
    reference = sqrt(efficiency) * np.einsum("i,ijk->jk", mode, idlers)
    reference[0, -1] = sqrt(1 - efficiency)
    return reference


def covariance(*modes):
    quadratures = np.array([row for annihilator, creator in modes
                            for row in (annihilator + creator, -1j * (annihilator - creator))])
    return (quadratures @ quadratures.conj().T).real


def support_eigenvalues(signal, reference, occupations, signal_weights, mode, efficiency):
    cov = covariance(signal, reference)
    symplectic = np.kron(np.eye(2), [[0, 1], [-1, 0]])
    matrix = cov + 1j * symplectic
    found = np.linalg.eigvalsh(matrix)
    total = np.dot(signal_weights, occupations)
    reference_mean = efficiency * np.dot(mode**2, occupations)
    cross = sqrt(efficiency) * np.dot(mode, np.sqrt(signal_weights * occupations * (occupations + 1)))
    factors = [(total + 1) * reference_mean - cross**2, total * (reference_mean + 1) - cross**2]
    assert_allclose(np.linalg.det(matrix).real, 16 * np.prod(factors), atol=4e-12)
    return found


def check_routes(occupations, signal_weights, show=False):
    signal, idlers = operator_coefficients(occupations, signal_weights)
    robust = np.sqrt(signal_weights * (occupations + 1) / occupations)
    weight = 1 / np.linalg.norm(robust)
    robust *= weight
    other = np.sqrt(signal_weights * occupations / (occupations + 1))
    other /= np.linalg.norm(other)
    detuned = np.array([cos(0.05), -sin(0.05)]) @ np.array([robust, [robust[1], -robust[0]]])
    efficiency = 0.6
    for capture in (0.05, efficiency, 1.0):
        reference = retained_reference(idlers, robust, capture)
        coefficient = sqrt(capture) * weight
        normalizer = sqrt(1 - coefficient**2)
        d = (reference - coefficient * signal[::-1]) / normalizer
        remaining = (signal - coefficient * reference[::-1]) / normalizer
        assert_allclose(d[1], 0, atol=1e-13)
        assert_allclose(covariance(d), np.eye(2), atol=1e-13)
        assert_allclose(covariance(d, remaining)[:2, 2:], 0, atol=1e-13)
        found = support_eigenvalues(signal, reference, occupations, signal_weights, robust, capture)
        assert_allclose(found[0], 0, atol=1e-13)

    for mode in (np.array([1, 0]), np.array([0, 1]), detuned, other):
        routed = retained_reference(idlers, mode, efficiency)
        found = support_eigenvalues(signal, routed, occupations, signal_weights, mode, efficiency)
        assert found[0] > 1e-6
    second_route = retained_reference(idlers, other, 1)
    found = support_eigenvalues(signal, second_route, occupations, signal_weights, other, 1)
    assert_allclose(found[0], 0, atol=1e-13)

    detuned_reference = retained_reference(idlers, detuned, efficiency)
    coefficient = sqrt(efficiency) * weight
    faulty = (detuned_reference - coefficient * signal[::-1]) / sqrt(1 - coefficient**2)
    occupation = np.linalg.norm(faulty[1])**2
    expected = efficiency * np.dot(occupations, (detuned - robust)**2) / (1 - coefficient**2)
    assert_allclose(occupation, expected, atol=1e-13)
    assert_allclose(covariance(faulty), (1 + 2 * expected) * np.eye(2), atol=1e-13)
    q = -expm1(-2 * (0.45 * coefficient)**2 / (1 - coefficient**2))
    if show:
        print(f"loss-tolerant reference vector: ({robust[0]:.9f}, {robust[1]:.9f})")
        print(f"exact-report probability from decoded vacuum mode: {q:.9f}")
        print(f"false-click probability at 0.05-rad misrouting: {occupation / (1 + occupation):.9f}")
        print(f"projection-at-mark Bell fidelity ceiling: {1 - q / 2:.9f}")
    return q


def check_force_return(q):
    dimension = 20
    lowering = np.diag(np.sqrt(np.arange(1, dimension)), 1)
    push = expm(0.45 * (lowering.T - lowering))
    reverse = push.T
    thermal = 0.3**np.arange(dimension)
    thermal = np.diag(thermal / thermal.sum())
    blocks = [[p @ thermal @ r.T / 2 for r in (push, reverse)] for p in (push, reverse)]
    source_ops = (reverse, push)
    restored = np.array([[np.trace(source_ops[i] @ blocks[i][j] @ source_ops[j].T)
                          for j in range(2)] for i in range(2)])
    assert_allclose(restored, np.ones((2, 2)) / 2, atol=1e-13)
    selected = restored * np.array([[1, 1 - q], [1 - q, 1]])
    assert_allclose(selected.sum() / 2, 1 - q / 2, atol=1e-13)
    print(f"ordinary Bell recovery after explicit force inverse: {restored.sum() / 2:.9f}")


if __name__ == "__main__":
    q = check_routes(np.array([1.0, 4.0]), np.array([0.6, 0.4]), show=True)
    check_routes(np.array([3.4, 0.7]), np.array([0.2, 0.8]))
    check_force_return(q)
    print("All thermal bath reference routing checks passed.")
