"""Check the early exact-phase selection bound for successful relay returns."""

from fractions import Fraction
from itertools import product


def complementary_correlations(weights):
    identity, phase, quadrature, location = weights
    return (
        identity - phase + quadrature - location,
        identity - phase - quadrature + location,
    )


def maximal_phase_selection(weights):
    identity, phase, quadrature, location = weights
    direct = min(identity, phase)
    rotate_after_selection = min(quadrature, location)
    return direct, direct, rotate_after_selection, rotate_after_selection


def assert_bound(weights):
    success = sum(weights)
    selected = maximal_phase_selection(weights)
    remainder = tuple(total - used for total, used in zip(weights, selected))
    assert all(weight >= 0 for weight in remainder)
    assert complementary_correlations(selected) == (0, 0)
    largest_correlation = max(map(abs, complementary_correlations(weights))) / success
    assert sum(selected) / success == 1 - largest_correlation
    assert 1 - success + sum(selected) == 1 - success * largest_correlation


def main():
    cases = 0
    size = 12
    for identity, phase, quadrature in product(range(size + 1), repeat=3):
        location = size - identity - phase - quadrature
        if location < 0:
            continue
        for success in (Fraction(1, 10), Fraction(3, 5), Fraction(1)):
            weights = tuple(
                success * Fraction(weight, size)
                for weight in (identity, phase, quadrature, location)
            )
            assert_bound(weights)
            cases += 1

    for coherence in (Fraction(0), Fraction(1, 5), Fraction(3, 4), Fraction(1)):
        phase_noise = ((1 + coherence) / 2, 0, 0, (1 - coherence) / 2)
        assert sum(maximal_phase_selection(phase_noise)) == 0
        rotated_noise = (phase_noise[0], phase_noise[3], 0, 0)
        assert sum(maximal_phase_selection(rotated_noise)) == 1 - coherence
        cases += 2

    success = Fraction(3, 5)
    changed_location = Fraction(1, 200)
    data = (success * (1 - changed_location), success * changed_location, 0, 0)
    assert_bound(data)
    selected = sum(maximal_phase_selection(data))
    assert selected / success == Fraction(1, 100)
    assert 1 - success + selected == Fraction(203, 500)
    cases += 1

    print(f"{cases} exact cases passed (selection bound, saturation, phase noise, loss).")
    print("Illustration: at most 1% of successful returns and 40.6% of all attempts.")


if __name__ == "__main__":
    main()
