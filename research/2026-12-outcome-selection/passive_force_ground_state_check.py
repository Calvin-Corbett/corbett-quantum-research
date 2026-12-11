"""Compare passive quantum work and a prescribed rotating-position force."""

import numpy as np
from scipy.integrate import solve_ivp
from scipy.special import eval_hermitenorm, factorial, roots_hermitenorm, roots_laguerre


GAIN = 4.0
SENSOR_FREQUENCY = 1.0
SOURCE_FREQUENCY = 1.3
DISTANCE = 4.0
SMEAR = 3.0
GATE_AREA = 0.5
GATE_VARIATION = 2.0


def gate(u):
    return np.sin(np.pi * u) ** 2


def gate_derivative(u):
    return np.pi * np.sin(2 * np.pi * u)


def force_factor(radius_squared, z):
    """Normalize the softened transverse Newton force to magnitude at most one."""
    return 1.5 * np.sqrt(3) * SMEAR**2 / (radius_squared + (DISTANCE - z) ** 2 + SMEAR**2) ** 1.5


def force_ensemble():
    radial, radial_weights = roots_laguerre(10)
    axial, axial_weights = roots_hermitenorm(10)
    phase = 2 * np.pi * np.arange(12) / 12
    radius = np.sqrt(2 * radial[:, None, None])
    z = axial[None, :, None]
    amplitude = np.broadcast_to(radius * force_factor(radius**2, z), (10, 10, 12))
    angle = np.broadcast_to(phase[None, None, :], amplitude.shape)
    weights = radial_weights[:, None, None] * axial_weights[None, :, None]
    weights = np.broadcast_to(weights, amplitude.shape) / (12 * np.sqrt(2 * np.pi))
    np.testing.assert_allclose(weights.sum(), 1.0, atol=1e-14)
    assert amplitude.max() <= 1.0
    return amplitude.ravel(), angle.ravel(), weights.ravel()


def direct_force_probabilities(duration, ensemble):
    amplitude, angle, weights = ensemble
    initial = np.zeros((2, 2, len(weights)), dtype=complex)
    initial[:, 0, :] = 1.0
    static = amplitude * np.cos(angle)

    def rhs(u, state):
        state = state.reshape(initial.shape)
        phase = SENSOR_FREQUENCY * duration * u
        rotating = amplitude * np.cos(phase + angle)
        drive = GAIN * gate(u) * np.stack((rotating, static))
        lower = -1j * drive * np.exp(-1j * phase) * state[:, 1]
        upper = -1j * drive * np.exp(1j * phase) * state[:, 0]
        return np.stack((lower, upper), axis=1).ravel()

    result = solve_ivp(rhs, (0, 1), initial.ravel(), method="DOP853",
                       rtol=3e-9, atol=3e-11, t_eval=[1])
    assert result.success
    final = result.y[:, -1].reshape(initial.shape)
    np.testing.assert_allclose(np.sum(np.abs(final) ** 2, axis=1), 1, atol=3e-8)
    return np.abs(final[:, 1]) ** 2 @ weights


def quantum_force_matrix(levels):
    """Project the same bounded force into a tensor harmonic eigenbasis."""
    points, weights = roots_hermitenorm(16)
    weights /= np.sqrt(2 * np.pi)
    x, y, z = np.meshgrid(points, points, points, indexing="ij")
    force = x * force_factor(x**2 + y**2, z)
    polynomials = np.array([eval_hermitenorm(i, points) / np.sqrt(factorial(i))
                            for i in range(levels)])
    weighted = polynomials * np.sqrt(weights)
    basis = np.kron(np.kron(weighted, weighted), weighted)
    matrix = (basis * force.ravel()) @ basis.T
    assert np.linalg.norm(matrix, 2) <= 1.0
    occupation = np.indices((levels,) * 3).sum(axis=0).ravel()
    energies = SOURCE_FREQUENCY * occupation
    return matrix, np.stack((energies, SENSOR_FREQUENCY + energies))


def quantum_probability_and_work(duration, source):
    force, energies = source
    initial = np.zeros(energies.size + 1, dtype=complex)
    initial[0] = 1.0

    def rhs(u, extended):
        phases = np.exp(-1j * duration * u * energies)
        lab = phases * extended[:-1].reshape(energies.shape)
        transverse = lab[::-1] @ force.T
        field_expectation = np.vdot(lab, transverse).real
        work_rate = GAIN / duration * gate_derivative(u) * field_expectation
        wave_rate = -1j * GAIN * gate(u) * phases.conj() * transverse
        return np.append(wave_rate.ravel(), work_rate)

    result = solve_ivp(rhs, (0, 1), initial, method="DOP853",
                       rtol=3e-9, atol=3e-11, t_eval=[1])
    assert result.success
    population = np.abs(result.y[:-1, -1].reshape(energies.shape)) ** 2
    actual_work = result.y[-1, -1].real
    final_work = (population * energies).sum()
    np.testing.assert_allclose(population.sum(), 1, atol=2e-8)
    np.testing.assert_allclose(final_work, actual_work, atol=3e-9)
    probability = population[1, :].sum()
    assert SENSOR_FREQUENCY * probability <= actual_work + 3e-9
    return probability, actual_work


def main():
    ensemble = force_ensemble()
    amplitude, _, weights = ensemble
    asymptotic = np.sin(GAIN * amplitude * GATE_AREA / 2) ** 2 @ weights
    source = quantum_force_matrix(4)
    print(f"resonant limiting excitation {asymptotic:.9f}")
    print("duration   rotating     static      quantum      work bound (probability)")
    convergence = []
    for duration in (8, 16, 32, 64, 128, 256, 512):
        rotating, static = direct_force_probabilities(duration, ensemble)
        quantum, work = quantum_probability_and_work(duration, source)
        work_bound = GAIN * GATE_VARIATION / (duration * SENSOR_FREQUENCY)
        assert max(quantum, static) <= work_bound + 3e-9
        assert work <= SENSOR_FREQUENCY * work_bound + 3e-9
        convergence.append(abs(rotating - asymptotic))
        print(f"{duration:8d}   {rotating:.8f}   {static:.3e}   {quantum:.3e}   {work_bound:.6f}")
    assert convergence[-1] < 2e-5
    assert rotating > 3 * work_bound

    wider_probability, wider_work = quantum_probability_and_work(16, quantum_force_matrix(5))
    narrow_probability, narrow_work = quantum_probability_and_work(16, source)
    np.testing.assert_allclose([narrow_probability, narrow_work],
                               [wider_probability, wider_work], rtol=0.02, atol=1e-8)


if __name__ == "__main__":
    main()
