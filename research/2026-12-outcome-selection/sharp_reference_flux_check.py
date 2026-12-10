"""Check the energy-flux bound for silent weak-click trials."""

import cvxpy as cp
import numpy as np


RNG = np.random.default_rng(1405)


def rate_load(w, incoming):
    shifted = np.r_[w[1:], 0]
    x = np.maximum(incoming - w, 0)
    y = np.maximum(incoming - shifted, 0)
    return np.sum((np.sqrt(x)-np.sqrt(y))**2)/2


def flat_rate(flux, width):
    q = np.full(width, 1/width)
    incoming = q.copy()
    incoming[-1] = (flux - (width-1)/2)/width
    assert incoming[-1] >= 1/width - 1e-14
    return rate_load(q, incoming)


def conic_optimum(d, flux):
    retained = cp.Variable(d-2, nonneg=True)
    incoming = cp.Variable(d-1, nonneg=True)
    root = cp.Variable(d-1, nonneg=True)
    w = (cp.hstack([retained, 0]) + cp.hstack([0, retained]))/2
    shifted = cp.hstack([w[1:], 0])
    x, y = incoming-w, incoming-shifted
    constraints = [cp.sum(retained) == 1, x >= 0, y >= 0,
                   np.arange(1, d) @ incoming <= flux,
                   cp.SOC(x+y, cp.vstack([x-y, 2*root]), axis=0)]
    program = cp.Problem(cp.Minimize(cp.sum(x+y)/2 - cp.sum(root)), constraints)
    program.solve(solver="CLARABEL")
    assert program.status in (cp.OPTIMAL, cp.OPTIMAL_INACCURATE)
    return program.value


def check():
    checks = 0
    for d in (3, 4, 6, 11, 40):
        levels = np.arange(1, d)
        for _ in range(25):
            retained = RNG.dirichlet(np.ones(d-2))
            w = np.convolve(retained, [0.5, 0.5])
            shifted = np.r_[w[1:], 0]
            incoming = np.maximum(w, shifted) + RNG.uniform(0.001, 0.5, d-1)
            flux = levels @ incoming
            moment = levels @ w
            weight = np.sqrt(levels) @ np.abs(w - shifted)
            assert moment >= 1.5 - 1e-13
            assert weight >= 1/np.sqrt(2*moment-1) - 1e-13
            assert rate_load(w, incoming) >= 1/(4*flux**2) - 1e-13
            checks += 3

            step = min(1e-4, 0.1/incoming.sum())
            p = np.r_[1 - step*incoming.sum(), step*incoming]
            q = step*np.r_[0, w, 0]
            failed0, failed1 = np.maximum(p - q[:-1], 0), np.maximum(p - q[1:], 0)
            loss = np.sum((np.sqrt(failed0)-np.sqrt(failed1))**2)/2
            assert loss/(1-step) >= step/(4*flux**2*(1-step))-1e-15
            checks += 1

    for d in (3, 4, 8):
        assert np.isclose(conic_optimum(d, 1.5), 0.25, atol=1e-5)
        checks += 1
        for flux in (2.0, 3.2, 7.5):
            optimum = conic_optimum(d, flux)
            assert optimum >= 1/(4*flux**2) - 1e-8
            assert optimum <= flat_rate(flux, 2) + 1e-7
            checks += 2

    for flux in (2, 4, 10, 30, 100, 1000):
        width = 2*round(flux/2)
        ratio = flat_rate(flux, width)*4*flux**2
        assert 1-1e-10 <= ratio <= 1 + 1/flux
        if flux in (10, 100, 1000):
            print(f"Reference flux/click rate {flux:4}: upper-to-lower dephasing ratio {ratio:.8f}.")
        checks += 1

    print(f"{checks} cases passed (weighted variation, flux optimum, and sharp asymptote).")


if __name__ == "__main__":
    check()
