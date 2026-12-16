"""Check commuting click effects, finite deviations and silent program phase."""

from itertools import product

import numpy as np

from hidden_setting_force_click_check import BELL, BIT_FLIP, flag_state, launch, recover


def positive_root(operator):
    values, vectors = np.linalg.eigh(operator)
    assert values.min() >= -1e-13
    return (vectors * np.sqrt(np.maximum(values, 0))) @ vectors.conj().T


def random_effect(generator, dimension):
    basis = generator.normal(size=(dimension, dimension)) + 1j * generator.normal(size=(dimension, dimension))
    unitary, _ = np.linalg.qr(basis)
    return (unitary * generator.uniform(0, 1, dimension)) @ unitary.conj().T


def local_effects(generator, dimension, overlap):
    identity = np.eye(dimension)
    first = (1 - overlap ** 2) * random_effect(generator, dimension)
    room = positive_root(identity - overlap ** 2 * np.linalg.inv(identity - first))
    second = room @ random_effect(generator, dimension) @ room
    return first, second


def check_gram(pair, overlap):
    first, second = pair
    identity = np.eye(first.shape[0])
    input_gram = np.block([[identity, overlap * identity], [overlap * identity, identity]])
    zero = np.zeros_like(first)
    yes = np.block([[positive_root(first), zero], [zero, positive_root(second)]])
    no = positive_root(input_gram - yes.conj().T @ yes)
    isometry_on_inputs = np.vstack([yes, no])
    np.testing.assert_allclose(isometry_on_inputs.conj().T @ isometry_on_inputs, input_gram, atol=1e-13)
    return no[:, :first.shape[0]], no[:, first.shape[0]:]


def flag_probabilities(state, first, second):
    outcomes_a = (np.eye(first.shape[0]) - first, first)
    outcomes_b = (np.eye(second.shape[0]) - second, second)
    return np.array([
        np.vdot(state, np.kron(outcomes_a[a], outcomes_b[b]) @ state).real
        for a, b in product((0, 1), repeat=2)
    ])


def check_programs():
    rng = np.random.default_rng(114)
    cases = 64
    for _ in range(cases):
        s_a, s_b = rng.uniform(0.1, 0.96, 2)
        effects_a = local_effects(rng, 2, s_a)
        effects_b = local_effects(rng, 3, s_b)
        check_gram(effects_a, s_a)
        check_gram(effects_b, s_b)

        eigenvalues, basis = np.linalg.eigh(effects_a[0])
        pinched = (basis * np.diag(basis.conj().T @ effects_a[1] @ basis).real) @ basis.conj().T
        local_diagonals = [eigenvalues, np.diag(basis.conj().T @ pinched @ basis).real]
        check_gram((effects_a[0], pinched), s_a)
        delta = np.linalg.norm(effects_a[1] - pinched, 2)
        commutator = effects_a[0] @ effects_a[1] - effects_a[1] @ effects_a[0]
        np.testing.assert_allclose(np.linalg.norm(commutator, 2), delta * np.diff(eigenvalues)[0], atol=1e-13)

        auxiliary = rng.normal(size=(2, 3)) + 1j * rng.normal(size=(2, 3))
        auxiliary /= np.linalg.norm(auxiliary)
        unnormalized_b = basis.conj().T @ auxiliary
        weights = np.linalg.norm(unnormalized_b, axis=1) ** 2
        classical = np.zeros((2, 4))
        exclusive = 0.0
        for setting, weight in enumerate(weights):
            conditional_b = unnormalized_b[setting] / sqrt_positive(weight)
            a_rates = [rates[setting] for rates in local_diagonals]
            b_rates = [np.vdot(conditional_b, effect @ conditional_b).real for effect in effects_b]
            assert (1 - a_rates[0]) * (1 - a_rates[1]) >= s_a ** 2 - 1e-13
            assert (1 - b_rates[0]) * (1 - b_rates[1]) >= s_b ** 2 - 1e-13
            for path, (a, b) in enumerate(zip(a_rates, b_rates)):
                classical[path] += weight * np.array([(1 - a) * (1 - b), (1 - a) * b, a * (1 - b), a * b])
                exclusive += weight * max(a, b) / 2

        old = [flag_probabilities(auxiliary.ravel(), a, b) for a, b in zip(effects_a, effects_b)]
        new = [flag_probabilities(auxiliary.ravel(), a, b) for a, b in zip((effects_a[0], pinched), effects_b)]
        np.testing.assert_allclose(new, classical, atol=1e-13)
        np.testing.assert_allclose(new[0], old[0], atol=1e-13)
        assert abs(new[1][0] - old[1][0]) <= delta + 1e-13
        assert new[1][3] <= old[1][3] + (1 - s_b ** 2) * delta + 1e-13

        classical_limit = max(1 - s_a, 1 - s_b, (2 - s_a ** 2 - s_b ** 2) / 2)
        any_yes = 1 - (old[0][0] + old[1][0]) / 2
        bounded = classical_limit + (delta + sqrt_positive(old[0][3]) + sqrt_positive(old[1][3] + (1 - s_b ** 2) * delta)) / 2
        assert exclusive <= classical_limit + 1e-13
        assert any_yes <= bounded + 1e-13
    return cases


