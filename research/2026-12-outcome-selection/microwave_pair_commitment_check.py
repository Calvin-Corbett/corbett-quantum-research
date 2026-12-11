"""Check the count-record bounds against the published microwave noise extrema."""

from math import comb, factorial, sqrt

import numpy as np


ANALYZER_GAIN = 10
PUBLISHED_NOISE = (0.45, 11.9)
TRANSMISSION_LOW = (0.62, 0.59)
TRANSMISSION_HIGH = (0.72, 0.69)
# Both quoted spreads plus the paper's relative calibration allowance.
NOISE_LOW = (0.44 * 0.975, 11.8 * 0.975)
NOISE_HIGH = (0.46 * 1.025, 12.0 * 1.025)


def analyzer_coefficients(transmissions):
    signal = ANALYZER_GAIN * transmissions[0]
    idler = (ANALYZER_GAIN - 1) * transmissions[1]
    denominator = 2*ANALYZER_GAIN - 1
    return 2*(signal + idler)/denominator, 4*sqrt(signal * idler)/denominator


def infer_moments(noise, transmissions):
    diagonal, cross = analyzer_coefficients(transmissions)
    minimum, maximum = noise
    return ((maximum + minimum)/2 - 1)/diagonal, (maximum - minimum)/(2*cross)


def weight(number, ratio):
    return ((number + 1)*sqrt(ratio) + number/sqrt(ratio))/2


def binary_loss(number, ratio):
    return number*(1-ratio)*ratio**(number-0.5)


def exact_count_tail_loss(number, occupation):
    ratio = occupation/(occupation + 1)
    return sqrt(ratio)*ratio**(number-1)*(number + occupation)


def fractional_higher_loss(threshold, order, ratio):
    return sum(comb(number + order, order)*(1-ratio)**(order + 1)*ratio**number
               for number in range(max(0, threshold-order), threshold))


def conservative_bounds(thermal_ceiling=0.0):
    diagonal_low = analyzer_coefficients(TRANSMISSION_LOW)[0]
    diagonal_high = analyzer_coefficients(TRANSMISSION_HIGH)[0]
    bath_noise = thermal_ceiling * analyzer_coefficients(
        tuple(1-transmission for transmission in TRANSMISSION_LOW))[0]
    occupation_low = (sum(NOISE_LOW)/2 - 1 - bath_noise)/diagonal_high
    occupation_high = (sum(NOISE_HIGH)/2 - 1)/diagonal_low
    # C >= K and sqrt(N(N+1)) <= N + 1/2 - 1/(8(N+1/2)).
    loss_ceiling = 0.5 + (NOISE_HIGH[0]-1)/diagonal_high - 1/(8*(occupation_high + 0.5))
    return occupation_low, occupation_high, loss_ceiling


def check_pair_moments():
    rng = np.random.default_rng(12040732)
    numbers = np.arange(250)
    for _ in range(100):
        ratio = rng.uniform(0.12, 0.84)
        population = (1-ratio)*ratio**numbers
        amplitude = np.sqrt(population)
        exact_selection = rng.uniform(0, 1, len(numbers))
        survivors = amplitude*np.sqrt(1-exact_selection)
        deficit = (numbers[:-1]+1) @ (amplitude[:-1]*amplitude[1:] - survivors[:-1]*survivors[1:])
        costs = ((numbers + 1)*sqrt(ratio) + numbers/sqrt(ratio))/2
        assert deficit >= (population*exact_selection) @ costs - 1e-12
        for threshold in (1, 3, 14, 22):
            for order in (1, 2, 4, 7):
                beginnings = np.arange(max(0, threshold-order), threshold)
                lost = sum((factorial(order)*comb(n+order, order))*amplitude[n]*amplitude[n+order]
                           for n in beginnings)
                ideal = factorial(order)*(sqrt(ratio)/(1-ratio))**order
                np.testing.assert_allclose(lost/ideal, fractional_higher_loss(threshold, order, ratio),
                                           atol=1e-13)


def check_calibration_box(ceiling):
    rng = np.random.default_rng(574)
    for _ in range(1500):
        noise = rng.uniform(NOISE_LOW, NOISE_HIGH)
        transmissions = rng.uniform(TRANSMISSION_LOW, TRANSMISSION_HIGH)
        occupation, anomalous = infer_moments(noise, transmissions)
        deficit = sqrt(occupation*(occupation+1)) - anomalous
        assert deficit <= ceiling + 1e-13


def main():
    check_pair_moments()
    occupation, anomalous = infer_moments(PUBLISHED_NOISE, (0.63, 0.60))
    deficit = sqrt(occupation*(occupation+1)) - anomalous
    ratio = occupation/(occupation + 1)
    print(f"Figure 4 central values. N={occupation:.6f}, M={anomalous:.6f}, deficit={deficit:.6f}")
    print(f"Nonzero-trigger exact count fraction <= {deficit/weight(1, ratio):.6f} (central fit)")

    occupation_low, occupation_high, ceiling = conservative_bounds()
    check_calibration_box(ceiling)
    ratio_low = occupation_low/(occupation_low+1)
    ratio_high = occupation_high/(occupation_high+1)
    nonzero_weight = sqrt(ratio_low) + 1/(2*sqrt(ratio_high))
    assert ceiling/nonzero_weight < 0.07
    print(f"Sensitivity box. N in [{occupation_low:.6f},{occupation_high:.6f}], deficit <= {ceiling:.6f}")
    print(f"Exact count fraction <= {2*ceiling/sqrt(ratio_low):.6f} (including vacuum)")
    print(f"Exact count fraction <= {ceiling/nonzero_weight:.6f} (nonzero trigger)")
    print(f"Fraction of nonzero preparations so selected <= {ceiling/(nonzero_weight*ratio_low):.6f}")

    print("threshold  min binary loss  min full count loss  fractional M1 loss  fractional M5 loss")
    for threshold in range(1, 24):
        binary = min(binary_loss(threshold, t) for t in (ratio_low, ratio_high))
        exact = exact_count_tail_loss(threshold, occupation_low)
        print(f"{threshold:9d}  {binary:.6f}         {exact:.6f}             "
              f"{fractional_higher_loss(threshold, 1, ratio):.6f}          "
              f"{fractional_higher_loss(threshold, 5, ratio):.6f}")
    assert all(min(binary_loss(m, t) for t in (ratio_low, ratio_high)) > ceiling
               for m in range(1, 15))
    assert all(exact_count_tail_loss(m, occupation_low) > ceiling for m in range(1, 23))
    warm_low, _, _ = conservative_bounds(thermal_ceiling=0.01)
    warm_ratio = warm_low/(warm_low+1)
    assert ceiling/(sqrt(warm_ratio) + 1/(2*sqrt(ratio_high))) < 0.07
    assert all(min(binary_loss(m, t) for t in (warm_ratio, ratio_high)) > ceiling
               for m in range(1, 15))
    assert all(exact_count_tail_loss(m, warm_low) > ceiling for m in range(1, 23))


if __name__ == "__main__":
    main()
