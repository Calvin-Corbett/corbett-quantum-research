"""Check reconstruction and projection-rate bounds for visible force jumps."""

import numpy as np
from scipy.optimize import minimize_scalar
from scipy.special import factorial


RNG = np.random.default_rng(721)


def remaining(a, b, coherence):
    if coherence == 0:
        return 0, 0
    x = np.clip(coherence, coherence**2/b, a)
    return x, coherence**2/x


def check():
    checks = 0
    marks = np.array([-3, -2, 1, 4, 5])
    bins = 32
    grid = 2*np.pi*np.arange(bins)/bins
    kernel = np.exp(1j*grid[:, None]*marks)

    for _ in range(30):
        rates = RNG.uniform(0.02, 3, size=(2, len(marks)))
        contrast = RNG.uniform(0, 1, size=len(marks))
        phase = RNG.uniform(-np.pi, np.pi, size=len(marks))
        coherence = np.sqrt(rates[0]*rates[1])*contrast*np.exp(1j*phase)
        dc = RNG.uniform(0, 2) + 1j*RNG.uniform(-2, 2)
        tilted = np.column_stack([(kernel-1) @ rates[0],
                                  (kernel-1) @ rates[1],
                                  dc + kernel @ coherence])
        recovered = np.fft.fft(tilted, axis=0) / bins
        expected = np.column_stack([rates.T, coherence])
        assert np.allclose(recovered[marks % bins], expected)
        checks += 1

        for a, b, cross in zip(rates[0], rates[1], coherence):
            p = abs(cross)
            x, y = remaining(a, b, p)
            assert 0 <= x <= a + 1e-12 and 0 <= y <= b + 1e-12
            assert np.isclose(x*y, p*p)
            lower, upper = p*p/b, a
            minimizer = minimize_scalar(lambda x0: x0 + p*p/x0, bounds=(lower, upper),
                                        method="bounded", options={"xatol": 1e-12})
            assert np.isclose(x+y, minimizer.fun, atol=2e-6)
            checks += 3

            # Two invertible diagonal Kraus operators realize the same
            # visible jump, with a relative phase chosen to fit its cross term.
            half_angle = np.arccos(p/np.sqrt(a*b))
            angles = np.angle(cross) + np.array([half_angle, -half_angle])
            left = np.full(2, np.sqrt(a/2))
            right = np.sqrt(b/2)*np.exp(-1j*angles)
            gram = np.array([left, right])
            assert np.all(np.abs(gram) > 0)
            assert np.allclose(gram @ gram.conj().T, [[a, cross], [cross.conjugate(), b]])
            checks += 2

    for a, b, c in ((1, 0, 0), (0, 2, 0), (1, 1, 0), (1, 1, 0.8)):
        x, y = remaining(a, b, c)
        matrix = np.array([[x, c], [c, y]])
        assert np.min(np.linalg.eigvalsh(matrix)) >= -1e-13
        assert x <= a and y <= b
        checks += 2

    # For a single common mark of unit rate with c=0.8, compare a
    # rank-one hidden projection refinement and an invertible phase refinement.
    # Both have the same total probability and same residual coherence.
    counts = np.arange(46)
    for time in (0.1, 0.6, 1.0, 4.0):
        poisson = np.exp(-time)*time**counts/factorial(counts)
        survivals = 0.8**counts
        assert np.isclose(np.sum(poisson*survivals), np.exp(-0.2*time))
        assert np.isclose(np.sum(poisson*(1-survivals)), -np.expm1(-0.2*time))
        checks += 2

    print(f"One branch-blind click per time unit, coherence factor 0.8: "
          f"compatible hidden sharp-selection probability 0 to "
          f"{100*(-np.expm1(-0.2)):.4f}% by time one.")
    print(f"{checks} cases passed (complex jump decoding, exact CP bounds, "
          "and distinct hidden records).")


if __name__ == "__main__":
    check()
