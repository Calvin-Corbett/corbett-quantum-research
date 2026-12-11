"""Check late readout choices on the same marker and their classical-memory limits."""

import warnings
from itertools import product

import numpy as np

with warnings.catch_warnings():
    warnings.filterwarnings('ignore', message='CUDA path could not be detected.*')
    import cvxpy as cp


IDENTITY = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])
SIGNS = (1, -1, 0)


def effects(coverage, visibility, axis):
    return [coverage * (IDENTITY + s * visibility * axis) / 2 for s in (1, -1)] + [(1 - coverage) * IDENTITY]


def delayed_reader(read_rho, axis):
    path_zero, path_one = (IDENTITY + Z) / 2, (IDENTITY - Z) / 2
    control = np.kron(path_zero, IDENTITY) + np.kron(path_one, axis)
    # Reorder the state to reference A, late probe, retained memory M.
    plus_projector = (IDENTITY + X) / 2
    combined = np.kron(read_rho, plus_projector).reshape((2,)*6).transpose(0, 2, 1, 3, 5, 4).reshape(8, 8)
    unitary = np.kron(IDENTITY, control)
    evolved = unitary @ combined @ unitary.conj().T
    return [np.einsum('abcdef,eb,fc->ad', evolved.reshape((2,)*6), (IDENTITY+s*X)/2, IDENTITY)
            for s in (1, -1)]


def verify_reader_and_fixed_contexts():
    overlap = 0.6
    marginal = (IDENTITY + overlap * Z) / 2
    root = np.diag(np.sqrt(np.diag(marginal)))
    vector = root.ravel()
    marked = np.outer(vector, vector)
    for axis in (X, Z):
        effects_axis = effects(1, 1, axis)[:2]
        assemblage = delayed_reader(marked, axis)
        early_dephasing = [np.kron(IDENTITY, element) for element in effects_axis]
        dephased = sum(k @ marked @ k for k in early_dephasing)
        fixed_classical = delayed_reader(dephased, axis)
        for observed, expected, classical in zip(assemblage, effects_axis, fixed_classical, strict=True):
            np.testing.assert_allclose(observed, root @ expected.T @ root, atol=1e-12)
            np.testing.assert_allclose(observed, classical, atol=1e-12)
        np.testing.assert_allclose(sum(assemblage), marginal, atol=1e-12)
    print("Both fixed late contexts admit an exact dephased-memory control")


def parent_sdp(x_effects, z_effects):
    parent = [[cp.Variable((2, 2), symmetric=True) for _ in SIGNS] for _ in SIGNS]
    constraints = [part >> 0 for row in parent for part in row]
    for index in range(3):
        constraints.extend([x_effects[index] - sum(parent[index]) >> 0,
                            z_effects[index] - sum(row[index] for row in parent) >> 0])
    objective = sum(cp.trace(part) for row in parent for part in row) / 2
    problem = cp.Problem(cp.Maximize(objective), constraints)
    problem.solve(solver='CLARABEL', tol_gap_abs=1e-9, tol_feas=1e-9)
    assert problem.status == cp.OPTIMAL
    return problem.value


def verify_joint_boundary():
    rng = np.random.default_rng(2097)
    for eta_x, eta_z, mu_x, mu_z in rng.uniform(0.1, 1, (24, 4)):
        both = max(0, eta_x + eta_z - 1)
        demand = np.array([eta_x * (1-mu_x), eta_z * (1-mu_z)])
        components = np.maximum(both - demand, 0)
        compatible = np.linalg.norm(components) <= both
        weight = parent_sdp(effects(eta_x, mu_x, X), effects(eta_z, mu_z, Z))
        assert compatible == bool(np.isclose(weight, 1, atol=1e-7, rtol=0))
    assert np.isclose(parent_sdp(effects(0.5, 1, X), effects(0.5, 1, Z)), 1)
    assert parent_sdp(effects(0.55, 1, X), effects(0.55, 1, Z)) < 1 - 1e-5


def verify_classical_weights():
    for coverage, visibility in product((0.35, 0.5, 0.7, 0.8, 1), (0.6, 0.85, 0.95, 1)):
        predicted = min(1, 2 * (1-coverage) + 2 * coverage * (1-visibility) / (2-np.sqrt(2)))
        measured = parent_sdp(effects(coverage, visibility, X), effects(coverage, visibility, Z))
        assert np.isclose(predicted, measured, atol=1e-7, rtol=0)
    print(f"At 80% coverage, 95% visibility: maximal classical share "
          f"{parent_sdp(effects(0.8, 0.95, X), effects(0.8, 0.95, Z)):.6f}")


def verify_fixed_path_projection_model():
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    marked = np.outer(bell, bell)
    phase = np.kron(Z, IDENTITY)
    coverage = 0.8
    for fraction, compatible in ((0.7, False), (0.75, True), (0.8, True)):
        projected = (1 - fraction/2) * marked + fraction/2 * phase @ marked @ phase
        for axis, visibility in ((X, 1 - fraction), (Z, 1)):
            for state, target in zip(delayed_reader(projected, axis), effects(1, visibility, axis)[:2], strict=True):
                np.testing.assert_allclose(state, target / 2, atol=1e-12)
        weight = parent_sdp(effects(coverage, 1-fraction, X), effects(coverage, 1, Z))
        assert compatible == bool(np.isclose(weight, 1, atol=1e-7, rtol=0))
    print("Specific fixed path-projection model at 80% coverage: joint-memory boundary at 75% projection")


def main():
    verify_reader_and_fixed_contexts()
    verify_joint_boundary()
    verify_classical_weights()
    verify_fixed_path_projection_model()


if __name__ == '__main__':
    main()
