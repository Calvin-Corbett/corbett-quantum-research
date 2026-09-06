"""Check a correction candidate for Feng et al., PRD 113, 104055 (2026).

The monitored system is two qubits, H=0, initial |++>, with efficient real
Gaussian nondemolition monitoring. Negativity is (||rho^{T_B}||_1-1)/2.
This is an application of established trajectory theory to a printed error,
not a claim of a new monitoring method or of a solution to measurement.

Run: python3 verify_correction.py
Dependencies: NumPy and SciPy. Writes correction_results.json.
"""

import json
from pathlib import Path

import numpy as np
from numpy.polynomial.hermite import hermgauss
from scipy.special import erf


ZVAL = np.array([[1, 1], [1, -1], [-1, 1], [-1, -1]])
OCC = np.array([[1, 0, 1, 0], [1, 0, 0, 1],
                [0, 1, 1, 0], [0, 1, 0, 1]])


def require(condition, description):
    if not condition:
        raise AssertionError(description)


def partial_transpose(rho):
    return rho.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)


def negativity(rho):
    eig = np.linalg.eigvalsh(partial_transpose(rho))
    return max(0.0, float(-np.minimum(eig, 0).sum()))


def f(distance, sigma=1):
    if distance == 0:
        return 1 / (sigma * np.sqrt(np.pi))
    return erf(distance / (2 * sigma)) / distance


def geometry(a, d, sigma=1, g=1):
    A = f(0, sigma) - f(a, sigma)
    B = f(d-a, sigma) + f(d+a, sigma) - 2*f(d, sigma)
    C = g/8 * np.array([[2*A, -B], [-B, 2*A]])
    sites = [-a/2, a/2, d-a/2, d+a/2]
    F = np.array([[f(abs(x-y), sigma) for y in sites] for x in sites])
    return A, B, C, F


def covariance_root(C, time):
    eig, vec = np.linalg.eigh(time*C)
    require(eig.min() > -1e-13, "Noise covariance must be positive semidefinite")
    return vec @ np.diag(np.sqrt(np.maximum(eig, 0)))


def corrected_mean(C, time):
    # Stable version of (1/2) exp[-2t Tr(C)] |sinh(4t C_AB)|.
    p = 2*time*np.trace(C)
    q = 4*time*abs(C[0, 1])
    return float(0.25*np.exp(-p+q)*(-np.expm1(-2*q)))


def exact_average(C, time):
    delta = ZVAL[:, None, :] - ZVAL[None, :, :]
    rates = np.einsum("abi,ij,abj->ab", delta, C, delta)
    return 0.25*np.exp(-time*rates/2)


def integrate_instrument(C, time, informative=True, order=28):
    """Integrate Born-weighted partial-transpose eigenvalues, not determinants."""
    nodes, weights = hermgauss(order)
    root = covariance_root(C, time)
    quadratic = np.einsum("ai,ij,aj->a", ZVAL, C, ZVAL)
    average = np.zeros((4, 4), dtype=complex)
    completeness = np.zeros(4)
    physical_mass = 0.0
    mean_N = 0.0
    unweighted_N = 0.0
    record_upper_bound = float(0.5*np.tanh(4*time*abs(C[0, 1]))) if informative else 0.0
    for i, x in enumerate(nodes):
        for j, y in enumerate(nodes):
            w = root @ (np.sqrt(2)*np.array([x, y]))
            reference_weight = weights[i]*weights[j]/np.pi
            if informative:
                diagonal = np.exp(ZVAL@w-time*quadratic)
            else:
                # A different, random-local-unitary instrument, same average.
                diagonal = np.exp(-1j*(ZVAL@w))
            v = diagonal/2
            probability_density = float(np.vdot(v, v).real)
            rho = np.outer(v, v.conj())/probability_density
            N = negativity(rho)
            require(N <= record_upper_bound+2e-12,
                    "Conditional state exceeds the derived bound for every record")
            actual_weight = reference_weight*probability_density
            physical_mass += actual_weight
            completeness += reference_weight*abs(diagonal)**2
            average += actual_weight*rho
            mean_N += actual_weight*N
            unweighted_N += reference_weight*N
    require(abs(physical_mass-1) < 2e-12, "Physical record law not normalized")
    require(np.max(abs(completeness-1)) < 2e-12, "Kraus completeness failed")
    require(np.max(abs(average-exact_average(C, time))) < 2e-12,
            "Integrated instrument does not match exact average channel")
    require(negativity(average) < 2e-12, "Averaged monitoring channel entangled")
    target = corrected_mean(C, time) if informative else 0
    require(abs(mean_N-target) < 2e-12,
            "PPT integration does not match the conditional-entanglement formula")
    return {
        "physical_probability_total": physical_mass,
        "maximum_completeness_error": float(np.max(abs(completeness-1))),
        "PPT_integrated_mean_conditional_negativity": mean_N,
        "formula": target,
        "upper_bound_for_every_conditional_record": record_upper_bound,
        "negativity_of_averaged_state": negativity(average),
        "unweighted_reference_mean_not_physical": unweighted_N,
        "maximum_average_state_error": float(np.max(abs(average-exact_average(C, time)))),
    }


