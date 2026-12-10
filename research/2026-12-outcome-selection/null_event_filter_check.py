"""Check no-event filtering for an outcome-dependent first-click rule."""

import numpy as np


Z = np.diag([1.0, -1.0])
BASIS = np.eye(2)
HADAMARD = np.array([[1, 1], [1, -1]], dtype=float) / np.sqrt(2)
FIGURE_3A_CIRCLES = np.array([
    [539, 227], [647, 245], [774, 282], [851, 311],
    [894, 328], [949, 350], [972, 393],
], dtype=float)


def density(state):
    return np.outer(state, state.conj())


def assignment_without_filter(rho, d):
    p = np.diag(rho).real
    return (1 - np.dot(d, p)) * rho + np.diag(d * p)


def filters(d, basis):
    null = (basis * np.sqrt(1 - d)) @ basis.conj().T
    jumps = [np.sqrt(prob) * density(vector) for prob, vector in zip(d, basis.T)]
    return [null, *jumps]


def apply_unread(rho, operators):
    return sum(operator @ rho @ operator.conj().T for operator in operators)


def remote_steering_checks(rng, count):
    for _ in range(count):
        d = rng.uniform(size=2)
        plain = [
            sum(assignment_without_filter(density(state), d) for state in basis.T) / 2
            for basis in (BASIS, HADAMARD)
        ]
        assert np.allclose(np.trace(Z @ (plain[1] - plain[0])), (d[0] - d[1]) / 2)
        repaired = [
            sum(apply_unread(density(state), filters(d, BASIS)) for state in basis.T) / 2
            for basis in (BASIS, HADAMARD)
        ]
        assert np.allclose(repaired[0], repaired[1])
        assert np.allclose(repaired[0], BASIS / 2)


def generate_basis(rng, size):
    matrix = rng.normal(size=(size, size)) + 1j * rng.normal(size=(size, size))
    return np.linalg.qr(matrix)[0]


def commuting_record_checks(rng, count):
    for _ in range(count):
        source = rng.normal(size=4) + 1j * rng.normal(size=4)
        source /= np.linalg.norm(source)
        a = filters(rng.uniform(size=2), generate_basis(rng, 2))
        b = filters(rng.uniform(size=2), generate_basis(rng, 2))
        a = [np.kron(op, BASIS) for op in a]
        b = [np.kron(BASIS, op) for op in b]
        lhs = np.array([[np.linalg.norm(op_b @ op_a @ source)**2
                         for op_b in b] for op_a in a])
        rhs = np.array([[np.linalg.norm(op_a @ op_b @ source)**2
                         for op_b in b] for op_a in a])
        assert np.allclose(lhs, rhs)
        assert np.allclose(lhs.sum(axis=1), [np.linalg.norm(op @ source)**2 for op in a])
        assert np.allclose(lhs.sum(axis=0), [np.linalg.norm(op @ source)**2 for op in b])


def continuous_filter_checks(rng, count):
    for _ in range(count):
        dimension = int(rng.integers(2, 7))
        scale, rate = rng.uniform(.1, 1, size=(2, dimension))
        early, late = sorted(rng.uniform(0, 4, size=2))
        d1 = scale * (1 - np.exp(-rate * early))
        d2 = scale * (1 - np.exp(-rate * late))
        coordinate = generate_basis(rng, dimension)
        p = rng.dirichlet(np.ones(dimension))
        source = coordinate @ np.sqrt(p)
        null_early = filters(d1, coordinate)[0]
        null_late = filters(d2, coordinate)[0]
        relative_sharp = (d2 - d1) / (1 - d1)
        steps = filters(relative_sharp, coordinate)
        prefix = steps[0] @ null_early
        assert np.allclose(prefix, null_late)
        norm = sum(np.linalg.norm(op @ null_early @ source)**2 for op in steps)
        assert np.allclose(norm, np.dot(p, 1-d1))
        norm_click_interval = sum(np.linalg.norm(op @ null_early @ source)**2
                                  for op in steps[1:])
        assert np.allclose(norm_click_interval, np.dot(p, d2-d1))
        clicked_by_end = np.dot(p, d2)
        repaired = apply_unread(density(source), filters(d2, coordinate))
        assert np.allclose(np.diag(coordinate.conj().T @ repaired @ coordinate), p)
        assert np.allclose(np.linalg.norm(null_late @ source)**2, 1-clicked_by_end)


def published_figure():
    # Page 2, fourfold render of PDF rectangle (34, 452, 294, 585) in top-left points.
    p = (FIGURE_3A_CIRCLES[:, 0] - 148.5) / (1004.0 - 148.5)
    theta_over_pi = (422.5 - FIGURE_3A_CIRCLES[:, 1]) / (4 * (422.5 - 311.0))
    initial_angle = .53
    theory = 2 * np.arctan(np.sqrt(1-p) * np.tan(initial_angle*np.pi/2)) / np.pi
    unfiltered_rms = np.linalg.norm(theta_over_pi - initial_angle) / np.sqrt(len(p))
    filter_rms = np.linalg.norm(theta_over_pi - theory) / np.sqrt(len(p))
    print("Katz Fig. 3A approximate p, observed angle/pi, filter prediction:")
    for values in zip(p, theta_over_pi, theory):
        print("  {:.3f}  {:.3f}  {:.3f}".format(*values))
    print(f"Approximate residual RMS in angle/pi: {filter_rms:.4f} filtered, "
          f"{unfiltered_rms:.4f} unchanged")


def main():
    rng = np.random.default_rng(20261210)
    remote_steering_checks(rng, 384)
    commuting_record_checks(rng, 240)
    continuous_filter_checks(rng, 216)
    print("384 steering, 240 spacelike composition, 216 time-splitting checks passed")
    published_figure()


if __name__ == "__main__":
    main()
