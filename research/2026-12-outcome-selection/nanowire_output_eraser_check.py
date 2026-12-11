"""Check the Fourier receiver using a two-mode Fock-space loss isometry."""

from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod, sqrt

import numpy as np


@lru_cache(maxsize=None)
def allocations(photons, ports):
    if ports == 1:
        return [(photons,)]
    return [
        (first, *rest)
        for first in range(photons + 1)
        for rest in allocations(photons - first, ports - 1)
    ]


def fourier_amplitude(counts, lane):
    ports = len(counts)
    total = sum(counts)
    multiplicity = factorial(total) / prod(factorial(number) for number in counts)
    moment = sum(port * number for port, number in enumerate(counts))
    return sqrt(multiplicity / ports**total) * np.exp(2j * np.pi * lane * moment / ports)


def expanded_branch(pulse, occupations, transmissions, lane, ports):
    amplitudes = defaultdict(lambda: np.zeros(pulse.shape[1], dtype=complex))
    for occupation, vector in zip(occupations, pulse):
        for captured in product(*(range(number + 1) for number in occupation)):
            leaked = tuple(n - m for n, m in zip(occupation, captured))
            loss_label = (lane, leaked) if any(leaked) else None
            loss_amplitude = sqrt(prod(
                comb(n, m) * eta**m * (1 - eta)**r
                for n, m, r, eta in zip(occupation, captured, leaked, transmissions)
            ))
            for counts in product(*(allocations(number, ports) for number in captured)):
                amplitude = loss_amplitude * prod(fourier_amplitude(mode, lane) for mode in counts)
                amplitudes[counts, loss_label] += amplitude * vector
    return amplitudes


def recovered_overlap(left, right, ports, lane_left, lane_right, minimum_count):
    total = 0j
    for (counts, leak), vector in left.items():
        key = (counts, leak)
        if key in right and sum(map(sum, counts)) >= minimum_count:
            moment = sum(port * number for mode in counts for port, number in enumerate(mode))
            correction = np.exp(-2j * np.pi * (lane_left - lane_right) * moment / ports)
            total += correction * np.vdot(right[key], vector)
    return total


def binomial_acceptance(occupation, transmissions, minimum_count):
    return sum(
        prod(comb(n, m) * eta**m * (1 - eta)**(n - m)
             for n, m, eta in zip(occupation, captured, transmissions))
        for captured in product(*(range(n + 1) for n in occupation))
        if sum(captured) >= minimum_count
    )


def check_receiver():
    rng = np.random.default_rng(4319)
    occupations = [(m, n) for m in range(4) for n in range(4 - m)]
    totals = np.array([sum(occupation) for occupation in occupations])
    raw = rng.normal(size=(len(totals), 3)) + 1j * rng.normal(size=(len(totals), 3))
    pulse = raw / np.linalg.norm(raw)
    probabilities = np.sum(abs(pulse)**2, axis=1)
    assert np.linalg.matrix_rank(pulse) == 3
    largest_error = 0.0
    for ports in (2, 3, 4):
        branch_phases = np.exp(1j * rng.normal(size=(ports, pulse.shape[1])))
        for transmissions in ((0.0, 0.0), (0.31, 0.72), (0.94, 0.94), (1.0, 1.0)):
            no_leak = np.array([prod(eta**n for n, eta in zip(occ, transmissions))
                                for occ in occupations])
            for mismatch in (False, True):
                pulses = [pulse * branch_phases[lane] if mismatch else pulse for lane in range(ports)]
                branches = [expanded_branch(state, occupations, transmissions, lane, ports)
                            for lane, state in enumerate(pulses)]
                for threshold in (0, 1, 2, 3):
                    accepted = probabilities @ np.array([
                        binomial_acceptance(occ, transmissions, threshold) for occ in occupations
                    ])
                    retained = no_leak * (totals >= threshold)
                    overlaps = np.array([
                        [recovered_overlap(a, b, ports, j, k, threshold) for k, b in enumerate(branches)]
                        for j, a in enumerate(branches)
                    ])
                    expected = np.array([
                        [accepted if j == k else np.vdot(pulses[k], retained[:, None] * pulses[j])
                         for k in range(ports)]
                        for j in range(ports)
                    ])
                    largest_error = max(largest_error, np.max(abs(overlaps - expected)))
                    assert np.allclose(overlaps, expected, rtol=0, atol=2e-14)
                    if not mismatch and accepted > 0:
                        visibility = probabilities @ retained / accepted
                        fidelity = overlaps.sum().real / (ports**2 * accepted)
                        assert abs(fidelity - (1 + (ports - 1) * visibility) / ports) < 2e-14
                    if not mismatch and threshold == 2:
                        # Model a compulsory projection in the high-count sector
                        # by giving that sector orthogonal inaccessible lane labels.
                        projected_pulses = []
                        for lane in range(ports):
                            labels = np.zeros((len(totals), ports + 1))
                            labels[totals < threshold, 0] = 1
                            labels[totals >= threshold, lane + 1] = 1
                            projected_pulses.append((pulse[:, :, None] * labels[:, None, :]).reshape(len(totals), -1))
                        first, second = [
                            expanded_branch(projected_pulses[lane], occupations, transmissions, lane, ports)
                            for lane in (0, 1)
                        ]
                        assert abs(recovered_overlap(first, second, ports, 0, 1, threshold)) < 2e-14
    return largest_error


def optical_scale():
    photon_energy = 6.62607015e-34 * 299792458 / 1530e-9
    carrier_power, power_step, plateau_duration = 3.5e-3, 6.9e-6, 1e-6
    displacement_power = (power_step / (sqrt(carrier_power + power_step) + sqrt(carrier_power)))**2
    displacement_photons = displacement_power * plateau_duration / photon_energy
    permissible_loss = -np.log(0.9) / displacement_photons
    visibility = np.exp(-displacement_photons * 1e-4)
    return displacement_photons, permissible_loss, visibility


if __name__ == "__main__":
    print(f"Maximum channel-element error against explicit optical amplitudes: {check_receiver():.3e}")
    photons, loss, visibility = optical_scale()
    print(f"Illustrative coherent difference-mode photons: {photons:.3f}")
    print(f"Maximum inaccessible loss for 90% visibility: {loss:.6g} ({loss * 1e6:.3f} ppm)")
    print(f"Visibility at 99.99% capture: {visibility:.5f}")
