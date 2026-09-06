"""Reproduce a narrow audit of Phys. Rev. D 113, 104055 (2026), Eqs. 11-13.

This checks the printed UNCONDITIONAL monitoring generator, with H = 0.
It does not evaluate all claims of that article or solve quantum measurement.
Dependencies: Python 3, NumPy, SciPy. Run: python3 verify_monitoring_audit.py
Exact arithmetic establishes the projected matrix identity; floating-point
checks illustrate the analytical random-local-unitary argument in the note.
"""

from fractions import Fraction as Q
from pathlib import Path
import json

import numpy as np
from scipy.special import erf


def partial_transpose(rho):
    """Transpose subsystem B in basis 00, 01, 10, 11."""
    return rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def negativity(rho):
    return float(-np.minimum(np.linalg.eigvalsh(partial_transpose(rho)), 0).sum())


def require(condition, message):
    if not condition:
        raise AssertionError(message)


# The four spatial sites are A-, A+, B-, B+. Each basis vector occupies
# exactly one A site and one B site. This derives Eq. 12's quadratic form.
OCC = np.array([[1, 0, 1, 0], [1, 0, 0, 1],
                [0, 1, 1, 0], [0, 1, 0, 1]])
DIFF = OCC[:, None, :] - OCC[None, :, :]


def quadratic_form(kernel):
    return np.einsum("abi,ij,abj->ab", DIFF, kernel, DIFF)


def exact_projection_coefficients():
    """All five independent kernel coefficients, using rational arithmetic."""
    labels = np.array([["f0", "fa", "fd", "fp"],
                       ["fa", "f0", "fm", "fd"],
                       ["fd", "fm", "f0", "fa"],
                       ["fp", "fd", "fa", "f0"]])
    raw_h = np.array([[1, 1], [1, -1]], dtype=object)
    h2 = np.kron(raw_h, raw_h) * Q(1, 2)
    output = {}
    for label in ["f0", "fa", "fd", "fm", "fp"]:
        kernel = (labels == label).astype(int)
        q = quadratic_form(kernel)
        # rho(0) has every entry 1/4; monitoring prefactor is -1/4.
        derivative = q.astype(object) * Q(-1, 16)
        projected = (h2 @ partial_transpose(derivative) @ h2)[1:, 1:]
        expected = np.full((3, 3), Q(0), dtype=object)
        if label in ["f0", "fa"]:
            expected[0, 0] = expected[1, 1] = Q(1 if label == "f0" else -1, 4)
        else:
            expected[0, 1] = expected[1, 0] = Q(-1, 4) if label == "fd" else Q(1, 8)
        require(np.array_equal(projected, expected), f"Exact coefficient failed: {label}")
        output[label] = [[str(v) for v in row] for row in projected]
    return output


def overlap_kernel(a, d, sigma):
    x = np.array([-a / 2, a / 2, d - a / 2, d + a / 2])
    distances = abs(x[:, None] - x[None, :])
    kernel = np.full_like(distances, 1 / (sigma * np.sqrt(np.pi)))
    nonzero = distances > 0
    kernel[nonzero] = erf(distances[nonzero] / (2 * sigma)) / distances[nonzero]
    return kernel


def f(z, sigma):
    return erf(z / (2 * sigma)) / z if z else 1 / (sigma * np.sqrt(np.pi))


def exact_state(kernel, time, damping=0.25, phase=0):
    # Units: G m^2 / hbar = 1. These spatial eigenstates are the same
    # four-state idealization used in the papers; no kinetic term is included.
    q = quadratic_form(kernel)
    self_overlap = np.einsum("ai,ij,aj->a", OCC, kernel, OCC)
    energy_difference = self_overlap[:, None] - self_overlap[None, :]
    return 0.25 * np.exp(time * (-damping * q + 1j * phase * energy_difference))


