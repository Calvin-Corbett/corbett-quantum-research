"""Check a coherent receiver and its exact-decision boundary under amplifier loss."""

from math import ceil, log, sqrt

import numpy as np
from scipy.special import gammaln
from sympy import Matrix, factorial


def undetected_sector(seed, difference, lost_signal, lost_idler, gain, eta_s, eta_i):
    """Unnormalized conditional Fock amplitudes, from the beam-splitter loss dilation."""
    assert difference == seed - lost_signal + lost_idler
    m = np.arange(600)
    n_s = m + max(0, difference)
    n_i = m + max(0, -difference)
    k = n_i + lost_idler
    log_weight = (gammaln(k + seed + 1) - 0.5 * (
        gammaln(seed + 1) + gammaln(lost_signal + 1) + gammaln(lost_idler + 1)
        + gammaln(n_s + 1) + gammaln(n_i + 1)))
    weight = np.exp(log_weight) * (gain**(-(seed + 1)/2)
        * (1 - 1 / gain)**(k/2)
        * eta_s**(n_s/2) * eta_i**(n_i/2)
        * (1 - eta_s)**(lost_signal/2) * (1 - eta_i)**(lost_idler/2))
    return weight


def sector_parameters(gain, signal_eta):
    t = signal_eta * (1 - 1 / gain)
    alpha = 1 / (gain * (1 - t))
    scale = (1 - signal_eta) / (1 - t)
    return t, alpha, scale


def verify_sector_vectors():
    checks = 0
    for gain in (1.02, 1.4, 2, 5, 11):
        for eta in (0.05, 0.25, 0.5, 0.8, 0.95):
            t, alpha, scale = sector_parameters(gain, eta)
            for j in (0, 1, 4, 11):
                p0 = alpha * (1-alpha)**j
                p1 = p0 * alpha * scale * (j + 1 + t)
                blank = undetected_sector(0, -j, j, 0, gain, eta, 1)
                seeded = undetected_sector(1, -j, j+1, 0, gain, eta, 1)
                assert np.isclose(blank @ blank, p0, rtol=1e-9, atol=1e-15)
                assert np.isclose(seeded @ seeded, p1, rtol=1e-9, atol=1e-15)
                observed_overlap = (blank @ seeded) / np.linalg.norm(blank) / np.linalg.norm(seeded)
                assert np.isclose(observed_overlap, sqrt((j+1)/(j+1+t)), atol=1e-11)
                d = j + 1
                blank = undetected_sector(0, d, 0, d, gain, 1, eta)
                seeded = undetected_sector(1, d, 0, d-1, gain, 1, eta)
                assert np.allclose(blank / np.linalg.norm(blank),
                                   seeded / np.linalg.norm(seeded), atol=1e-11)
                checks += 1
    print(f"{checks} coherent conditional-sector cases passed")


def verify_inverse_receiver():
    checks = 0
    for gain in (1.01, 1.5, 2, 4, 10, 50):
        for eta in (0.02, 0.4, 0.65, 0.9, 1):
            t, alpha, _ = sector_parameters(gain, eta)
            for idler_eta in (0.5, 0.8, 0.99, 1):
                k = sqrt(t / idler_eta)
                if k >= 1:
                    continue
                signal = (sqrt(eta*gain) - k*sqrt(idler_eta*(gain-1))) / sqrt(1-k*k)
                original_idler = (sqrt(eta*(gain-1)) - k*sqrt(idler_eta*gain))
                assert abs(original_idler) < 1e-13
                dark_mean = k*k * (1-idler_eta) / (1-k*k)
                annihilation_loss = (1-eta) / (1-k*k)
                assert np.isclose(signal**2 + annihilation_loss - dark_mean, 1)
                if idler_eta == 1:
                    assert np.isclose(signal**2, eta*alpha)
                    assert dark_mean == 0
                else:
                    assert dark_mean > 0
                checks += 1
    print(f"{checks} physical decoder and noise-floor cases passed")


def optimal_joint(gain, eta):
    t, alpha, scale = sector_parameters(gain, eta)
    beta = 1 - alpha
    stop = 2 + ceil(log(1e-16) / log(beta))
    j = np.arange(stop)
    inv_mean = (1-beta*beta) * np.sum((beta*beta)**j / (j + 1 + t))
    spread = 2*beta / (alpha*(1+beta))
    exclusive = eta*alpha**2
    favored = exclusive + alpha*scale*t * (1 + (spread-t)*inv_mean/2)
    improvement = 0.
    for delta in (0, 1, 2):
        p = j + delta + 1
        q = j + 1
        common = alpha**3 * scale * beta**(2*j+delta) / 2
        a, b = common * (p+t), common * (q+t)
        overlap = np.sqrt((p*q) / ((p+t)*(q+t)))
        balanced = p*q <= (q+t)**2
        improvement += (1 if delta == 0 else 2) * np.sum(
            (np.sqrt(b)-overlap*np.sqrt(a))**2 * balanced)
    return favored + improvement


def direct_joint(gain, eta):
    t, alpha, scale = sector_parameters(gain, eta)
    j = np.arange(380)
    p0 = alpha*(1-alpha)**j
    p1 = p0*alpha*scale*(j+1+t)
    c = np.sqrt((j+1)/(j+1+t))
    weights = np.outer(p1, p0)/2
    least = np.minimum(weights, weights.T)
    most = np.maximum(weights, weights.T)
    overlaps = np.outer(c, c)
    failure = np.where(most*overlaps**2 <= least, 2*np.sqrt(least*most)*overlaps,
                       least + most*overlaps**2)
    return eta*alpha**2 + (weights + weights.T - failure).sum()


def verify_joint_measurement():
    checks = 0
    for gain in (1.2, 1.8, 3, 6, 10, 20):
        for eta in (0.05, 0.2, 0.45, 0.67, 0.88):
            p = optimal_joint(gain, eta)
            assert np.isclose(p, direct_joint(gain, eta), rtol=0, atol=2e-7)
            _, alpha, _ = sector_parameters(gain, eta)
            assert p >= eta*alpha - 1e-12
            assert p <= 1
            checks += 1
    eta = 0.5
    _, alpha, _ = sector_parameters(10, eta)
    print(f"{checks} joint optimum controls passed")
    print(f"G=10, eta=0.5: number={eta*alpha**2:.8f}, inverse={eta*alpha:.8f}, "
          f"optimal joint={optimal_joint(10, eta):.8f}")


def verify_support_span():
    checks = 0
    for seed in (0, 1, 2):
        for difference in range(-3, 4):
            q = max(0, -difference) + max(0, difference-seed) + seed
            for size in (2, 4, 7):
                polynomials = Matrix(size, size, lambda m, j:
                                     factorial(m + q + j) / factorial(m + q))
                expected = np.prod([int(factorial(i)) for i in range(size)])
                assert polynomials.det() == int(expected)
                checks += 1
    print(f"{checks} exact polynomial-span controls passed")


if __name__ == "__main__":
    verify_sector_vectors()
    verify_inverse_receiver()
    verify_joint_measurement()
    verify_support_span()
