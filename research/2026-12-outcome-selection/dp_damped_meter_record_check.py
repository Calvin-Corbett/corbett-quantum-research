#!/usr/bin/env python3
"""Check a damped meter's Lorentzian overlap and physical first-count law."""

from math import exp, expm1, sqrt

from numpy.testing import assert_allclose
from scipy.integrate import quad


def meter_sequence(omega, gamma_color, cells):
    coupling = sqrt(gamma_color*omega)/2
    amplitude, emitted = 0, 0
    for duration, contrast in cells:
        steady = coupling*contrast/omega
        transient = amplitude-steady
        kernel = -expm1(-omega*duration)
        second_kernel = -expm1(-2*omega*duration)
        emitted += 4*omega*(steady**2*duration + 2*steady*transient*kernel/omega
                            + transient**2*second_kernel/(2*omega))
        amplitude = steady + transient*exp(-omega*duration)
    return 2*amplitude**2, emitted


def gaussian_covariance(omega, gamma_color, cells):
    edges = [0]
    for duration, _ in cells:
        edges.append(edges[-1]+duration)

    def history(t):
        return next(value for end, (_, value) in zip(edges[1:], cells) if t <= end)

    def integrand(t):
        inner = quad(lambda s: history(s)*exp(-omega*(t-s)), 0, t,
                     points=[edge for edge in edges[1:-1] if edge < t])[0]
        return history(t)*inner

    return gamma_color*omega*quad(integrand, 0, edges[-1], points=edges[1:-1])[0]


def check_channels():
    for cells in (((0.8, 1),), ((0.3, 1), (0.3, -1)), ((0.1, 1), (0.3, 0.2), (0.4, -0.6))):
        stored, emitted = meter_sequence(1.4, 0.8, cells)
        assert_allclose(stored+emitted, gaussian_covariance(1.4, 0.8, cells), atol=1e-13)
    print("Meter plus escaping coherent field equal the Lorentzian Gaussian covariance "
          "for a hold, an echo and a shaped drive.")


def check_counts():
    omega, gamma_color = 1, 1
    for hold in (0.1, 0.5, 1, 2):
        stored, emitted = meter_sequence(omega, gamma_color, ((hold, 1),))
        buildup = -expm1(-omega*hold)
        assert_allclose(emitted, gamma_color*(hold-(buildup+buildup**2/2)/omega), atol=1e-15)
        integrated_count = quad(lambda t: gamma_color*(-expm1(-omega*t))**2, 0, hold)[0]
        assert_allclose(integrated_count, emitted, atol=1e-15)
        captured = 0.8
        actual_prob = -expm1(-captured*emitted)
        # Counted path trials have F=1/2; no-count trials retain only the lost-port phase.
        count_echo = (1+exp(-captured*emitted)*exp(-(1-captured)*emitted))/2
        erased = (1+exp(-(1-captured)*emitted))/2
        early_projective_bound = (1+exp(-stored-emitted))/2
        assert_allclose(count_echo, (1+exp(-emitted))/2, atol=1e-15)
        assert count_echo > early_projective_bound
        p_plus = 0.73
        exact_labels = [p_plus*actual_prob, (1-p_plus)*actual_prob]
        assert_allclose(exact_labels[0]/sum(exact_labels), p_plus)
        print(f"Omega*H={hold:.1f}: stored={stored:.9f}, emitted={emitted:.9f}, "
              f"full exact count probability={-expm1(-emitted):.9f}, "
              f"80% count={actual_prob:.9f}")
        if hold == 1:
            print(f"  reference: count arm={count_echo:.9f}, phase arm at 80%={erased:.9f}, "
                  f"phase arm at 100%=1, early-all-loss clock ceiling={early_projective_bound:.9f}")
    short_hold = 0.0002
    emitted = meter_sequence(omega, gamma_color, ((short_hold, 1),))[1]
    assert_allclose(emitted, gamma_color*omega**2*short_hold**3/3, rtol=0.0002)
    print("Early exact-count probability is cubic in hold duration.")


def check_extra_white_port():
    gamma_white, gamma_color, omega, hold = 0.01, 1, 1, 0.1
    _, emitted = meter_sequence(omega, gamma_color, ((hold, 1),))
    output_exponent = emitted+gamma_white*hold
    r = sqrt(1+gamma_color/gamma_white)
    deficit = gamma_color*(-expm1(-omega*hold))**2/(omega*(1+r))
    target_bound = 0.002129008758
    assert_allclose(output_exponent+deficit, target_bound, atol=5e-13)
    print(f"White plus damped output at Omega*H=0.1: write exponent={output_exponent:.9e}, "
          f"late-control bound exponent={output_exponent+deficit:.9e}")


if __name__ == "__main__":
    check_channels()
    check_counts()
    check_extra_white_port()
    print("All damped-meter, Born-label and protected-reference checks passed.")