def case(a, d, sigma, time):
    kernel = overlap_kernel(a, d, sigma)
    eig_kernel = np.linalg.eigvalsh(kernel)
    require(eig_kernel.min() > -1e-12, "Nonpositive covariance kernel")
    rho = exact_state(kernel, time)
    require(abs(np.trace(rho) - 1) < 1e-12, "Trace mismatch")
    require(np.linalg.eigvalsh(rho).min() > -1e-12, "Nonphysical exact state")
    pt_eigs = np.linalg.eigvalsh(partial_transpose(rho))
    require(pt_eigs.min() > -1e-12, "Monitoring-only map appears to entangle")

    # Independent operator expression for the same derivative.
    rho0 = np.ones((4, 4)) / 4
    mass_ops = [np.diag(OCC[:, i]) for i in range(4)]
    direct = np.zeros((4, 4))
    for i in range(4):
        for j in range(4):
            inner = mass_ops[j] @ rho0 - rho0 @ mass_ops[j]
            direct -= kernel[i, j] * (mass_ops[i] @ inner - inner @ mass_ops[i]) / 4
    require(np.allclose(direct, -quadratic_form(kernel) / 16, atol=1e-14),
            "Operator derivative disagrees with coordinate derivative")

    A = f(0, sigma) - f(a, sigma)
    B = f(d - a, sigma) + f(d + a, sigma) - 2 * f(d, sigma)
    require(abs(B) <= 2 * A + 1e-12, "Covariance Cauchy-Schwarz bound violated")
    printed_eq13 = time / 4 * (A + B / 2)
    projected_eigenvalues = [0, (A + B / 2) / 4, (A - B / 2) / 4]
    require(min(projected_eigenvalues) > -1e-12, "Negative first-order eigenvalue")

    # The first-order Taylor matrix is not necessarily a density matrix.
    # Never interpret its tiny O(t^2) negative eigenvalues as entanglement.
    truncated = rho0 + time * direct
    return {
        "a": a, "center_distance_d": d, "sigma": sigma, "time": time,
        "units": "G*m^2/hbar = 1",
        "minimum_kernel_eigenvalue": float(eig_kernel.min()),
        "exact_partial_transpose_eigenvalues": pt_eigs.tolist(),
        "exact_negativity": negativity(rho),
        "printed_Eq13": float(printed_eq13),
        "projected_derivative_eigenvalues": projected_eigenvalues,
        "truncated_state_minimum_eigenvalue": float(np.linalg.eigvalsh(truncated).min()),
        "truncated_matrix_negativity_not_a_physical_witness": negativity(truncated),
    }


def controls():
    bell = np.array([1, 0, 0, 1]) / np.sqrt(2)
    bell_n = negativity(np.outer(bell, bell))
    require(abs(bell_n - 0.5) < 1e-12, "Bell-state positive control failed")

    # Published positive example: Trillo-Navascues use L=1/8 and gap=3/8.
    # Their center distance is therefore 1/2 in our coordinates.
    kernel = overlap_kernel(0.125, 0.5, 1)
    monitoring = exact_state(kernel, 1)
    doubled = exact_state(kernel, 1, damping=0.5)
    full_dp = exact_state(kernel, 1, damping=0.5, phase=0.5)
    require(negativity(monitoring) < 1e-12, "Monitoring control failed")
    require(negativity(doubled) < 1e-12, "Doubled monitoring control failed")
    require(np.linalg.eigvalsh(full_dp).min() > -1e-12, "Full DP state nonphysical")
    require(negativity(full_dp) > 9e-5, "Full DP entangling control failed")

    # Elementary conditional-vs-unconditional parity measurement example.
    zz = np.diag([1, -1, -1, 1])
    pe, po = (np.eye(4) + zz) / 2, (np.eye(4) - zz) / 2
    rho0 = np.ones((4, 4)) / 4
    averaged = pe @ rho0 @ pe + po @ rho0 @ po
    shared_coin = (rho0 + zz @ rho0 @ zz) / 2
    require(np.allclose(averaged, shared_coin), "Parity average identity failed")
    require(negativity(averaged) < 1e-12, "Averaged parity map entangled")
    conditional = pe @ rho0 @ pe
    event_probability = float(np.trace(conditional))
    conditional /= event_probability
    require(abs(event_probability - 0.5) < 1e-12, "Parity event probability failed")
    require(abs(negativity(conditional) - 0.5) < 1e-12, "Conditional parity control failed")
    return {
        "bell_state_negativity": bell_n,
        "monitoring_only_negativity": negativity(monitoring),
        "double_monitoring_negativity": negativity(doubled),
        "full_DP_negativity": negativity(full_dp),
        "full_DP_PT_eigenvalues": np.linalg.eigvalsh(partial_transpose(full_dp)).tolist(),
        "parity_conditional_event_probability": event_probability,
        "parity_conditional_negativity": negativity(conditional),
        "parity_unconditional_negativity": negativity(averaged),
    }


def main():
    output = {
        "status": "All asserted identities and controls passed",
        "scope": "Printed monitoring-only Eq. 11, H=0, real PSD smeared kernel; no claim about all collapse models",
        "audited_source": "https://journals.aps.org/prd/pdf/10.1103/83rl-nygv",
        "exact_rational_projection_coefficients": exact_projection_coefficients(),
        "numerical_cases": [case(1, 5, 1, 0.1), case(1, 1000, 1, 0.1),
                            case(0.125, 0.5, 1, 1)],
        "controls": controls(),
    }
    path = Path(__file__).with_name("monitoring_audit_results.json")
    path.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(output["status"])
    print("Exact kernel-coefficient identities:", len(output["exact_rational_projection_coefficients"]))
    print("Full DP positive-control negativity:", output["controls"]["full_DP_negativity"])
    for row in output["numerical_cases"]:
        print("d =", row["center_distance_d"], "exact N =", row["exact_negativity"],
              "printed Eq.13 =", row["printed_Eq13"])


if __name__ == "__main__":
    main()
