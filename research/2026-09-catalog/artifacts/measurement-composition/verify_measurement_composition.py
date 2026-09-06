"""Numerical checks of the accompanying working proof; not a proof or priority claim.

Run: python3 verify_measurement_composition.py
Requires Python 3, NumPy, and SciPy. Writes JSON next to this script.
"""
from pathlib import Path
import json
import numpy as np
from scipy.linalg import expm, polar

RNG = np.random.default_rng(20260905)
TOL = 2e-10


def norm(x):
    return float(np.linalg.norm(x, 2))


def proj(x):
    return np.outer(x, x.conj())


def entropy(rho):
    values = np.linalg.eigvalsh((rho + rho.conj().T) / 2)
    values = values[values > 1e-14]
    return float(-np.sum(values * np.log(values)))


def binary_entropy(x):
    return 0.0 if x == 0 or x == 1 else float(-x*np.log(x)-(1-x)*np.log1p(-x))


def haar(n):
    q, r = np.linalg.qr(RNG.normal(size=(n, n)) + 1j*RNG.normal(size=(n, n)))
    return q @ np.diag(np.diag(r) / np.abs(np.diag(r)))


def reflection_case(m, theta):
    eye = np.eye(m, dtype=complex)
    s = np.ones(m) / np.sqrt(m)
    r = eye + np.expm1(1j*theta)*proj(s)
    e0, e1 = np.eye(2)
    u = np.kron(eye, proj(e0)) + np.kron(r, proj(e1))
    z = 1 + np.expm1(1j*theta)/m
    eta = (1-abs(z))/2
    phi = (eye + np.exp(-1j*np.angle(z))*r) / np.sqrt(2+2*abs(z))
    residuals = {"unitarity": norm(u.conj().T@u-np.eye(2*m))}
    entropy_residual = 0.0
    projection_residual = 0.0
    for i in range(m):
        p = proj(eye[:, i])
        q = u @ np.kron(p, np.eye(2)) @ u.conj().T
        projection_residual = max(projection_residual, abs(norm(q-np.kron(proj(phi[:, i]), np.eye(2)))**2-eta))
        for weight in [0.0, 0.1, 0.3, 0.5, 0.8, 1.0]:
            rho = weight*p + (1-weight)*r@p@r.conj().T
            actual = entropy(rho)
            assert actual <= binary_entropy(eta) + TOL
            if weight == 0.5:
                entropy_residual = max(entropy_residual, abs(actual-binary_entropy(eta)))
    residuals["entropy_identity"] = entropy_residual
    residuals["single_projection_identity"] = projection_residual
    x = np.array([[0, 1], [1, 0]])
    coarse = []
    for k in sorted({1, m//2, m-1}):
        p = np.diag([1.0]*k + [0.0]*(m-k))
        q = u @ np.kron(p, np.eye(2)) @ u.conj().T
        actual = norm(q@np.kron(eye, x)-np.kron(eye, x)@q)
        expected = 2*abs(np.sin(theta/2))*np.sqrt((k/m)*(1-k/m))
        assert abs(actual-expected) < TOL
        coarse.append({"group_size": k, "commutator_norm": actual, "formula": float(expected)})
    # A concrete comparator. The universal lower bound is proved in the note,
    # not certified by fitting a finite set of controlled unitaries.
    r_half = eye + np.expm1(1j*theta/2)*proj(s)
    comparator_distance = norm(u-np.kron(r_half, np.eye(2)))
    lower = abs(np.sin(theta/2))/2
    assert comparator_distance + TOL >= lower
    residuals["comparator_identity"] = abs(comparator_distance-2*abs(np.sin(theta/4)))
    gram_min = float(np.linalg.eigvalsh(phi.conj().T@phi)[0])
    if abs(theta-np.pi) < 1e-12:
        residuals["dependent_targets_at_pi"] = abs(gram_min)
    flip_probability = None
    if m % 2 == 0 and abs(theta-np.pi) < 1e-12:
        k = m//2
        a = np.r_[np.ones(k)/np.sqrt(k), np.zeros(m-k)]
        flip_probability = float(np.sum(abs((r@a)[k:])**2))
        residuals["complete_group_flip"] = abs(flip_probability-1)
    assert max(residuals.values()) < TOL
    return {"m": m, "theta": theta, "eta": float(eta), "maximum_entropy_nats": binary_entropy(eta),
            "sum_eta": float(m*eta), "global_controlled_distance_lower_bound": float(lower),
            "comparator_distance": comparator_distance, "coarse_groups": coarse,
            "smallest_target_gram_eigenvalue": gram_min, "group_flip_probability": flip_probability,
            "residuals": residuals}


def gluing_case(m, d, perturbation):
    output_basis = haar(m)
    ideal = np.zeros((m*d, m*d), dtype=complex)
    for i in range(m):
        ideal[:, i*d:(i+1)*d] = np.kron(output_basis[:, i, None], haar(d))
    h = RNG.normal(size=(m*d, m*d)) + 1j*RNG.normal(size=(m*d, m*d))
    h = (h+h.conj().T)/2
    h /= norm(h)
    u = expm(1j*perturbation*h) @ ideal
    targets, environment_unitaries, losses = [], [], []
    a = np.zeros_like(u)
    max_column_error_excess = 0.0
    for i in range(m):
        w = u[:, i*d:(i+1)*d]
        rho = (w@w.conj().T/d).reshape(m, d, m, d).trace(axis1=1, axis2=3)
        _, vecs = np.linalg.eigh(rho)
        phi = vecs[:, -1]
        # These are exact worst-case leakage eigenvalues for chosen targets.
        # No entropy maximization or assumption about mixed-state sampling.
        b = np.kron(phi.conj()[None, :], np.eye(d)) @ w
        loss = float(max(0.0, np.linalg.eigvalsh(np.eye(d)-b.conj().T@b)[-1]))
        assert loss < 0.5
        v, _ = polar(b)
        w0 = np.kron(phi[:, None], v)
        delta = np.sqrt(2*(1-np.sqrt(1-loss)))
        max_column_error_excess = max(max_column_error_excess, norm(w-w0)-delta)
        a[:, i*d:(i+1)*d] = w0
        targets.append(phi)
        environment_unitaries.append(v)
        losses.append(loss)
    phi_matrix = np.column_stack(targets)
    rounded_basis, _ = polar(phi_matrix)
    c = np.zeros_like(u)
    for i, v in enumerate(environment_unitaries):
        c[:, i*d:(i+1)*d] = np.kron(rounded_basis[:, i, None], v)
    t = float(np.sqrt(np.sum(2*(1-np.sqrt(1-np.array(losses))))))
    assert t < 1
    actual = norm(u-c)
    assert actual <= 2*t + TOL
    assert norm(u-a) <= t + TOL
    assert norm(a-c) <= t + TOL
    assert norm(c.conj().T@c-np.eye(m*d)) < TOL
    assert max_column_error_excess < TOL
    return {"m": m, "d": d, "perturbation": perturbation, "losses": losses,
            "t": t, "global_distance": actual, "proved_upper_bound": 2*t,
            "column_bound_max_excess": max_column_error_excess}


def grouping_repair_case(m, d, perturbation):
    h = RNG.normal(size=(m*d, m*d)) + 1j*RNG.normal(size=(m*d, m*d))
    h = (h+h.conj().T)/2
    h /= norm(h)
    u = expm(1j*perturbation*h)
    epsilon = 0.0
    for bits in range(1 << m):
        p = np.kron(np.diag([(bits >> i) & 1 for i in range(m)]), np.eye(d))
        epsilon = max(epsilon, norm(u@p-p@u))
    t_matrix = np.zeros_like(u)
    c = np.zeros_like(u)
    for i in range(m):
        sl = slice(i*d, (i+1)*d)
        t_matrix[sl, sl] = u[sl, sl]
        c[sl, sl], _ = polar(u[sl, sl])
    t = norm(u-t_matrix)
    assert epsilon < 0.5 and t < 1
    bound = 2*epsilon+1-np.sqrt(1-4*epsilon**2)
    assert t <= 2*epsilon + TOL
    assert norm(u-c) <= bound + TOL
    assert norm(t_matrix-c) <= 1-np.sqrt(1-t*t) + TOL
    return {"m": m, "d": d, "perturbation": perturbation, "all_subsets_checked": 1 << m,
            "epsilon": epsilon, "pinching_error": t, "controlled_distance": norm(u-c),
            "proved_upper_bound": float(bound)}


def main():
    reflections = [reflection_case(m, theta) for m in [3, 4, 8, 20, 40]
                   for theta in [0.15, 0.7, np.pi]]
    gluing = [gluing_case(m, d, p) for m, d in [(2, 2), (3, 2), (5, 3), (8, 2)]
              for p in [0.03, 0.15, 0.4]]
    repairs = [grouping_repair_case(m, 2, p) for m in [3, 5, 8] for p in [0.03, 0.15, 0.4]]
    # Large-m values below are analytic evaluations, not large-m simulations.
    m = 1000
    large_example = {"m": m, "method": "analytic formula evaluation only",
                     "optimal_common_target_probability": 1-1/m,
                     "original_basis_state_minimum_survival_probability": (1-2/m)**2,
                     "balanced_group_commutator_norm": 1,
                     "balanced_coherent_input_group_flip_probability": 1,
                     "global_controlled_distance_lower_bound": 0.5}
    result = {"status": "all numerical checks passed; working proof not independently reviewed",
              "seed": 20260905, "tolerance": TOL,
              "counts": {"reflection_cases": len(reflections), "gluing_cases": len(gluing),
                         "all_groupings_repair_cases": len(repairs),
                         "total_matrix_cases": len(reflections)+len(gluing)+len(repairs)},
              "reflection_cases": reflections, "gluing_cases": gluing,
              "grouping_repair_cases": repairs, "large_example": large_example}
    target = Path(__file__).with_name("measurement_composition_results.json")
    target.write_text(json.dumps(result, indent=2)+"\n")
    print(json.dumps({"status": result["status"], "counts": result["counts"],
                      "largest_reflection_identity_residual": max(max(r["residuals"].values()) for r in reflections),
                      "largest_gluing_bound_excess": max(r["global_distance"]-r["proved_upper_bound"] for r in gluing),
                      "largest_repair_bound_excess": max(r["controlled_distance"]-r["proved_upper_bound"] for r in repairs),
                      "output": str(target)}, indent=2))


if __name__ == "__main__":
    main()
