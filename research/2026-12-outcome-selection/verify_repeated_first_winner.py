"""Verify the minimum-current first-winner law for reversible detector loops."""

import math


def check(actual, expected, tolerance=1e-10):
    if abs(actual - expected) > tolerance:
        raise AssertionError(f"Expected {expected}, got {actual}")


def midpoint(function, start, stop, bins=1600):
    width = (stop - start) / bins
    return width * math.fsum(function(start + (index + 0.5) * width) for index in range(bins))


def bisect_increasing(function, left, right):
    if not function(left) <= 0 <= function(right):
        raise ValueError("Root must be bracketed")
    for _ in range(55):
        center = (left + right) / 2
        if function(center) < 0:
            left = center
        else:
            right = center
    return (left + right) / 2


def coincidence_error(p, launches, excursion):
    survival = (1 - p * excursion) ** launches
    return (1 - p) * (1 - survival) / (2 - p)


def optimum_worst_case(launches, excursion):
    def sign(p):
        remaining = 1 - p * excursion
        positive = (1 - p) * (2 - p) * launches * excursion * remaining ** (launches - 1)
        return 1 - remaining**launches - positive

    p = bisect_increasing(sign, 0, 1)
    return p, coincidence_error(p, launches, excursion)


def best_angle(p):
    def decreasing_sign(angle):
        hazard = -math.log1p(-p * math.sin(angle)**2)
        derivative = p * math.sin(2 * angle) / (1 - p * math.sin(angle)**2)
        return hazard - angle * derivative

    turn = math.asin(math.sqrt(1 / (2 - p)))
    return bisect_increasing(decreasing_sign, turn, math.pi / 2)


def check_current_integrals():
    cases = 0
    for p in (0, 0.001, 0.1, 0.35, 0.8, 1):
        for excursions in ((0.02,), (0.8,) * 32, (0.1, 0.7, 0.25, 0.39), (0.95,) * 4):
            integrated = 0
            for a in excursions:
                angle = math.asin(math.sqrt(a))
                integrated += midpoint(
                    lambda u: p * math.sin(2 * u) / (1 - p * math.sin(u)**2), 0, angle
                )
            survival = math.prod(1 - p * a for a in excursions)
            check(math.exp(-integrated), survival, 3e-7)

            # Source amplitudes after actual null tests applied to every excursion.
            null_a = math.sqrt(p)
            for a in excursions:
                null_a *= math.sqrt(1 - a)
            null_b = math.sqrt(1 - p)
            check(null_b**2 + null_a**2, 1 - p + p * math.prod(1 - a for a in excursions))
            check(null_b**2, 1 - p)
            cases += 1
    return cases


def check_reader():
    cases = 0
    grid = [k / 1000 for k in range(1001)]
    for launches in (1, 5, 32, 100):
        for excursion in (0.1, 0.3, 0.8, 0.98):
            p_star, error = optimum_worst_case(launches, excursion)
            wanted = [(1 - p) * (1 - p * excursion)**launches for p in grid]
            approximate = [(1 - error) * (1 - p) for p in grid]
            check(max(abs(a - b) for a, b in zip(wanted, approximate)), error, 1e-12)
            check((1 - error) * (1 - p_star) -
                  (1 - p_star) * (1 - p_star * excursion)**launches, error)

            # Independently enumerate endpoint probabilities on a coarse grid.
            optimum = 1.0
            for q0 in range(21):
                for q1 in range(21):
                    worst = max(
                        abs((q0 * (1 - p) + q1 * p) / 20 - target)
                        for p, target in zip(grid[::10], wanted[::10])
                    )
                    optimum = min(optimum, worst)
            if not error - 0.001 <= optimum <= error + 0.05:
                raise AssertionError((launches, excursion, error, optimum))
            cases += 1
    return cases


def check_timing():
    cases = 0
    for p in (0.01, 0.1, 0.25, 0.5, 0.8, 0.99):
        optimum = best_angle(p)

        def rate(angle):
            return -math.log1p(-p * math.sin(angle)**2) / angle

        for index in range(1, 301):
            angle = index * math.pi / 600
            if rate(angle) > rate(optimum) + 1e-12:
                raise AssertionError((p, angle, optimum))
            cases += 1

        # Uniformly bounded drive and fixed total time, subdivided into short loops.
        for count in (2, 8, 32, 128, 512, 2048):
            angle = 1 / count
            survival = math.exp(count * math.log1p(-p * math.sin(angle)**2))
            if 1 - survival > p / count + 1e-13:
                raise AssertionError("Short-loop bound failed")
            cases += 1

        # A nontrivial formal limit requires the total rotation angle to grow.
        strength = 2
        limiting_survival = math.exp(-p * strength)
        previous = 1.0
        for count in (8, 32, 128, 512, 2048):
            survival = (1 - p * strength / count)**count
            difference = abs(survival - limiting_survival)
            if not difference < previous:
                raise AssertionError("The nontrivial scaling failed to converge")
            previous = difference
            cases += 1
    return cases


def main():
    cases = check_current_integrals() + check_reader() + check_timing()
    p_star, error = optimum_worst_case(32, 0.8)
    standard_b = 0.9
    bare_b = standard_b * (1 - 0.1 * 0.8)**32
    angle = best_angle(0.1)
    drive_time_us = 1e6 * 2 * 32 * math.asin(math.sqrt(0.8)) / (2 * math.pi * 5e6)
    check(bare_b, 0.062438575237)
    check(error, 0.452046386737)
    check(p_star, 0.1417381553194)
    print(f"{cases} cases passed")
    print(f"Standard B: {standard_b:.6f}; bare first B: {bare_b:.6f}")
    print(f"Exact minimax error: {error:.6f} at A-weight {p_star:.6f}")
    print(f"Optimal rotation angle at A-weight 0.10: {angle:.6f} rad")
    print(f"Lower bound for the illustrative 32-loop time: {drive_time_us:.6f} us")


if __name__ == "__main__":
    main()
