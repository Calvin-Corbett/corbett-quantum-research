"""Verify energy-conserving relay outcomes and the loss–readout tradeoff."""

import numpy as np
from scipy.optimize import minimize_scalar


RNG = np.random.default_rng(405)
SIGNS = np.eye(2)


def relay(eta, visibility):
    return np.array([
        [[0.5, sign*np.sqrt(eta)*visibility/2, 0],
         [sign*np.sqrt(eta)*visibility/2, eta/2, 0],
         [0, 0, (1-eta)/2]]
        for sign in (1, -1)
    ])


def optimal_effects(eta, accept, phase=0):
    valid = (1+eta)/2
    if accept <= eta:
        x = y = accept
        vacuum = 0.0
    elif accept <= valid:
        y, x = eta, 2*accept-eta
        vacuum = 0.0
    else:
        x, y = 1.0, eta
        vacuum = 2*(accept-valid)/(1-eta)
    return np.array([
        [[x, sign*np.sqrt(x*y/eta)*np.exp(1j*phase), 0],
         [sign*np.sqrt(x*y/eta)*np.exp(-1j*phase), y/eta, 0],
         [0, 0, vacuum]]
        for sign in (1, -1)
    ])/2


def contrast(eta, accept):
    if accept <= eta:
        return 1.0
    if accept <= (1+eta)/2:
        return np.sqrt(eta*(2*accept-eta))/accept
    return np.sqrt(eta)/accept


def check():
    checks = 0
    for eta in (0.05, 0.25, 0.6, 0.91, 0.999):
        for v in (0, 0.23, 0.96, 1):
            states = relay(eta, v)
            for accept in (0.001, 0.9*eta, eta, (1+3*eta)/4, (1+eta)/2, 0.9999, 1):
                effects = optimal_effects(eta, accept)
                assert all(min(np.linalg.eigvalsh(e)) >= -1e-12 for e in effects)
                assert min(np.linalg.eigvalsh(np.eye(3)-effects.sum(axis=0))) >= -1e-12
                assert np.isclose(np.einsum("sij,ji->", states, effects.sum(axis=0))/2, accept)
                correct = np.einsum("sij,sji->", states, effects)/2
                expected = (1+v*contrast(eta, accept))/2
                assert np.isclose(correct/accept, expected)
                checks += 4

            regular = np.diag([np.sqrt(eta),1])
            survival = np.diag([1,np.sqrt(eta)])
            assert np.allclose(regular @ survival, np.sqrt(eta)*SIGNS)
            if v < 1:
                assert all(np.linalg.det(s[:2,:2]) > 0 for s in states)
            checks += 2

    for eta in np.linspace(0.02, 0.999, 30):
        # Recreate the stored phase state after the return on the
        # verified one-excitation subspace.
        before = np.array([np.sqrt(eta), 1])/np.sqrt(1+eta)
        success = before * np.array([1, np.sqrt(eta)])
        assert np.allclose(success/np.linalg.norm(success), np.ones(2)/np.sqrt(2))
        assert np.isclose(np.linalg.norm(success)**2, 2*eta/(1+eta))
        numerical = minimize_scalar(lambda b: -2*min(1-b, eta*b), bounds=(0,1),
                                    method="bounded", options={"xatol": 1e-12})
        assert np.isclose(-numerical.fun, 2*eta/(1+eta), atol=2e-8)
        checks += 3

    print("Forward eta=0.6: exact click acceptance 0.60 in the absence of phase leakage.")
    print("Return eta=0.6: pre-emphasis gives 0.75 restoration on a heralded return.")
    print(f"{checks} cases passed (exact clicks, optimal abstention, and heralded return).")


if __name__ == "__main__":
    check()
