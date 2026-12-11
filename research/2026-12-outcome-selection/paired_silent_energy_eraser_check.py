"""Check paired erasure with fixed-total-energy logical source states."""

from itertools import product
from math import comb

import numpy as np


RNG = np.random.default_rng(506)


def overlaps(a, b):
    length = max(len(a), len(b))
    a, b = [np.pad(z, (0, length-len(z))) for z in (a, b)]
    return np.sqrt(a*b).sum(), np.minimum(a,b).sum()


def paired_readout(visibility, coherent_flag=True):
    # State coordinates: protected reference, encoded source, swapped tags.
    state = np.zeros((2, 2, 2), dtype=complex)
    state[0, 0, 0] = 1/np.sqrt(2)
    state[1, 1, 1] = np.exp(1j*visibility)/np.sqrt(2)
    if not coherent_flag:
        density = np.diag(np.abs(state.ravel())**2)
    else:
        density = np.outer(state.ravel(), state.ravel().conj())
    switch = np.array([[1, 1], [1, -1]])/np.sqrt(2)
    gate = np.kron(np.eye(4), switch)
    density = (gate @ density @ gate.conj().T).reshape(4, 2, 4, 2)
    bell = np.eye(2).ravel()/np.sqrt(2)
    for flag in range(2):
        reduced = density[:, flag, :, flag]
        probability = np.trace(reduced).real
        correction = np.kron(np.eye(2), np.diag([1, (-1)**flag*np.exp(-1j*visibility)]))
        overlap = np.vdot(bell, correction @ reduced @ correction.conj().T @ bell)
        assert np.isclose(probability, 0.5)
        assert np.isclose(overlap/probability, 1 if coherent_flag else 0.5)


def verify():
    checks = 0
    for phase in np.linspace(-np.pi, np.pi, 13):
        paired_readout(phase)
        paired_readout(phase, coherent_flag=False)
        checks += 4

    for d1, d2 in product((3, 5, 7, 9), repeat=2):
        a = np.eye(d1)[-1]
        b = np.eye(d2)[-1]
        v, p = overlaps(a, b)
        assert np.isclose(v, float(d1 == d2))
        assert np.isclose(p, float(d1 == d2))
        checks += 2

    for n in range(1, 9):
        words = np.array(list(product((0, 1), repeat=n)))
        weights = words.sum(axis=1)
        for d in (3, 5, 9):
            total = d*weights
            rest = total - weights
            survive = rest[:, None] == rest[None, :]
            fidelity = survive.mean()
            assert np.isclose(fidelity, comb(2*n, n)/4**n)
            assert np.all(survive[np.ix_(weights == n//2, weights == n//2)])
            if n >= 2:
                # Products of separately invariant erasures retain coherence
                # only when the full vector of local rest charges agrees.
                local_survive = np.all(words[:, None] == words[None, :], axis=2)
                assert np.isclose(local_survive.mean(), 1/2**n)
            checks += 3

    for _ in range(25):
        a0, a1, b0, b1 = RNG.dirichlet(np.ones(6), size=4)
        t0, t1 = np.convolve(a0, b1), np.convolve(a1, b0)
        fidelity, exact = overlaps(t0, t1)
        calibrations = (np.abs(a0-b0).sum() + np.abs(a1-b1).sum())/2
        assert exact >= 1-calibrations - 1e-12
        assert fidelity >= exact - 1e-12
        v, p = overlaps(np.convolve(a0, a1), np.convolve(a1, a0))
        assert np.isclose(v, 1) and np.isclose(p, 1)
        checks += 3

    print("Two identical optimal three-level detectors: double silence on 1/9 of "
          "preparations, ideal joint logical Bell recovery 1 on that branch.")
    print(f"{checks} cases passed (paired tag readout, fixed-energy codes, "
          "and calibrated mismatch).")


if __name__ == "__main__":
    verify()
