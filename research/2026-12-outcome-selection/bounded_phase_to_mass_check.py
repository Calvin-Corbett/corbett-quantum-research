"""Check bounded phase-to-position readout with simultaneous detector noise."""

from itertools import product

import numpy as np
from scipy.linalg import expm


X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
I = np.eye(2)
RNG = np.random.default_rng(251)


def peak(a, b, omega):
    mean = (a + b) / 2
    detuning = ((a - b) / 2)**2 - omega**2
    if abs(detuning) < 1e-13 * (omega**2 + mean**2):
        time = 1 / mean
    elif detuning > 0:
        q = np.sqrt(detuning)
        time = np.arctanh(q / mean) / q
    else:
        nu = np.sqrt(-detuning)
        time = np.arctan2(nu, mean) / nu
    return time, omega * np.exp(-mean * time) / np.sqrt(omega**2 + a * b)


def full_drive(a, b, omega, deadline):
    time, _ = peak(a, b, omega)
    matrix = np.array([[-a, -omega], [omega, -b]])
    return expm(matrix * min(time, deadline))[1, 0]


def tensor(operators):
    result = np.ones((1, 1))
    for operator in operators:
        result = np.kron(result, operator)
    return result


def check():
    checks = 0
    systems = [(0, 0, 1), (0.1, 0, 1), (2, 0, 1), (10, 0, 1),
               (0.02, 8, 1), (0.01, 0.6, 0.05), (0.8, 0.75, 0.2),
               (4, 1, 0.7), (1, 4, 1.5), (1.1, 2.4, 3)]
    for a, b, omega in systems:
        time, contrast = peak(a, b, omega)
        matrix = np.array([[-a, -omega], [omega, -b]])
        x, z = expm(matrix * time)[:, 0]
        assert np.isclose(z, contrast)
        assert abs(omega * x - b * z) < 1e-12
        checks += 2
        for _ in range(15):
            # Scan random controls with all three rotation axes, signs,
            # amplitudes, and holding times, including paths past the peak.
            times = RNG.uniform(0, 0.45 * time, size=10)
            controls = RNG.normal(size=(10, 3))
            controls *= omega * RNG.random((10, 1)) / np.linalg.norm(controls, axis=1)[:, None]
            state = np.array([1., 0., 0.])
            elapsed = 0.0
            for delta_t, (u_x, u_y, u_z) in zip(times, controls):
                drift = np.array([[-a, -u_z, u_y],
                                  [u_z, -a, -u_x],
                                  [-u_y, u_x, -b]])
                state = expm(delta_t * drift) @ state
                elapsed += delta_t
                assert abs(state[2]) <= full_drive(a, b, omega, elapsed) + 1e-11
                checks += 1

    for n in (2, 3, 4, 5):
        states = np.zeros((2, 2**n))
        states[:, 0] = 1 / np.sqrt(2)
        states[:, -1] = np.array([1, -1]) / np.sqrt(2)
        for _ in range(4):
            # Use physically valid adjoint readouts from a rotation followed
            # by a noisy classical relabelling, so both identity bias and
            # arbitrary transverse phases are present.
            observable = []
            for _ in range(n):
                axis = RNG.normal(size=3)
                axis /= np.linalg.norm(axis)
                low, high = np.sort(RNG.uniform(-1, 1, size=2))
                bias = (low + high) / 2
                spin = axis[0] * X + axis[1] * Y + axis[2] * Z
                observable.append(bias * I + (high - low) * spin / 2)
            total = 0.0
            for signs in product((-1, 1), repeat=n):
                effect = tensor([(I + s * obs) / 2 for s, obs in zip(signs, observable)])
                p = np.einsum("ij,jk,ik->i", states, effect, states).real
                assert min(p) >= -1e-14
                total += abs(p[0] - p[1]) / 2
            expected = abs(np.real(np.prod([obs[0, 1] for obs in observable])))
            assert np.isclose(total, expected)
            checks += 1

        # Restrict the many-site interaction and dephasing to the two
        # calibrated pointer words, and check their exact logical operators.
        p = tensor([Y] + [X] * (n - 1))
        edges = [0, 2**n - 1]
        assert np.allclose(p[np.ix_(edges, edges)], Y)
        for k in range(n):
            z = tensor([Z if k == i else I for i in range(n)])
            assert np.allclose(z[np.ix_(edges, edges)], Z)
            checks += 1

        for _ in range(6):
            bits = RNG.integers(0, 2, size=n)
            signs = 1 - 2 * bits
            patterns = RNG.normal(size=(3, n))
            noise_covariance = 2 * patterns.T @ patterns
            word = int("".join(map(str, bits)), 2)
            complement = 2**n - 1 - word
            actual_rate = 0.0
            for row in patterns:
                diagonal_terms = sum(weight * tensor([Z if k == i else I
                                                        for i in range(n)])
                                     for k, weight in enumerate(row))
                actual_rate += abs(diagonal_terms[word, word] -
                                   diagonal_terms[complement, complement])**2 / 2
            assert np.isclose(actual_rate, signs @ noise_covariance @ signs)
            checks += 1

    common_noise = np.ones((4, 4))
    alternating = np.array([1, -1, 1, -1])
    assert alternating @ common_noise @ alternating == 0
    assert np.isclose(peak(0, 0, 1)[1], 1)
    checks += 2

    local = peak(2, 0, 1)[1]**4
    joint = peak(8, 0, 1)[1]
    assert joint > local
    checks += 1
    print(f"Four cells with gamma/Omega = 2: local contrast {local:.6f}, "
          f"collective contrast {joint:.6f}.")
    print(f"{checks} checks passed (bounded drives, readout bias, and joint coupling).")


if __name__ == "__main__":
    check()
