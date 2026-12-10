"""Check equal-impulse force tests for Gaussian or jump feedback records."""

import numpy as np
from scipy.integrate import quad
from scipy.special import ndtr
from scipy.stats import norm


RNG = np.random.default_rng(253)


def verify():
    checks = 0
    for n, dt in ((8, 0.03), (16, 0.08), (24, 0.15)):
        center = np.full(n, 0.5)
        gain_kernel = np.array([0.15, 0.23, 0.62])
        impulse = np.sum(center)*dt

        for _ in range(40):
            profile = RNG.uniform(-0.4, 0.4, size=n)
            profile -= profile.mean()
            profile *= 0.49 / np.max(np.abs(profile))
            beta, rate, local_std = RNG.uniform(0.1, 2, size=3)
            shape = lambda gain: np.convolve(gain, gain_kernel, mode="full")
            plus, minus, flat = [shape(gain) for gain in
                                 (center + profile, center - profile, center)]
            assert np.allclose([plus.sum(), minus.sum(), flat.sum()], impulse/dt)
            correlated_phase = RNG.normal(0, 0.3, size=len(flat))
            loss = lambda w: (local_std**2 + dt*np.sum((correlated_phase + 2*beta*w)**2))/2
            curvature = loss(plus) + loss(minus) - 2*loss(flat)
            q = dt*np.sum(shape(profile)**2)
            phase = 4*beta*np.sqrt(rate)*impulse
            recovered = phase**2*q / (4*impulse**2*curvature)
            assert np.isclose(curvature, 4*beta**2*q)
            assert np.isclose(recovered, rate)
            checks += 3

        for duty in (0.125, 0.25, 0.5, 0.75, 0.875):
            n_on = round(n*duty)
            assert n_on/n == duty
            binary = np.r_[np.ones(n_on), np.zeros(n-n_on)]
            corrected = duty * np.ones(n)
            span = dt*np.sum(binary**2 - corrected**2)
            assert np.isclose(span, n*dt*duty*(1-duty))
            checks += 1

    for time in (0.3, 0.6, 2):
        for rate in (0.1, 0.7, 3):
            mean = 2*np.sqrt(rate*time)
            overlap = quad(lambda y: np.sqrt(norm.pdf(y-mean)*norm.pdf(y+mean)),
                           -12, 12)[0]
            assert np.isclose(overlap, np.exp(-2*rate*time))
            checks += 1

    for beta, jump_rate in ((0.2, 0.1), (0.65, 2.1), (1.2, 4.7)):
        wave = np.r_[np.full(6, -0.5), np.full(6, 0.5)]
        dt = 0.1
        for delta in (0.001, 0.002, 0.005):
            # Use stable trigonometric forms for the crossover near zero.
            jumps = 2*beta*delta*wave
            curvature = 4*jump_rate*dt*np.sum(np.sin(jumps/2)**2)
            approximation = jump_rate*dt*np.sum(jumps**2 - jumps**4/12)
            assert np.isclose(curvature, approximation, rtol=2e-9)
            checks += 1
        true_second = 8*beta**2*jump_rate*dt*np.sum(wave**2)
        true_fourth = -32*beta**4*jump_rate*dt*np.sum(wave**4)
        inferred_rate = (-true_second**2/(2*true_fourth)
                         * dt*np.sum(wave**4)/(dt*np.sum(wave**2))**2)
        assert np.isclose(inferred_rate, jump_rate)
        checks += 1

    base = (1 + np.array([-1, 1])*np.sqrt(0.75))/(2 * (1+(0.4/0.3)**2))
    beta_squared = 0.3**2/(4*base)
    phase = 0.3
    curve = beta_squared
    successes = ndtr(2*np.sqrt(base))
    print(f"Matched phase {phase:g} rad, log-visibility curvatures {curve}.")
    print(f"Raw-record success inferred from the feedback gain: {successes}.")
    print(f"{checks} cases passed (matched impulses, noise covariance, and jump signals).")


if __name__ == "__main__":
    verify()
