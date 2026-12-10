"""Check the history-dependent repair of a returning detector's current law."""

import math


def close(actual, expected, tolerance=1e-10):
    if abs(actual - expected) > tolerance:
        raise AssertionError(f"Expected {expected}, got {actual}")


def rk4(t, values, step, derivative):
    first = derivative(t, values)
    mid = t + step / 2
    second = derivative(mid, [x + step * dx / 2 for x, dx in zip(values, first)])
    third = derivative(mid, [x + step * dx / 2 for x, dx in zip(values, second)])
    fourth = derivative(t + step, [x + step * dx for x, dx in zip(values, third)])
    return [
        x + step * (d1 + 2 * d2 + 2 * d3 + d4) / 6
        for x, d1, d2, d3, d4 in zip(values, first, second, third, fourth)
    ]


def pointer_profile(t, amplitude, frequency):
    transient = math.exp(-t)
    pattern = 0.6 + 0.4 * math.cos(frequency * t)
    active = amplitude * (1 - transient) * pattern
    rate = amplitude * (
        transient * pattern - 0.4 * frequency * (1 - transient) * math.sin(frequency * t)
    )
    return 1 - active, max(0, rate), max(0, -rate)


def verify_smooth_curves(weights, drive):
    """Integrate the pure survival and the enlarged jump master equation."""
    states = len(weights)
    ready_index = states
    returned_start = states + 1
    active_start = returned_start + states

    def master(time, masses):
        unmarked = masses[ready_index]
        balance = [0.0] * len(masses)
        desired_survival = sum(p * s for p, s in zip(weights, masses[:states]))
        for j, (weight, params) in enumerate(zip(weights, drive)):
            r, forward, reverse = pointer_profile(time, *params)
            s = masses[j]
            balance[j] = -s * forward / r
            first_rate = weight * s * forward / (r * desired_survival)
            first = first_rate * unmarked
            again = masses[returned_start + j] * forward / r
            back = masses[active_start + j] * reverse / (1 - r) if reverse else 0.0
            balance[ready_index] -= first
            balance[returned_start + j] = back - again
            balance[active_start + j] = first + again - back
        return balance

    masses = [1.0] * states + [1.0] + [0.0] * (2 * states)
    step = 1 / 1200
    checks = 0
    for index in range(1, 4801):
        masses = rk4((index - 1) * step, masses, step, master)
        if index % 12:
            continue
        t = index * step
        close(masses[ready_index], sum(p * s for p, s in zip(weights, masses[:states])), 1e-9)
        close(sum(masses[ready_index:]), 1, 1e-9)
        for j, (weight, params) in enumerate(zip(weights, drive)):
            r, outward, inward = pointer_profile(t, *params)
            ready_mass = masses[returned_start + j]
            active_mass = masses[active_start + j]
            close(ready_mass, weight * (r - masses[j]), 8e-7)
            close(active_mass, weight * (1 - r), 8e-7)
            z = masses[j] / r
            outgoing = weight * outward * z + ready_mass * outward / r
            returning = active_mass * inward / (1 - r) if inward else 0.0
            close(outgoing, weight * outward, 4e-6)
            close(returning, weight * inward, 4e-6)
        checks += 1
    return checks


def verify_memoryless_conditions():
    cases = 0
    for p in (0.01, 0.1, 0.5, 0.9, 0.99):
        for a in (0.05, 0.5, 0.8, 0.99):
            for x in (0, 0.1, 0.7):
                r = 1 - x
                z_a = 1 - a
                ready = p * r + 1 - p
                target = p * r * z_a + 1 - p
                z_bar = target / ready
                flow_correction = p * (z_a / z_bar - 1)
                if flow_correction >= 0:
                    raise AssertionError("The uncolored Markov correction must be negative")
                close((target / ready) * (p + flow_correction), p * z_a)

                # Equal pure survival factors need no history-dependent rate at this time.
                equal_target = ready * z_a
                close((equal_target / ready) * p, p * z_a)
                cases += 1
    return cases


def verify_shared_flag():
    cases = 0
    for p in (0.02, 0.1, 0.5, 0.8, 0.98):
        for a, b, c in ((0.2, 0.2, 0.2), (0.2, 0.95, 0.99), (0.8, 0.8, 0.8), (0.9, 0.1, 0.7)):
            a_history = p * a
            b_history = (1 - p) * b
            total = a_history + b_history

            def shared_rate(x, mass):
                return [-mass[0] * b_history / (total - b_history * x)]

            measured = [a_history]
            cells = 350
            for i in range(cells):
                measured = rk4(i * c / cells, measured, c / cells, shared_rate)
            exact_cross = a_history * b_history * c / total
            close(a_history - measured[0], exact_cross)
            if exact_cross <= 0:
                raise AssertionError("Expected positive forbidden joint record")

            # In the labeled model all flagged B current draws from the B history.
            close(b_history - b_history * (1 - c), b_history * c)
            if b_history * (1 - c) < 0:
                raise AssertionError("Label-resolved flux was infeasible")

            # The flag-only quantum instrument has two exact flags and one null Kraus matrix.
            kraus_diagonal = ((math.sqrt(a), 0), (0, math.sqrt(b)),
                              (math.sqrt(1 - a), math.sqrt(1 - b)))
            fidelity = sum((x + y)**2 for x, y in kraus_diagonal) / 4
            close(fidelity, (1 + math.sqrt((1 - a) * (1 - b))) / 2)
            cases += 1
    return cases


def main():
    two_drives = ((0.8, 1.2), (0.65, 2.2))
    cases = verify_smooth_curves((0.4, 0.6), two_drives)
    cases += verify_smooth_curves((1, 0), two_drives)
    cases += verify_smooth_curves((0.2, 0.3, 0.5), (*two_drives, (0.4, 4.5)))
    cases += verify_memoryless_conditions() + verify_shared_flag()
    a_history = b_history = 0.4
    third_stroke = 0.8
    cross = a_history * b_history * third_stroke / (a_history + b_history)
    close(cross, 0.16)
    ceiling = (1 + math.sqrt((1 - 0.8) * (1 - 0.8))) / 2
    close(ceiling, 0.60)
    print(f"{cases} cases passed")
    print(f"Bit-only probability for first A then later B: {cross:.4f}")
    print("Label-preserving probability for that record: 0.0000")
    print(f"Bell ceiling after both returning excursions are recorded: {ceiling:.4f}")


if __name__ == "__main__":
    main()
