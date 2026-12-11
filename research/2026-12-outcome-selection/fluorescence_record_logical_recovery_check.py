"""Bounds and an exact tilted-readout model for a measured three-ion code."""

from itertools import product
import math

import numpy as np


def record_limits(kraus_by_record):
    """Entanglement fidelity and probabilities for two logical basis inputs."""
    records = np.asarray(kraus_by_record)
    probabilities = np.sum(abs(records) ** 2, axis=(1, 2))
    assert np.allclose(probabilities.sum(axis=0), 1.)
    overlap = np.sum(np.sqrt(np.prod(probabilities, axis=1)))
    tv_distance = np.sum(abs(probabilities[:, 0] - probabilities[:, 1])) / 2
    fidelity = np.sum(abs(np.trace(records, axis1=2, axis2=3)) ** 2) / 4
    assert fidelity <= (1 + overlap) / 2 + 1e-12
    assert tv_distance ** 2 + overlap ** 2 <= 1 + 1e-12
    return fidelity, overlap, tv_distance


def tilted_ion_records(angles):
    """A logical carrier remains unmeasured; conditioned phases are corrected."""
    # Eigenbras for the measured axis cos(theta) Z + sin(theta) X,
    # applied to the underlying |+> and |-> ion code branches.
    ion_branches = np.array([[1., 1.], [1., -1.]]) / math.sqrt(2)
    projections = []
    for theta in angles:
        c, s = math.cos(theta / 2), math.sin(theta / 2)
        analyzers = np.array([[c, s], [-s, c]])
        projections.append(analyzers @ ion_branches)
    records = []
    for outcomes in product((0, 1), repeat=len(angles)):
        amplitudes = np.prod([p[r] for p, r in zip(projections, outcomes)], axis=0)
        records.append([np.diag(abs(amplitudes))])
    return records


def verify_instruments():
    rng = np.random.default_rng(20261211)
    for _ in range(128):
        raw = rng.normal(size=(12, 2)) + 1j * rng.normal(size=(12, 2))
        isometry, _ = np.linalg.qr(raw)
        record_limits(isometry.reshape(3, 2, 2, 2))

    for theta in np.linspace(0, math.pi / 2, 65):
        for measured_ions in (1, 2):
            fidelity, overlap, _ = record_limits(tilted_ion_records([theta] * measured_ions))
            assert abs(overlap - abs(math.cos(theta)) ** measured_ions) < 1e-12
            assert abs(fidelity - (1 + overlap) / 2) < 1e-12

    # Fresh unequal, weak meter intervals with the target sensitivity scaling.
    times = rng.uniform(.01, .1, size=8)
    rate = .7
    angles = np.arcsin(np.sqrt(-np.expm1(-2 * rate * times)))
    fidelity, _, _ = record_limits(tilted_ion_records(angles))
    assert abs(fidelity - (1 + math.exp(-rate * times.sum())) / 2) < 1e-12
    print("Verified 128 general instruments, 130 tilted ion readouts, and a finite-time weak-meter sequence.")


def logical_record_from_flags(probabilities):
    """Effect Bloch vector from the four input-state probabilities in the paper."""
    zero, plus, plus_i, one = probabilities
    baseline = (zero + one) / 2
    vector = np.array([2 * (plus - baseline), 2 * (plus_i - baseline), zero - one])
    assert np.linalg.norm(vector) <= 2 * min(baseline, 1 - baseline)
    return (1 + np.linalg.norm(vector)) / 2


def experimental_numbers():
    # Schindler et al., doi:10.1103/PhysRevLett.110.070403. Choose the
    # 200 us, 800 us recooling row of Table I in arXiv:1211.1791.
    physical_error = .005
    process_fidelity = .85
    process_reported_error = .02
    flags = np.array([.48, .50, .50, .50])
    classical_guess = logical_record_from_flags(flags)
    perturbed = [logical_record_from_flags(flags + .01 * np.array(signs))
                 for signs in product((-1, 1), repeat=4)]

    print(f"Physical ion assignment accuracy > {1 - physical_error:.3%}")
    print(f"Logical Z guess from the reported flag: {(1 + abs(flags[0] - flags[3])) / 2:.3%}")
    print(f"Largest orthogonal-basis guess from the reported flag: {classical_guess:.3%}")
    print(f"  Illustrative 1 percentage point perturbation envelope: {max(perturbed):.3%}")
    for fidelity in (process_fidelity, process_fidelity - process_reported_error):
        overlap = 2 * fidelity - 1
        print(f"At process fidelity {fidelity:.2f}, full record overlap >= {overlap:.3f}")
        print(f"  Guess from any retained record <= {(1 + math.sqrt(1 - overlap ** 2)) / 2:.3%}")
        print(f"  Irreversible logical-measurement fraction <= {2 * (1 - fidelity):.3%}")


if __name__ == "__main__":
    verify_instruments()
    experimental_numbers()
