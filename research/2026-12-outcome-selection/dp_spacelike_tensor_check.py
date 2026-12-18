#!/usr/bin/env python3
"""Check Lorentz-invariant quadratic forms on conserved spacelike stresses."""

from math import cosh, exp, sinh, sqrt

import numpy as np
from numpy.testing import assert_allclose
from scipy.linalg import null_space


def symmetric_outer(u, v):
    return (np.outer(u, v) + np.outer(v, u))/sqrt(2)


def symmetric_basis(size):
    axes = np.eye(size)
    diagonal = [np.outer(axis, axis) for axis in axes]
    off_diagonal = [symmetric_outer(axes[i], axes[j])
                    for i in range(size) for j in range(i+1, size)]
    return np.array(diagonal + off_diagonal)


def boost(axis, rapidity):
    result = np.eye(3)
    result[0, 0] = result[axis, axis] = cosh(rapidity)
    result[0, axis] = result[axis, 0] = sinh(rapidity)
    return result


def check_invariant_forms():
    stress_basis = symmetric_basis(3)
    form_basis = symmetric_basis(6)
    constraints = []
    for axis, rapidity in ((1, 0.7), (2, 0.51)):
        motion = boost(axis, rapidity)
        representations = np.array([motion @ tensor @ motion.T for tensor in stress_basis])
        lift = np.einsum("aij,bij->ab", stress_basis, representations)
        constraints.append(np.column_stack([(lift.T @ form @ lift-form).ravel()
                                            for form in form_basis]))
    constraints = np.vstack(constraints)
    invariants = null_space(constraints)
    assert invariants.shape == (21, 2)
    trace = np.array([-1, 1, 1, 0, 0, 0])
    trace_form = np.outer(trace, trace)
    contraction = np.diag([1, 1, 1, -1, -1, 1])
    for form in (trace_form, contraction):
        coordinates = np.einsum("aij,ij->a", form_basis, form)
        assert_allclose(constraints @ coordinates, 0, atol=1e-13)
        assert_allclose(invariants @ (invariants.T @ coordinates), coordinates, atol=1e-13)
    print("Independent boost-invariant real forms=2, PSD invariant forms lie on the trace ray.")
    print("Opposite contractions on trace-free stresses: "
          f"energy flux={contraction[3, 3]:.0f}, shear={contraction[5, 5]:+.0f}.")
    graviton = contraction-trace_form/2
    assert_allclose(np.linalg.eigvalsh(graviton), [-1, -1, -0.5, 1, 1, 1])
    assert_allclose(np.linalg.eigvalsh(trace_form), [0, 0, 0, 0, 0, 3], atol=1e-14)
    density_exponent = 0.1
    flux_exponent = density_exponent*graviton[3, 3]/graviton[0, 0]
    bad_state = np.array([[1, exp(-flux_exponent)], [exp(-flux_exponent), 1]])/2
    smallest = np.linalg.eigvalsh(bad_state)[0]
    assert smallest < 0
    print(f"Density-calibrated exchange-as-noise: flux exponent={flux_exponent:.3f}, "
          f"reference eigenvalue={smallest:.9f}.")


def check_near_cone():
    spatial = np.array([1.0, 0.2, -0.1])
    magnitude = np.linalg.norm(spatial)
    transverse = np.array([0.0, 1.0, 0.0]) - spatial[1]*spatial/magnitude**2
    transverse /= np.linalg.norm(transverse)
    polarizer = np.r_[0, transverse]
    source = np.outer(polarizer, polarizer)
    metric = np.diag([-1, 1, 1, 1])
    for gap in (1e-1, 1e-3, 1e-5, 1e-7):
        frequency = sqrt(magnitude**2-gap)
        covector = np.r_[-frequency, spatial]
        assert_allclose(covector @ source, 0, atol=1e-14)
        trace = np.sum(metric*source)
        assert_allclose(trace, 1, atol=1e-14)
        print(f"Conserved source near the cone: s={gap:.0e}, trace={trace:.1f}, "
              f"static-matched variance density={exp(-gap)*trace**2/gap:.9e}.")


if __name__ == "__main__":
    check_invariant_forms()
    check_near_cone()
    print("All conserved stress, invariant covariance and near-cone checks passed.")
