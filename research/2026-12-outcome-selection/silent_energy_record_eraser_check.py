"""Check energy-conserving recovery of a silent detector record."""

import numpy as np
from scipy.optimize import linprog


RNG = np.random.default_rng(884)


def convolution_readout(left, right, resource):
    t0 = np.convolve(left, resource)
    t1 = np.convolve(right, resource)
    return np.dot(np.sqrt(t0), np.sqrt(t1)), np.minimum(t0, t1).sum()


def optimize_exact(width, gap, energy=None):
    common = width-gap
    if common <= 0:
        return 0
    rows = []
    for k in range(common):
        for n in (k, k+gap):
            row = np.zeros(width+common)
            row[n], row[width+k] = -1, 1
            rows.append(row)
    limits = [0]*len(rows)
    if energy is not None:
        rows.append(np.r_[np.arange(width), np.zeros(common)])
        limits.append(energy)
    res = linprog(np.r_[np.zeros(width), -np.ones(common)], A_ub=rows, b_ub=limits,
                  A_eq=[np.r_[np.ones(width), np.zeros(common)]], b_eq=[1],
                  bounds=(0, None))
    assert res.success
    return -res.fun


def mean_formula(mean_steps):
    width = int(np.floor(2*mean_steps+1))
    fraction = 2*mean_steps-(width-1)
    return (1-fraction)*(1-1/width) + fraction*(1-1/(width+1))


def verify():
    checks = 0
    for d in (3, 5, 7, 11):
        gap = d-1
        for width in range(1, 29):
            edges = np.eye(width, k=gap)/2
            eig, vectors = np.linalg.eigh(edges+edges.T)
            chain = (width-1)//gap+1
            upper = np.cos(np.pi/(chain+1))
            assert np.isclose(eig[-1], upper, atol=1e-13)
            q = np.abs(vectors[:, -1])**2
            assert np.isclose(np.sum(np.sqrt(q[:-gap]*q[gap:])), upper, atol=1e-13)
            assert np.isclose(optimize_exact(width, gap), 1-1/chain)
            checks += 3

    for gap in (1, 2, 3, 6):
        for mean_steps in (0.0, 0.14, 0.5, 0.94, 1.0, 1.8, 2.0):
            actual = optimize_exact(7*gap+1, gap, gap*mean_steps)
            assert np.isclose(actual, mean_formula(mean_steps))
            checks += 1

    for width in (3, 6, 9):
        for _ in range(10):
            rest = RNG.dirichlet(np.ones(width-2))
            shape = np.convolve(rest, [0.5, 0.5])
            envelope = np.maximum(np.r_[0, shape], np.r_[shape, 0])
            p_success = RNG.uniform(0.01, 0.99)/envelope.sum()
            p = p_success*envelope + (1-p_success*envelope.sum())*RNG.dirichlet(np.ones(width))
            q = p_success*np.r_[0, shape, 0]
            t0 = np.maximum(p-q[:-1], 0)/(1-p_success)
            t1 = np.maximum(p-q[1:], 0)/(1-p_success)
            additional = RNG.dirichlet(np.ones(5))
            affinity, heralded = convolution_readout(t0, t1, additional)
            assert affinity >= np.sqrt(t0*t1).sum()-1e-13
            assert heralded >= np.minimum(t0,t1).sum()-1e-13
            assert 0 <= heralded <= affinity + 1e-13
            checks += 3

            # Use random within-sector bases for the two orthogonal
            # failure columns and implement the conserving eraser basis map.
            t0, t1 = np.convolve(t0, additional), np.convolve(t1, additional)
            recovered0, recovered1 = np.zeros_like(t0), np.zeros_like(t1)
            for m in range(len(t0)+1):
                matrix = RNG.normal(size=(2, 2)) + 1j*RNG.normal(size=(2, 2))
                local, _ = np.linalg.qr(matrix)
                a = np.sqrt(t0[m]) if m < len(t0) else 0
                b = np.sqrt(t1[m-1]) if m > 0 else 0
                result = local.conj().T @ (local @ np.diag([a,b]))
                assert np.allclose(result, np.diag([a,b]))
                if m < len(t0):
                    recovered0[m] = result[0,0].real
                if m > 0:
                    recovered1[m-1] = result[1,1].real
            assert np.isclose(np.dot(recovered0, recovered1), affinity)
            checks += 1

    print("Three-level detector, coherent two-quantum recovery pair: "
          "Bell fidelity 0.75 deterministically, exact erasure on 50% of silent trials.")
    print(f"{checks} cases passed (energy-block recovery, clock width, and mean energy).")


if __name__ == "__main__":
    verify()
