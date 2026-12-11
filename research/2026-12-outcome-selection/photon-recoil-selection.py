"""Check phase and recoil-mirror witnesses for the Chapman et al. interferometer."""

import numpy as np
from scipy.spatial.distance import cdist


def distance_from_phase_cone(harmonic, phase_tolerance):
    """Euclidean distance to the cone of positive fringes with small reference phase."""
    phase = abs(np.angle(harmonic))
    difference = np.clip(phase - phase_tolerance, 0, np.pi / 2)
    return abs(harmonic) * np.sin(difference)


def digitized_points():
    # Pixel centers from Fig. 3 at 6 pixels per PDF point. The two crop boxes
    # are (84,48,267,183) for contrast and (84,176,267,313) for phase.
    rows = [
        ("III", 325, 377, 460),
        ("III", 347, 431, 437),
        ("I", 393, 342, None),
        ("III", 390, 546, None),
    ]
    for case, x, contrast_y, phase_y in rows:
        distance = (x - 160) / 455
        visibility = (767 - contrast_y) / 656
        print(f"Case {case}, d/lambda={distance:.3f}, relative contrast={visibility:.3f}", end="")
        if phase_y is not None:
            angle = (736 - phase_y) / 72.9
            distance_from_cone = distance_from_phase_cone(visibility * np.exp(1j * angle), 0.4)
            print(f", phase={angle:.2f} rad, protected harmonic={distance_from_cone:.3f}")
        else:
            print()


def verify():
    random = np.random.default_rng(593)
    recoil = np.linspace(0, 2, 601)
    lower = (recoil >= 1.55) & (recoil <= 1.90)
    two_recoil = np.linspace(0, 4, 1201)
    # Integer grid indices make the mirrors exact at bin edges.
    left = np.zeros(1201, dtype=bool)
    left[np.flatnonzero(lower)] = True
    right = left[::-1]
    trial_count = 128
    for _ in range(trial_count):
        raw = random.lognormal(size=len(recoil))
        single_density = raw + raw[::-1]
        single_density /= single_density.sum()
        two_density = np.convolve(single_density, single_density)
        assert np.isclose(two_density[left].sum(), two_density[right].sum(), rtol=1e-12)
        efficiency = random.uniform(0.3, 0.9, size=len(two_recoil))
        detected_left = (two_density * efficiency)[left].sum()
        detected_right = (two_density * efficiency)[right].sum()
        max_efficiency_ratio = max(efficiency[left] / efficiency[::-1][left])
        assert detected_left <= max_efficiency_ratio * detected_right + 1e-14

        tolerance = random.uniform(0, 0.7)
        angle = random.uniform(-tolerance, tolerance)
        actual = random.dirichlet([2.0, 3.0, 1.0, 0.1])
        zero = actual[0] * random.random() * np.exp(1j * angle)
        single = actual[1] * random.random() * np.exp(1j * random.uniform(-np.pi, np.pi))
        double = actual[2] * random.random() * np.exp(1j * random.uniform(-np.pi, np.pi))
        higher = actual[3] * random.random() * np.exp(1j * random.uniform(-np.pi, np.pi))
        harmonic = zero + single + double + higher
        bound = max(0, distance_from_phase_cone(harmonic, tolerance) - actual[2] - actual[3])
        assert bound <= abs(single) + 1e-14

        trial_point = random.random() * np.exp(1j * random.uniform(-np.pi, np.pi))
        radii = np.linspace(0, 1, 151)
        phases = np.linspace(-tolerance, tolerance, 181)
        cone = (radii[:, None] * np.exp(1j * phases)).ravel()
        coordinates = np.column_stack((cone.real, cone.imag))
        numerical_distance = cdist([[trial_point.real, trial_point.imag]], coordinates).min()
        analytic_distance = distance_from_phase_cone(trial_point, tolerance)
        assert analytic_distance <= numerical_distance + 1e-14
        assert numerical_distance - analytic_distance < 0.004
    print(f"Verified {trial_count} mirror, efficiency, cone and contamination examples")

    accepted, contrast, mirror, higher = 0.30, 0.16, 0.018, 0.003
    harmonic = accepted * contrast * np.exp(3.8j)
    required = distance_from_phase_cone(harmonic, 0.4) - mirror - higher
    assert np.isclose(required, 0.027)
    print(f"Illustration: minimum single-photon harmonic={required:.3f} of input trials, "
          f"or >= {required / accepted:.1%} contrast within accepted one-photon trials")


if __name__ == "__main__":
    digitized_points()
    verify()
