"""Check exact pointer writes, forward-cone overlap, and first-count errors."""

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm
from scipy.special import k1


def write_checks(rng):
    for _ in range(48):
        amplitudes = rng.normal(size=2)+1j*rng.normal(size=2)
        amplitudes /= np.linalg.norm(amplitudes)
        # In each branch, the prepared writer couples only to its own one-quantum mode.
        generator = np.kron(np.eye(2), np.array([[0, 1], [1, 0]]))
        initial = np.kron(amplitudes, [1, 0])
        written = (expm(-1j*np.pi/2*generator) @ initial).reshape(2, 2)
        assert np.allclose(written[:, 0], 0)
        assert np.allclose(abs(written[:, 1])**2, abs(amplitudes)**2)
        rate, time, coherent_mean = np.exp(rng.uniform(-2, 2, 3))
        norm_fixed = np.exp(-rate*time)
        norm_coherent = np.exp(-coherent_mean*(1-norm_fixed))
        # Check the no-count result by summing the initially occupied number blocks.
        n = np.arange(120)
        terms = np.empty(len(n))
        terms[0] = np.exp(-coherent_mean)
        for i in range(1, len(n)):
            terms[i] = terms[i-1]*coherent_mean/i
        assert np.isclose(np.dot(terms, norm_fixed**n), norm_coherent)
        assert norm_coherent >= np.exp(-coherent_mean)
    print("48 conditional-write and coherent silent-tail controls passed")


def cone_kernel_checks(rng):
    for _ in range(72):
        separation = np.exp(rng.uniform(-2, 2))
        mass_integral = quad(lambda x: x*x*k1(x), 0, np.inf, epsabs=1e-11)[0]
        via_spectral_masses = mass_integral/(4*np.pi**3*separation**4)
        exact = 1/(2*np.pi**3*separation**4)
        assert np.isclose(via_spectral_masses, exact, rtol=1e-10, atol=0)

        cutoff = rng.uniform(.22, 1.3)
        # Integrate the continuous p0 direction first and then the 3-D angular kernel.
        via_momenta = quad(lambda x: x*np.exp(-cutoff*x)*np.sin(x),
                           0, np.inf, epsabs=1e-11, limit=600)[0]
        via_momenta /= 4*np.pi**3*cutoff*separation**4
        assert np.isclose(via_momenta, exact/(1+cutoff**2)**2, rtol=1e-9, atol=0)
    angular_fraction = quad(lambda angle: np.sin(angle)**2, 0, np.pi/4)[0] / (
        quad(lambda angle: np.sin(angle)**2, 0, np.pi)[0])
    assert np.isclose(angular_fraction, 1/4-1/(2*np.pi))
    print("72 cone spectral-kernel and momentum-space controls plus the radial norm passed")


def time_integral(rate, time):
    if np.isinf(time):
        return 1/rate
    return -np.expm1(-rate*time)/rate


def wrong_record(overlap, rate, time):
    plus, minus = 1+overlap, 1-overlap
    return rate/4*(plus**2*time_integral(rate*plus, time)
                   + minus**2*time_integral(rate*minus, time)
                   - 2*plus*minus*time_integral(rate, time))


def timing_checks(rng):
    for _ in range(100):
        r = rng.uniform(.002, .997)
        rate, time = np.exp(rng.uniform(-3, 3, 2))
        first = np.array([1, 0])
        second = np.array([r, np.sqrt(1-r*r)])
        total_loss = rate*(np.outer(first, first)+np.outer(second, second))

        def amplitudes(t):
            live = expm(-total_loss*t/2) @ first
            return first @ live, second @ live

        observed = quad(lambda t: rate*abs(amplitudes(t)[1])**2, 0, time,
                        epsabs=1e-12)[0]
        assert np.isclose(observed, wrong_record(r, rate, time), atol=5e-13, rtol=0)
        assert np.isclose(wrong_record(r, rate, np.inf), r*r/2, atol=1e-14)
        t_star = (np.log1p(r)-np.log1p(-r))/(rate*r)
        assert abs(amplitudes(t_star)[1]) < 1e-13
        b1, b2 = amplitudes(time)
        assert np.isclose(abs(b1)**2-abs(b2)**2, (1-r*r)*np.exp(-rate*time),
                          atol=1e-14)
        live = expm(-total_loss*time/2) @ first
        survival = ((1+r)*np.exp(-rate*(1+r)*time)+(1-r)*np.exp(-rate*(1-r)*time))/2
        assert np.isclose(np.linalg.norm(live)**2, survival)
    print("100 exact first-count, null-time and survival controls passed")


def readout_checks(rng):
    for _ in range(64):
        r = rng.uniform(.001, .999)
        first = np.array([1, 0])
        second = np.array([r, np.sqrt(1-r*r)])
        u = (first-r*second)/np.sqrt(1-r*r)
        v = (second-r*first)/np.sqrt(1-r*r)
        ma = np.outer(u, u)/(1+r)
        mb = np.outer(v, v)/(1+r)
        inconclusive = np.eye(2)-ma-mb
        assert np.linalg.eigvalsh(inconclusive).min() > -1e-14
        assert np.isclose(second @ ma @ second, 0, atol=1e-14)
        assert np.isclose(first @ mb @ first, 0, atol=1e-14)
        assert np.isclose(first @ ma @ first, 1-r)
        assert np.isclose(second @ mb @ second, 1-r)
        helstrom_error = (1-np.sqrt(1-r*r))/2
        assert helstrom_error <= r*r/2
    print("64 optimal exact-discrimination and inconclusive controls passed")


def example():
    p = 3
    ratio = 20
    norm = 1/4-1/(2*np.pi)
    integrated_amplitude_squared = np.pi**2*(2*p+1)*(2*p+2)/((p+1)*(p+2))**2
    leading_overlap = integrated_amplitude_squared/(2*np.pi**3*norm*ratio**4)
    print(f"Leading overlap at R/a={ratio}: {leading_overlap:.9g}")
    print(f"Ordinary local-port error in the projected model: {leading_overlap**2/2:.9g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    write_checks(rng)
    cone_kernel_checks(rng)
    timing_checks(rng)
    readout_checks(rng)
    example()
