"""Check exact first-outcome records in a thermal exchange model."""

import itertools
from math import exp, sqrt

import numpy as np


BITS = (0, 1)
TWO_BITS = tuple(itertools.product(BITS, repeat=2))
PATHS = (1, 2)  # |01> and |10>


def exchange_unitary(strength):
    u = np.eye(4, dtype=complex)
    u[1, 1] = u[2, 2] = sqrt(1 - strength)
    u[2, 1] = u[1, 2] = -1j * sqrt(strength)
    return u


def operator(u, incoming, outgoing):
    return u.reshape(2, 2, 2, 2)[:, outgoing, :, incoming]


def histories(thermal, strength):
    u = exchange_unitary(strength)
    for incoming in TWO_BITS:
        weight = np.prod([thermal if bit else 1 - thermal for bit in incoming])
        for outgoing in TWO_BITS:
            motion = tuple(b - a for a, b in zip(incoming, outgoing))
            k = sqrt(weight) * np.kron(*(operator(u, a, b)
                                         for a, b in zip(incoming, outgoing)))
            yield outgoing, motion, k


def disposition(motion):
    declared = []
    for site, change in enumerate(motion):
        if change:
            occupied = site if change > 0 else 1 - site
            declared.append(PATHS[1 - occupied])
    if not declared:
        return None
    assert all(path == declared[0] for path in declared)
    return declared[0]


def verify_instrument():
    checks = 0
    for q in (0, 0.01, 0.17, 0.33, 0.5):
        for r in (0, 0.08, 0.25, 0.6, 0.95, 1):
            all_effects = np.zeros((4, 4), dtype=complex)
            marks = {p: np.zeros((4, 4), dtype=complex) for p in (*PATHS, None)}
            outgoing_laws = np.zeros((4, 4))
            unsigned_laws = np.zeros((4, 4))
            no_change_operator = np.zeros((4, 4), dtype=complex)
            for outgoing, motion, k in histories(q, r):
                effect = k.conj().T @ k
                all_effects += effect
                if motion in ((1, 1), (-1, -1)):
                    assert not np.any(k[:, PATHS])
                else:
                    marks[disposition(motion)] += effect
                outgoing_laws[TWO_BITS.index(outgoing)] += effect.diagonal().real
                unsigned = tuple(abs(change) for change in motion)
                unsigned_laws[TWO_BITS.index(unsigned)] += effect.diagonal().real
                if motion == (0, 0):
                    no_change_operator += np.outer(k[:, PATHS[0]], k[:, PATHS[1]].conj())

            survival = (1 - (1 - q) * r) * (1 - q * r)
            assert np.allclose(all_effects, np.eye(4))
            assert np.allclose(marks[None].diagonal()[list(PATHS)], survival)
            for p in PATHS:
                other = 3 - p
                assert np.isclose(marks[p][p, p], 1 - survival)
                assert np.isclose(marks[p][other, other], 0)
            assert np.isclose(np.linalg.svd(no_change_operator, compute_uv=False).sum(), 1 - r)
            for prior in (0.1, 0.5, 0.8):
                psi = np.array([0, sqrt(prior), 1j * sqrt(1 - prior), 0])
                assert np.isclose(np.vdot(psi, marks[PATHS[0]] @ psi),
                                  (1 - survival) * prior)
                checks += 1
            if r > 0:
                false_probability = np.min(unsigned_laws[1:, list(PATHS)], axis=1).sum() / 2
                abs_only_error = (q*r - q*(1-q)*r*r/2) / (1-survival)
                assert np.isclose(false_probability / (1-survival), abs_only_error)
            if 0 < q and r < 1:
                assert np.min(outgoing_laws[:, list(PATHS)]) > 0
            if r == 1:
                assert np.allclose(outgoing_laws, np.eye(4))
            checks += 1
    print(f"{checks} charge ledger, Born mark and output support cases passed")


def verify_gap():
    checks = 0
    for q in (0, 0.02, 0.25, 0.5):
        for r in (0.001, 0.04, 0.2, 0.5, 0.9):
            transitions = np.zeros((4, 4))
            for _, _, k in histories(q, r):
                transitions += np.abs(k)**2
            for cycles in (1, 2, 4, 13):
                branch_laws = np.linalg.matrix_power(transitions, cycles)[:, list(PATHS)]
                total_variation = np.abs(branch_laws[:, 0] - branch_laws[:, 1]).sum() / 2
                assert np.isclose(total_variation, (1 - r)**cycles)
                if q > 0:
                    assert np.min(branch_laws) > 0
                else:
                    conclusive = branch_laws[PATHS[0], 0]
                    assert np.isclose(conclusive, (1 - r)**cycles)
                    assert branch_laws[PATHS[0], 1] == 0
                checks += 1
    print(f"{checks} missed-exchange and zero-temperature controls passed")


def verify_continuum_and_echo():
    checks = 0
    for q in (0, 0.09, 0.3, 0.5):
        for exposure in (0.03, 0.25, 1.2, 4):
            steps = 32768
            r = exposure / steps
            c = (1 - r)**steps
            s = ((1 - (1 - q) * r) * (1 - q * r))**steps
            assert abs(c - exp(-exposure)) < 1e-5
            assert abs(s - exp(-exposure)) < 1e-5
            u = np.kron(exchange_unitary(min(exposure, 1)),
                        exchange_unitary(min(exposure, 1)))
            for incoming in TWO_BITS:
                # The incoming cells can be held as a classical calibration tag.
                initial = np.zeros(16, dtype=complex)
                xa, xb = incoming
                initial[np.ravel_multi_index((1, xa, 0, xb), (2,)*4)] = 1 / sqrt(2)
                initial[np.ravel_multi_index((0, xa, 1, xb), (2,)*4)] = 1j / sqrt(2)
                returned = u.conj().T @ (u @ initial)
                assert np.allclose(returned, initial, rtol=0, atol=1e-14)
                checks += 1
    print(f"{checks} continuum-limit and coherent reversal controls passed")


if __name__ == "__main__":
    verify_instrument()
    verify_gap()
    verify_continuum_and_echo()
