"""Check the passive temporal receiver by propagating its optical modes."""

import cmath
import math
import random


WINDOWS = ((0, 1 / 3), (1 / 3, 1 / 2), (1 / 2, 2 / 3), (2 / 3, 1))


def port_means(switch, initial, path, mu, reference, angle):
    amplitudes = []
    for start, end in WINDOWS:
        before = min(1.0, max(0.0, (switch - start) / (end - start)))
        phase_average = before * cmath.exp(1j * initial * angle)
        phase_average += (1 - before) * cmath.exp(-1j * initial * angle)
        amplitudes.append(path * math.sqrt(3 * mu * (end - start)) * phase_average)

    early, middle_first, middle_second, late = amplitudes
    difference = (middle_first - middle_second) / math.sqrt(2)
    outer_sum = (early + late) / math.sqrt(2)
    signal_power = 2 * mu * math.cos(angle) ** 2
    matched_power = min(signal_power, reference)
    matched_signal = outer_sum * math.sqrt(matched_power / signal_power)
    matched_reference = math.sqrt(reference) * math.sqrt(matched_power / reference)
    plus = (matched_signal + matched_reference) / math.sqrt(2)
    minus = (matched_signal - matched_reference) / math.sqrt(2)
    return abs(difference) ** 2, (abs(plus) ** 2, abs(minus) ** 2)


def click(mean, efficiency):
    return -math.expm1(-efficiency * mean)


def close(actual, expected):
    assert math.isclose(actual, expected, rel_tol=2e-9, abs_tol=2e-12), (actual, expected)


def check_paths():
    rng = random.Random(19)
    for index in range(72):
        switch = index / 71
        mu = rng.uniform(0.01, 2.0)
        reference = rng.uniform(0.01, 2.0)
        angle = rng.uniform(0.01, 1.55)
        efficiency_d, efficiency_h = rng.random(), rng.random()
        middle_fraction = 3 * switch - 1
        overlap = max(0, min(middle_fraction, 1 - middle_fraction))
        difference_power = 4 * mu * (math.sin(angle) * overlap) ** 2
        bright_power = 2 * min(2 * mu * math.cos(angle) ** 2, reference)
        for initial in (1, -1):
            for correct_port, path in enumerate((1, -1)):
                difference, sign_ports = port_means(switch, initial, path, mu, reference, angle)
                close(difference, difference_power)
                transition = click(difference, efficiency_d)
                close(transition * click(sign_ports[1 - correct_port], efficiency_h), 0)
                close(
                    transition * click(sign_ports[correct_port], efficiency_h),
                    click(difference_power, efficiency_d) * click(bright_power, efficiency_h),
                )


def integrate_switches(mu, reference, angle, efficiency_d, efficiency_h):
    """Midpoint integration of the full exposure, with window boundaries aligned."""
    samples = 192_000
    transition_total = accepted_total = two_photon_total = 0.0
    for sample in range(samples):
        switch = (sample + 0.5) / samples
        difference, (plus, _) = port_means(switch, 1, 1, mu, reference, angle)
        transition = click(difference, efficiency_d)
        transition_total += transition
        accepted_total += transition * click(plus, efficiency_h)
        two_photon_total += difference * plus * math.exp(-(3 * mu + reference))
    return tuple(value / samples for value in (transition_total, accepted_total, two_photon_total))


def main():
    check_paths()
    mu = reference = 0.25
    angle = math.pi / 4
    bright_power = 2 * min(2 * mu * math.cos(angle) ** 2, reference)
    for efficiency in (1.0, 0.8):
        transition, accepted, two_photon = integrate_switches(mu, reference, angle, efficiency, efficiency)
        argument = efficiency * mu * math.sin(angle) ** 2
        analytic_transition = (1 - math.sqrt(math.pi / argument) * math.erf(math.sqrt(argument)) / 2) / 3
        close(transition, analytic_transition)
        close(accepted, analytic_transition * click(bright_power, efficiency))
        if efficiency == 1.0:
            close(transition, 0.01338318736)
            close(accepted, 0.00526587390)
            close(two_photon, math.exp(-(3 * mu + reference)) * bright_power * mu * math.sin(angle) ** 2 / 9)
            close((1 - transition) ** 2, 0.97341273498)
            close((1 - accepted) ** 2, 0.98949598162)
        else:
            close(accepted, 0.00355578373)
        print(f"efficiency={efficiency:g}  transition={transition:.10f}  exact mark={accepted:.10f}")

    print("Checked both paths and switch directions at 72 settings, count integrals, and return predictions.")


if __name__ == "__main__":
    main()