def physical_sample_check(C, time, count=100000):
    """Exact sampling of the physical record distribution (no time discretization).

    Its Born-weighted Gaussian law is a mixture over the four Z eigenvalues.
    The mixture label is a sampling identity, not a physical hidden-variable
    postulate. Each component has mean 2t C z and covariance t C.
    """
    rng = np.random.default_rng(20260904)
    root = covariance_root(C, time)
    label = rng.integers(0, 4, count)
    w = rng.normal(size=(count, 2))@root.T + 2*time*ZVAL[label]@C
    quadratic = np.einsum("ai,ij,aj->a", ZVAL, C, ZVAL)
    v = np.exp(w@ZVAL.T-time*quadratic)/2
    probability_density = np.sum(abs(v)**2, axis=1)
    values = abs(v[:, 0]*v[:, 3]-v[:, 1]*v[:, 2])/probability_density
    mean, se = float(values.mean()), float(values.std(ddof=1)/np.sqrt(count))
    target = corrected_mean(C, time)
    require(abs(mean-target) < 5*se + 1e-12, "Physical-sampling check failed")
    require(abs(mean-target/2) > 10*se,
            "Sampling control cannot distinguish a deliberately wrong factor of two")
    return {"samples": count, "seed": 20260904, "mean": mean,
            "standard_error": se, "formula": target,
            "factor_of_two_error_detected": True}


def geometry_check(a, d, time, sigma=1, g=1):
    A, B, C, F = geometry(a, d, sigma, g)
    delta = OCC[:, None, :]-OCC[None, :, :]
    mass_rates = g*np.einsum("abi,ij,abj->ab", delta, F, delta)/4
    mass_average = 0.25*np.exp(-time*mass_rates)
    require(np.max(abs(mass_average-exact_average(C, time))) < 1e-13,
            "Two-qubit covariance does not match the printed mass-density generator")
    result = integrate_instrument(C, time)
    result.update({"a": a, "center_distance_d": d, "sigma": sigma,
                   "g": g, "time": time, "A": A, "B": B,
                   "printed_Eq13": g*time/4*(A+B/2),
                   "correct_first_order_conditional_mean": g*time*abs(B)/4})
    return result


def main():
    rows = [geometry_check(1, 5, 0.1), geometry_check(1, 1000, 0.1),
            geometry_check(0.125, 0.5, 1)]
    require(rows[0]["printed_Eq13"] > 3*rows[0]["upper_bound_for_every_conditional_record"],
            "Example does not exclude the single-conditional-record interpretation")
    C = np.array([[0.25, -0.12], [-0.12, 0.25]])
    informative = integrate_instrument(C, 1)
    no_knowledge = integrate_instrument(C, 1, informative=False)
    uncorrelated = integrate_instrument(np.diag(np.diag(C)), 1)
    reversed_C = C.copy()
    reversed_C[0, 1] *= -1
    reversed_C[1, 0] *= -1
    reversed_result = integrate_instrument(reversed_C, 1)
    require(abs(informative["formula"]-reversed_result["formula"]) < 1e-14,
            "Correlation-sign symmetry failed")
    require(abs(informative["unweighted_reference_mean_not_physical"]-
                informative["formula"]) > 0.005,
            "Outcome-weighting control did not expose reference-measure averaging")
    sample = physical_sample_check(C, 1)

    # Complete DP model: retain all feedback terms, including extra damping.
    A, B, cg, F = geometry(0.125, 0.5)
    delta = OCC[:, None, :]-OCC[None, :, :]
    q = np.einsum("abi,ij,abj->ab", delta, F, delta)
    energy = np.einsum("ai,ij,aj->a", OCC, F, OCC)
    full = 0.25*np.exp(-q/2+0.5j*(energy[:, None]-energy[None, :]))
    full_N = negativity(full)
    require(np.linalg.eigvalsh(full).min() > -1e-12, "Full DP output not positive")
    require(9e-5 < full_N < corrected_mean(cg, 1),
            "Full DP entangling control or convexity bound failed")

    # Large-distance asymptotic: f(d) -> 1/d and B -> 2a^2/d^3.
    ratios = []
    for distance in [20, 40, 80]:
        aa, bb, cc, _ = geometry(1, distance)
        asymptotic = np.exp(-aa*0.1)*0.1/(2*distance**3)
        ratios.append(corrected_mean(cc, 0.1)/asymptotic)
    require(abs(ratios[-1]-1) < abs(ratios[0]-1) and abs(ratios[-1]-1) < 0.001,
            "Large-distance conditional result did not approach the derived asymptotic")

    output = {
        "status": "All correction checks and controls passed",
        "claim_scope": "Efficient real QND monitoring, pure |++> input, H=0; explicit record averaging",
        "source": "https://journals.aps.org/prd/pdf/10.1103/83rl-nygv",
        "geometry_cases": rows,
        "controls": {"informative": informative, "no_knowledge": no_knowledge,
                     "zero_cross_correlation": uncorrelated,
                     "reversed_cross_correlation": reversed_result,
                     "physical_Born_sampling": sample,
                     "full_DP_negativity": full_N,
                     "full_DP_mean_conditional_negativity_bound": corrected_mean(cg, 1),
                     "large_distance_ratios": ratios},
    }
    target = Path(__file__).with_name("correction_results.json")
    target.write_text(json.dumps(output, indent=2)+"\n", encoding="utf-8")
    print(output["status"])
    for row in rows:
        print("d=", row["center_distance_d"], "conditional mean=", row["formula"],
              "unconditional=", row["negativity_of_averaged_state"],
              "printed=", row["printed_Eq13"])
    print("Born-sampling control:", sample)
    print("Incorrect reference averaging:", informative["unweighted_reference_mean_not_physical"])
    print("Correct physical mean:", informative["formula"])


if __name__ == "__main__":
    main()
