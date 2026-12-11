"""Check the parity-switch timing test and its microwave readout benchmark."""

import math

import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm


def weighted_history(up, down, odd_decay, per_switch, time, even_decay=0):
    return expm(time * np.array([
        [-up - even_decay, per_switch * down],
        [per_switch * up, -down - odd_decay],
    ]))[:, 0]


def independent_history_sum(up, down, odd_decay, per_switch, time):
    # Sum histories through a Poisson clock with state-independent rate.
    # A clock tick either changes parity, does nothing, or removes echo weight.
    clock = max(up, down + odd_decay)
    transition = np.array([
        [1 - up / clock, per_switch * down / clock],
        [per_switch * up / clock, 1 - (down + odd_decay) / clock],
    ])
    state = np.array([1.0, 0.0])
    weight = math.exp(-clock * time)
    result = weight * state
    for tick in range(1, 100):
        weight *= clock * time / tick
        state = transition @ state
        result += weight * state
    return result


def check_telegraph():
    up, down, decay, time = 0.43, 0.77, 0.81, 0.65
    for per_switch in (0.0, 0.32, 0.81, 1.0):
        state = weighted_history(up, down, decay, per_switch, time)
        reference = independent_history_sum(up, down, decay, per_switch, time)
        assert np.allclose(state, reference, atol=1e-12)
        half_trace = (up + down + decay) / 2
        split = math.hypot((down + decay - up) / 2, per_switch * math.sqrt(up * down))
        closed_odd = per_switch * up * math.exp(-half_trace * time)
        closed_odd *= math.sinh(split * time) / split
        assert math.isclose(state[1], closed_odd)

    step = 1e-5
    ordinary = weighted_history(up, down, decay, 1, step)
    marked = weighted_history(up, down, decay, 0.74, step)
    parity_odds = weighted_history(up, down, 0, 1, step)[1]
    assert math.isclose(1 - ordinary.sum(), up * decay * step**2 / 2, rel_tol=2e-5)
    assert math.isclose((1 - marked.sum()) / step, up * 0.26, rel_tol=3e-5)
    assert math.isclose(marked[1] / parity_odds, 0.74 * (1 - decay * step / 2), rel_tol=1e-8)
    background = 0.35
    with_background = weighted_history(up, down, decay, 0.74, step, background)
    even_contrast = with_background[0] / (1 - parity_odds)
    slope_difference = (even_contrast - with_background.sum()) / step
    assert math.isclose(slope_difference, up * 0.26, rel_tol=3e-5)
    print("Full telegraph histories, terminal odd contrast, and onset powers checked.")


def check_rate_mismatch():
    up_left, up_right = 20, 45
    rate_scale = math.sqrt(up_left * up_right)
    tagged_fraction = 0.23
    mismatch = (math.sqrt(up_left) - math.sqrt(up_right)) ** 2 / 2
    loss_rate = (up_left + up_right) / 2 - rate_scale * (1 - tagged_fraction)
    assert math.isclose(loss_rate, mismatch + rate_scale * tagged_fraction)
    print(f"Unequal rates give {mismatch:.3f}/s of loss before any per-hop tag.")


def radiated_exponent(duration, gamma, detuning, dephasing_rate):
    def squared_response(time):
        return abs(-np.expm1(-(gamma + 1j * detuning) * time)) ** 2

    return dephasing_rate * quad(squared_response, 0, duration, epsabs=1e-20)[0]


def check_ringup():
    up, down = 0.43, 0.77
    gamma, detuning, decay = 1.7, 0.83, 0.5
    step = 1e-4

    def contribution(switch_time, with_ringdown):
        wait = step - switch_time
        exponent = radiated_exponent(wait, gamma, detuning, decay)
        if with_ringdown:
            terminal_response = -np.expm1(-(gamma + 1j * detuning) * wait)
            exponent += decay * abs(terminal_response)**2 / (2 * gamma)
        exactly_one = up * math.exp(-up * switch_time - down * wait)
        return exactly_one * -math.expm1(-exponent)

    exact_one_loss = quad(contribution, 0, step, args=(False,), epsabs=1e-23)[0]
    leading = up * decay * (gamma**2 + detuning**2) * step**4 / 12
    assert math.isclose(exact_one_loss, leading, rel_tol=3e-4)
    with_ringdown = quad(contribution, 0, step, args=(True,), epsabs=1e-23)[0]
    leading_ringdown = up * decay * (gamma**2 + detuning**2) * step**3 / (6 * gamma)
    assert math.isclose(with_ringdown, leading_ringdown, rel_tol=3e-4)
    print("Finite response and ringdown checked against the short-interval integrals.")


def check_field_benchmark():
    gamma = 3.670e6
    feedline_decay = 6.301e6
    saturation = 0.05
    offset = math.sqrt(1 + saturation)
    chi = offset * gamma
    incoming_flux = saturation * gamma / 4
    forward = 10 ** (-5 / 10)

    def response(detuning):
        return 1 - feedline_decay / (2 * gamma) * (1 - 1j * detuning) / (
            1 + detuning**2 + saturation
        )

    contrast = abs(response(offset) - response(-offset))
    per_direction = incoming_flux * contrast**2
    uncollected = per_direction * (2 - forward)
    net_efficiency = forward / 2
    odd_interval = 20e-6
    surviving = math.exp(-uncollected * odd_interval)
    assert math.isclose(surviving, 0.33815739592098587, abs_tol=1e-12)
    print(
        f"H1Q1 illustration: midpoint offset {chi/(2*math.pi*1e6):.3f} MHz, "
        f"complex response difference {contrast:.4f}, effective collection {net_efficiency:.4f}, "
        f"uncollected rate {uncollected:.1f}/s, 20-us phase factor {surviving:.4f}."
    )


if __name__ == "__main__":
    check_telegraph()
    check_rate_mismatch()
    check_ringup()
    check_field_benchmark()
