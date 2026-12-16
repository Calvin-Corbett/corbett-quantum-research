"""Check local and joint protected recovery of distributed force probes."""

from itertools import product
from math import prod, sqrt

import numpy as np


IDENTITY = np.eye(2)
SCHMIDT_TO_LOGICAL = np.array([[1, 1], [1, -1]]) / sqrt(2)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)


def tensor(factors):
    result = np.array([1.0])
    for factor in factors:
        result = np.kron(result, factor)
    return result


def branch(overlaps, label):
    return tensor(np.array([sqrt((1 + s) / 2), (-1) ** label * sqrt((1 - s) / 2)]) for s in overlaps)


def ceiling(group_overlap, accept):
    retained_small = min(accept / 2, (1 - group_overlap) / 2)
    return 0.5 + sqrt(retained_small * (accept - retained_small)) / accept


def group_decoder(overlaps, accept):
    plus, minus = branch(overlaps, 0), branch(overlaps, 1)
    total_overlap = prod(overlaps)
    large, small = (1 + total_overlap) / 2, (1 - total_overlap) / 2
    in_large = (plus + minus) / (2 * sqrt(large))
    in_small = (plus - minus) / (2 * sqrt(small)) if small else np.zeros_like(in_large)
    retained_small = min(accept / 2, small)
    transmitted = np.array([sqrt((accept - retained_small) / large), sqrt(retained_small / small) if small else 0])
    return SCHMIDT_TO_LOGICAL @ (transmitted[:, None] * np.stack([in_large, in_small]))


def check_direct_recovery(overlaps, group_size, accept, withheld=(), source_factor=1, parity_error=0):
    code = np.stack([branch(overlaps, label) for label in (0, 1)], axis=1)
    decoder = group_decoder(overlaps[:group_size], accept)
    helpers = len(overlaps) - group_size
    input_state = np.outer(BELL, BELL)
    input_state = source_factor * input_state + (1 - source_factor) * np.diag(np.diag(input_state))
    output = np.zeros((4, 4))
    success = np.zeros((2, 2))
    for source_bit in (0, 1):
        source_write = code @ np.diag([1, (-1) ** source_bit]) / sqrt(2)
        for helper_bits in product((0, 1), repeat=helpers):
            helper_projection = tensor(IDENTITY[bit] for bit in helper_bits)
            measured = np.kron(decoder, helper_projection) @ source_write
            visible_bits = sum(bit for index, bit in enumerate(helper_bits) if index + group_size not in withheld)
            for wrong, weight in enumerate((1 - parity_error, parity_error)):
                sign = (-1) ** (source_bit + visible_bits + wrong)
                mechanism = sqrt(weight) * np.diag([1, sign]) @ measured
                success += mechanism.T @ mechanism
                combined = np.kron(IDENTITY, mechanism)
                output += combined @ input_state @ combined.T
    np.testing.assert_allclose(success, accept * IDENTITY, atol=1e-13)
    np.testing.assert_allclose(np.trace(output), accept, atol=1e-13)
    return BELL @ output @ BELL / accept


def random_unitary(generator):
    return np.linalg.qr(generator.normal(size=(2, 2)) + 1j * generator.normal(size=(2, 2)))[0]


def check_random_local_operations():
    generator = np.random.default_rng(721)
    checks = 64
    for _ in range(checks):
        overlaps = generator.uniform(0, 0.99, 3)
        code = np.stack([branch(overlaps, label) for label in (0, 1)], axis=1)
        first_helper, second_helper = [random_unitary(generator).conj().T for _ in range(2)]
        event_total = smaller_total = bell_total = 0.0
        for first, second in product((0, 1), repeat=2):
            filter_operator = np.diag(generator.uniform(0, 1, 2)) @ random_unitary(generator)
            conditional = np.kron(filter_operator, np.kron(first_helper[first], second_helper[second])) @ code
            large, small = np.linalg.svd(conditional, compute_uv=False)
            event_total += (large ** 2 + small ** 2) / 2
            smaller_total += small ** 2 / 2
            bell_total += (large + small) ** 2 / 4
        assert smaller_total <= (1 - overlaps[0]) / 2 + 1e-13
        assert bell_total <= event_total * ceiling(overlaps[0], event_total) + 1e-13
    return checks


def main():
    checks = check_random_local_operations()
    overlaps = (0.8, 0.6, 0.5)
    local = check_direct_recovery(overlaps, 1, 0.60)
    joint = check_direct_recovery(overlaps, 3, 0.60)
    np.testing.assert_allclose(local, ceiling(overlaps[0], 0.60), atol=1e-13)
    np.testing.assert_allclose(joint, 1, atol=1e-13)

    rng = np.random.default_rng(820)
    for _ in range(30):
        overlap_values = tuple(rng.uniform(0.03, 0.97, 4))
        group_size = rng.integers(1, len(overlap_values) + 1)
        accept = (1 - prod(overlap_values[:group_size])) * rng.uniform(0.1, 1)
        withheld = tuple(index for index in range(group_size, len(overlap_values)) if rng.integers(2))
        source_factor = rng.uniform(0, 1)
        parity_error = rng.uniform(0, 0.5)
        recovered = check_direct_recovery(overlap_values, group_size, accept, withheld, source_factor, parity_error)
        combined = source_factor * (1 - 2 * parity_error) * prod(overlap_values[index] for index in withheld)
        np.testing.assert_allclose(recovered, (1 + combined) / 2, atol=1e-13)

    with_all_help = check_direct_recovery(overlaps, 1, 0.20)
    withheld = check_direct_recovery(overlaps, 1, 0.20, withheld=(2,))
    early_choice = check_direct_recovery(overlaps, 1, 0.20, source_factor=0)
    np.testing.assert_allclose([with_all_help, withheld, early_choice], [1, 0.75, 0.5], atol=1e-13)
    print(f'local fidelity={local:.9f}; joint fidelity={joint:.9f} at acceptance 0.60')
    print(f'exact-range fidelities with full help, withheld bit and early choice: {with_all_help:.6f}, {withheld:.6f}, {early_choice:.6f}')
    print(f'Checked {checks} random local protocols and 30 controlled message-loss settings.')


if __name__ == '__main__':
    main()
