"""Cross-check the collision and dwell selection laws in an avalanche ladder."""

import math


def solve_tridiagonal(lower, diagonal, upper, rhs):
    diagonal = diagonal.copy()
    rhs = rhs.copy()
    for i in range(1, len(diagonal)):
        ratio = lower[i] / diagonal[i - 1]
        diagonal[i] -= ratio * upper[i - 1]
        rhs[i] -= ratio * rhs[i - 1]
    solution = [0.0] * len(diagonal)
    solution[-1] = rhs[-1] / diagonal[-1]
    for i in range(len(diagonal) - 2, -1, -1):
        solution[i] = (rhs[i] - upper[i] * solution[i + 1]) / diagonal[i]
    return solution


def passage(birth, loss, threshold, laplace=0.0, exposure=0.0, up=1.0, down=1.0):
    """Return successful passage mass and its first time moment from each live state."""
    levels = range(1, threshold)
    lower = [-loss * n * down for n in levels]
    upper = [-birth * n * up for n in levels]
    diagonal = [(birth + loss + exposure) * n + laplace for n in levels]
    rhs = [0.0] * (threshold - 1)
    rhs[-1] = birth * (threshold - 1) * up
    mass = solve_tridiagonal(lower, diagonal, upper, rhs)
    # Differentiating the Laplace equation gives the first moment with the same matrix.
    moment = solve_tridiagonal(lower, diagonal, upper, mass)
    return mass, moment


def check(value, target, relative=3e-10):
    if not math.isclose(value, target, rel_tol=relative, abs_tol=1e-15):
        raise AssertionError(f"expected {target}, got {value}")


def midpoint_laplace(exit_rate, weighting, bins=12_000):
    """Integrate the physical holding distribution directly."""
    width = 32 / (exit_rate * bins)
    return math.fsum(
        width * exit_rate * math.exp(-(exit_rate + weighting) * (i + 0.5) * width)
        for i in range(bins)
    )


def main():
    cases = 0
    for birth, loss in ((1, 0), (1, 0.45), (1.4, 1.4), (0.8, 1.6)):
        rate = birth + loss
        p = birth / rate
        q = loss / rate
        for threshold in (2, 3, 6, 12, 18):
            unweighted, ordinary_moment = passage(birth, loss, threshold)
            for n, mass in enumerate(unweighted, start=1):
                ratio = loss / birth
                if ratio == 1:
                    hit_probability = n / threshold
                else:
                    hit_probability = (1 - ratio**n) / (1 - ratio**threshold)
                check(mass, hit_probability)
                if not loss:
                    ordinary_mean = math.fsum(1 / (birth * i) for i in range(n, threshold))
                    check(ordinary_moment[n - 1], ordinary_mean)
                cases += 1

            for eta in (1.0, 0.95, 0.79, 0.52):
                kappa = rate * (1 / eta - 1)
                impact, _ = passage(birth, loss, threshold, up=eta)
                for s in (0.0, 0.08, 0.29, 1.4):
                    step, step_moment = passage(
                        birth, loss, threshold, laplace=eta * s, up=eta, down=eta
                    )
                    dwell, dwell_moment = passage(
                        birth, loss, threshold, laplace=s, exposure=kappa
                    )
                    for n in range(threshold - 1):
                        check(dwell[n], step[n])
                        check(dwell_moment[n], eta * step_moment[n])
                        cases += 1
                    if s == 0 and threshold in (2, 3):
                        loops = q * p
                        required_births = threshold - 1
                        if threshold == 2:
                            loops = 0.0
                        base = (p * eta) ** required_births
                        check(impact[0], base / (1 - loops * eta))
                        check(dwell[0], base / (1 - loops * eta**2))
                        if loops > 0 and eta < 1 and not impact[0] > dwell[0]:
                            raise AssertionError("losses must separate the impact-only visibility")

    # A single successful path with two visits caused by a loss.
    path = [1, 2, 3, 2, 3, 4]
    rate = 1.3
    for eta in (0.61, 0.9, 1.0):
        kappa = rate * (1 / eta - 1)
        for s in (0.0, 0.4, 1.0):
            step = math.prod(eta * midpoint_laplace(rate * n, eta * s) for n in path)
            dwell = math.prod(midpoint_laplace(rate * n, s + kappa * n) for n in path)
            check(dwell, step, relative=8e-6)
            cases += 1

    eta = 0.9
    kappa = 1 / eta - 1
    step, step_moment = passage(1, 0, 9, up=eta, down=eta)
    dwell, dwell_moment = passage(1, 0, 9, exposure=kappa)
    check(step[0], eta**8)
    wait = 1.0
    live_population = 4
    pause_factor = math.exp(-kappa * live_population * wait)
    paused_echo = dwell[0] * pause_factor
    paused_moment = (dwell_moment[0] + wait * dwell[0]) * pause_factor
    check(paused_moment / paused_echo, dwell_moment[0] / dwell[0] + wait)
    cases += 1

    print(f"{cases} cases passed")
    print(f"Example matched visibility: {step[0]:.8f}")
    print(f"Weighted mean times: step {step_moment[0] / step[0]:.6f}, "
          f"dwell {dwell_moment[0] / dwell[0]:.6f}")
    print(f"Pause visibility factor at population four: {pause_factor:.6f}")


if __name__ == "__main__":
    main()
