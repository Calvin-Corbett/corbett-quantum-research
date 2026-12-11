"""Check exact weak energy-conserving clicks and the cost of silence."""

from itertools import product

import numpy as np


RNG = np.random.default_rng(241)


def silent_visibility(p, q):
    # q is the unnormalized successful distribution of total energy.
    r0, r1 = p - q[:-1], p - q[1:]
    assert np.min(np.r_[r0, r1]) > -1e-13
    return np.sum(np.sqrt(np.maximum(r0, 0) * np.maximum(r1, 0))) / (1-q.sum())


def optimal_ladder(d, success):
    """Use the largest odd subladder and a flat success envelope."""
    width = d if d % 2 else d-1
    length = width-1
    height = success/length
    q = np.r_[0, np.full(length, height), 0, np.zeros(d-width)]
    p = np.r_[np.full(width, height), np.zeros(d-width)]
    p[0] = p[width-1] = (1 - (width-2)*height)/2
    return p, q, length


def verify():
    checks = 0
    for d, fraction in product(range(3, 18), (0, 0.02, 0.17, 0.65, 1)):
        width = d if d % 2 else d-1
        success = fraction*(width-1)/width
        p, q, length = optimal_ladder(d, success)
        assert np.isclose(q.sum(), success)
        assert np.isclose(p.sum(), 1)
        exact = np.sqrt(max(0, 1-(success/((1-success)*length))**2))
        assert np.isclose(silent_visibility(p, q), exact, atol=5e-7)
        checks += 3

    for _ in range(90):
        d = RNG.integers(3, 21)
        rest = RNG.dirichlet(np.ones(d-2))
        shape = np.convolve(rest, [0.5, 0.5])
        envelope = np.maximum(np.r_[0, shape], np.r_[shape, 0])
        success = RNG.uniform(0, 1)/envelope.sum()
        p = success*envelope + (1-success*envelope.sum())*RNG.dirichlet(np.ones(d))
        q = success*np.r_[0, shape, 0]
        width = d if d % 2 else d-1
        upper = np.sqrt(max(0, 1-(success/((1-success)*(width-1)))**2))
        visibility = silent_visibility(p, q)
        mean = np.arange(d) @ p
        bound = success**4/(8*(1-success)*mean*(2*mean-success)**2)
        assert visibility <= upper + 1e-12
        assert 1-visibility >= bound - 1e-12
        checks += 2

    for time, step in product((0.3, 2, 3.1), (0.0002, 0.001)):
        trials = round(time/step)
        assert np.isclose(trials*step, time)
        p, q, _ = optimal_ladder(5, step)
        v = silent_visibility(p, q)
        assert np.isclose((1-step)**trials, np.exp(-time), rtol=0.002)
        assert abs(v**trials-1) < 0.001
        checks += 2

    gamma = 1.0
    for packet_energy, step in product((gamma/2, 2, 5), (0.0001, 0.0005)):
        probability = gamma*step
        p = np.array([1-(gamma/2+packet_energy)*step, gamma*step/2, packet_energy*step])
        q = np.array([0, probability/2, probability/2, 0])
        v = silent_visibility(p, q)
        rate = packet_energy-gamma/4-np.sqrt(packet_energy*(packet_energy-gamma/2))
        assert np.isclose(-np.log(v)/step, rate, rtol=0.011)
        final = (1+probability/(1-(1-probability)*v))/2
        target = (1+gamma/(gamma+rate))/2
        assert np.isclose(final, target, atol=0.0003)
        checks += 2

    print("Three-level finite-flux example: gamma = 1, null decay rate = 0.25, "
          "eventual correct label on an input eigenstate = 90%.")
    print(f"{checks} cases passed (sharp silence tradeoff, energy bound, "
          "and finite- and infinite-supply limits).")


if __name__ == "__main__":
    verify()
