"""Check the matter-excitation budget of a real spacetime pointer kernel."""

import numpy as np
from scipy.integrate import quad


def centered_cosine_statistics(angle):
    x, weights = np.polynomial.legendre.leggauss(42)
    weight = weights/2
    offset = -2*np.sin(angle*x/2)**2
    mean_offset = weight @ offset
    return 1+mean_offset, weight @ (offset-mean_offset)**2


def kernel_checks(rng):
    for _ in range(96):
        # One time window, with each column a different spatial profile component.
        bins = int(rng.integers(2, 10))
        angle = rng.uniform(.002, 9)
        endpoints = np.linspace(-1, 1, bins+1)
        midpoint = (endpoints[:-1]+endpoints[1:])/2
        f = rng.normal(size=(bins, 5))
        zero = f.mean(axis=0)
        budget = np.mean(np.sum(f*f, axis=1))/np.dot(zero, zero)
        frequency = (np.exp(1j*angle*midpoint) @ f) * np.sinc(angle/(np.pi*bins))/bins
        mu, variance = centered_cosine_statistics(angle)
        lower = max(0, abs(mu)-np.sqrt((budget-1)*variance))
        response = np.linalg.norm(frequency)/np.linalg.norm(zero)
        assert response >= lower-1e-13

        # Without sign reversals in time, every component lies on a common arc.
        angle = rng.uniform(0, np.pi/2)
        signed_nonnegative = abs(f)*rng.choice([-1, 1], size=5)
        zero = signed_nonnegative.mean(axis=0)
        frequency = (np.exp(1j*angle*midpoint) @ signed_nonnegative)
        frequency *= np.sinc(angle/(np.pi*bins))/bins
        assert np.linalg.norm(frequency) >= np.cos(angle)*np.linalg.norm(zero)-1e-13
    print("96 signed vector-kernel and nonnegative arc controls passed")


def extremizer_checks(rng):
    nodes, weights = np.polynomial.legendre.leggauss(72)
    weights /= 2
    for _ in range(84):
        angle = np.exp(rng.uniform(-6, 2.2))
        cosine_offset = -2*np.sin(angle*nodes/2)**2
        mu_offset = weights @ cosine_offset
        mu, variance = centered_cosine_statistics(angle)
        max_useful = mu**2/variance
        allowable = rng.uniform(0, 2)*max_useful
        factor = np.sign(mu)*np.sqrt(min(allowable, max_useful)/variance)
        shape = 1-factor*(cosine_offset-mu_offset)
        expected = max(0, abs(mu)-np.sqrt(allowable*variance))
        response = weights @ (shape*np.exp(1j*nodes*angle))
        assert np.isclose(abs(response), expected, atol=4e-9, rtol=0)
        assert np.isclose(weights @ shape, 1, atol=4e-9, rtol=0)
        actual_budget = weights @ (shape**2)
        assert np.isclose(actual_budget, 1+min(allowable, max_useful), rtol=2e-10)
    angle = 0.002
    mu, variance = centered_cosine_statistics(angle)
    assert np.isclose((1+mu**2/variance)*angle**4, 45, rtol=2e-6)
    print("84 sharp kernel and notch extremizers plus the short-window limit passed")


def overlap_length(interval, time, y):
    return max(0, min(time, y)-max(0, y-interval))


def finite_time_checks(rng):
    for _ in range(72):
        interval, time = np.exp(rng.uniform(-1.5, 1.5, 2))
        omega = rng.uniform(.03, 4)
        split = sorted({0, interval, time, interval+time})
        coherence = sum(quad(lambda y: (overlap_length(interval, time, y)/interval)**2,
                             a, b, epsabs=1e-13)[0] for a, b in zip(split, split[1:]))
        covariance = lambda lag: max(0, interval-lag)/interval**2
        direct = 2*quad(lambda lag: (time-lag)*covariance(lag), 0, min(time, interval))[0]
        assert np.isclose(coherence, direct)
        assert coherence <= time+1e-13

        def squared_amplitude(y):
            length = overlap_length(interval, time, y)
            return (2*np.sin(omega*length/2)/(omega*interval))**2

        transition = sum(quad(squared_amplitude, a, b)[0]
                         for a, b in zip(split, split[1:]))
        direct_transition = 2*quad(
            lambda lag: (time-lag)*covariance(lag)*np.cos(omega*lag),
            0, min(time, interval), epsabs=1e-13)[0]
        assert np.isclose(transition, direct_transition, atol=2e-13)
        if time >= interval:
            spectral = np.sinc(omega*interval/(2*np.pi))**2
            assert abs(transition/time-spectral) <= interval/(3*time)+1e-13
    print("72 exact finite-window dephasing and weak-transition controls passed")


def example():
    frequency_hz = 4.97e9
    width = 20e-12
    corner = np.pi*frequency_hz*width
    heating = .001/(80e-6)
    ceiling = 2*heating/np.cos(corner)**2
    target = np.log(100)/1e-6
    mu, variance = centered_cosine_statistics(corner)
    memory = np.arccos(np.sqrt(2*heating/target))/(np.pi*frequency_hz)
    print(f"Illustrative rate budget: upward {heating:.6g}/s, coherence {ceiling:.6g}/s")
    print(f"Conclusive probability in 1 us: {-np.expm1(-ceiling*1e-6):.7g}")
    print(f"99% target would need memory >= {memory*1e12:.6g} ps or a sign-changing filter")
    print(f"20 ps signed notch at 4.97 GHz requires noise area ratio {1+mu**2/variance:.7g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    kernel_checks(rng)
    extremizer_checks(rng)
    finite_time_checks(rng)
    example()