def sqrt_positive(value):
    return np.sqrt(max(value, 0))


def check_exclusive_gap():
    rng = np.random.default_rng(373)
    cases = 36
    for _ in range(cases):
        s_a, s_b = sorted(rng.uniform(0.10, 0.98, 2))
        weight = rng.uniform(0.1, 0.9)
        joint_program = np.diag(np.sqrt([weight, 1 - weight]))
        modes_a = []
        modes_b = []
        for _ in range(2):
            first = rng.normal(size=2) + 1j * rng.normal(size=2)
            first /= np.linalg.norm(first)
            directed = joint_program @ first.conj()
            second = np.array([-directed[1].conj(), directed[0].conj()])
            second /= np.linalg.norm(second)
            modes_a.append(first)
            modes_b.append(second)
        pairs = []
        failures = []
        for modes, overlap in ((modes_a, s_a), (modes_b, s_b)):
            mode_overlap = abs(np.vdot(*modes))
            # A common strength that satisfies the two rank-one effect constraint.
            strength = (1 - overlap ** 2) / (1 + overlap * mode_overlap)
            pair = [strength * np.outer(mode, mode.conj()) for mode in modes]
            pairs.append(pair)
            failures.append(check_gram(pair, overlap))
        average = np.mean([flag_probabilities(joint_program.ravel(), a, b) for a, b in zip(*pairs)], axis=0)
        np.testing.assert_allclose(average[3], 0, atol=1e-13)
        global_limit = 1 - s_a * s_b
        gap = global_limit - (1 - average[0])
        failure_vectors = [np.kron(a, b) @ joint_program.ravel() for a, b in zip(*failures)]
        np.testing.assert_allclose(np.linalg.norm(failure_vectors[0] - failure_vectors[1]) ** 2, 2 * gap, atol=1e-13)
        weaker_gap = s_b ** 2 - s_a * s_b
        required_gap = (global_limit - (1 - s_a)) * weaker_gap ** 2 / (weaker_gap ** 2 + 2 * (1 - s_b ** 2))
        assert gap >= required_gap - 1e-13
    return cases


def check_silence():
    overlaps = (0.60, 0.80)
    raw = np.array([0.50, 0.18, 0.32, 0])
    tested = ((1, 1), (0, 1), (1, 0), (0.31, 0.72))
    accepted_states = []
    for program, projection_survival in tested:
        # An event at yes changes the accepted states only, so the silent branch uses source_factor=1.
        held_path = launch(*overlaps, program, prior=1, source_factor=1)
        silent = flag_state(held_path, 0, 0)
        parity = np.trace(silent @ np.kron(np.eye(2), np.kron(BIT_FLIP, BIT_FLIP))) / np.trace(silent)
        np.testing.assert_allclose(parity, 0.96 * program, atol=1e-13)
        input_bell = launch(*overlaps, program, prior=0.5, source_factor=projection_survival)
        flags = [flag_state(input_bell, a, b) for a, b in product((0, 1), repeat=2)]
        np.testing.assert_allclose([np.trace(state) for state in flags], raw, atol=1e-13)
        corrected = [recover(flags[2], 0) / raw[2], recover(flags[1], 1) / raw[1]]
        accepted_states.append(corrected)
        for state in corrected:
            np.testing.assert_allclose(BELL @ state @ BELL, (1 + program * projection_survival) / 2, atol=1e-13)
    np.testing.assert_allclose(accepted_states[1], accepted_states[2], atol=1e-13)
    print('same accepted state after earlier full program dephasing and after projection at yes')
    print('silent-trial parity: 0 with earlier dephasing; 0.96 with projection only at yes')


if __name__ == '__main__':
    checked = check_programs()
    exclusive = check_exclusive_gap()
    check_silence()
    joint_ceiling, stronger_ceiling, weaker_capacity, overlap_gap = 0.52, 0.40, 0.36, 0.16
    separate_ceiling = joint_ceiling - (joint_ceiling - stronger_ceiling) * overlap_gap ** 2 / (overlap_gap ** 2 + 2 * weaker_capacity)
    np.testing.assert_allclose(separate_ceiling, 0.51587982832618, atol=1e-12)
    print(f'unequal-program exclusive ceiling={separate_ceiling:.9f}; joint ceiling={joint_ceiling:.2f}')
    print(f'Checked {checked} commuting reductions, {exclusive} exclusive unequal-probe bounds and their Gram dilations.')
