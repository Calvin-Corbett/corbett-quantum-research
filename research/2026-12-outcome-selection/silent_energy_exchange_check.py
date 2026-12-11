"""Check silent-trial entanglement bounds without assuming population preservation."""

import numpy as np


RNG = np.random.default_rng(593)
Y = np.array([[0, -1j], [1j, 0]])
SPIN_FLIP = np.kron(Y, Y)
BELL = np.eye(2).ravel()/np.sqrt(2)


def concurrence(rho):
    r = rho @ SPIN_FLIP @ rho.conj() @ SPIN_FLIP
    spectrum = np.sqrt(np.maximum(np.linalg.eigvals(r).real, 0))
    return max(0.0, 2*np.max(spectrum)-spectrum.sum())


def unitary():
    z = RNG.normal(size=(2, 2)) + 1j*RNG.normal(size=(2, 2))
    return np.linalg.qr(z)[0]


def failure(p, q):
    d = len(p)
    states = np.zeros((2, 2, d+2), dtype=complex)
    for m in range(d+1):
        strengths = np.array([p[m] if m < d else 0, p[m-1] if m > 0 else 0])
        strengths = np.sqrt(np.maximum(strengths-q[m], 0))
        # Rest energy index n+1 leaves room for n=-1, for a fixed
        # ancillary energy offset. Both basis states have total energy m.
        selected = unitary() @ np.diag(strengths)
        states[:, 0, m+1] = selected[0]
        states[:, 1, m] = selected[1]
    return states/np.sqrt(1-q.sum())


def threshold_certificate(p, q, states):
    normal = 1-q.sum()
    r0 = np.r_[0, (p-q[:-1])/normal, 0]
    r1 = np.r_[0, (p-q[1:])/normal, 0]
    tail0 = np.cumsum(r0[::-1])[::-1]
    tail1 = np.cumsum(r1[::-1])[::-1]
    rest = np.sum(np.abs(states)**2, axis=1)
    real0 = np.cumsum(rest[0, ::-1])[::-1]
    real1 = np.cumsum(rest[1, ::-1])[::-1]
    assert np.all(real0 <= tail0 + 1e-11)
    assert np.all(real1 >= tail1 - 1e-11)
    assert np.all(tail0 <= tail1 + 1e-11)
    return min(np.sqrt(np.maximum(tail0*tail1, 0))
               + np.sqrt(np.maximum((1-tail0)*(1-tail1), 0)))


def apply(rho, states):
    kraus = states.transpose(2, 1, 0)
    return sum((np.kron(np.eye(2), op) @ rho @ np.kron(np.eye(2), op.conj().T)
                for op in kraus), start=np.zeros((4, 4), dtype=complex))


def check():
    checks = 0
    for d in (3, 4, 6, 9, 18):
        for _ in range(25):
            shape = np.convolve(RNG.dirichlet(np.ones(d-2)), [0.5, 0.5])
            envelope = np.maximum(np.r_[0, shape], np.r_[shape, 0])
            prob = RNG.uniform(0.02, 0.98)/envelope.sum()
            p = prob*envelope + (1-prob*envelope.sum())*RNG.dirichlet(np.ones(d))
            q = prob*np.r_[0, shape, 0]
            states = failure(p, q)
            witness = threshold_certificate(p, q, states)
            rho = states.reshape(4, -1) @ states.reshape(4, -1).conj().T/2
            actual = concurrence(rho)
            mean = np.arange(d) @ p
            assert actual <= witness + 1e-9
            assert witness <= 1-prob**3/(216*mean**2*(1-prob)) + 1e-12
            assert np.allclose(np.einsum("ien,jen->ij", states.conj(), states), np.eye(2))
            checks += 3

            # Arbitrary local unitary recovery between two failure maps
            # cannot undo the one-sided concurrence contraction.
            recovery = np.kron(np.eye(2), unitary())
            after = apply(recovery @ rho @ recovery.conj().T, states)
            assert concurrence(after) <= actual**2 + 2e-8
            checks += 1

    for d in (3, 5, 7, 11):
        p = np.ones(d)/d
        q = np.r_[0, np.ones(d-1)/d, 0]
        states = failure(p, q)
        witness = threshold_certificate(p, q, states)
        choi = apply(np.outer(BELL, BELL), states)
        assert witness < 1e-7
        assert concurrence(choi) < 1e-7
        checks += 2
    print("Optimal three-level reference: 2/3 exact clicks, zero concurrence "
          "on silence even with energy-changing outputs.")
    print(f"{checks} cases passed (energy tails, arbitrary failure rotations, "
          "and concurrence contraction).")


if __name__ == "__main__":
    check()
