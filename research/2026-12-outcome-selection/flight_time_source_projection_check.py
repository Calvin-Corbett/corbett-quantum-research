"""Check a causal projection clock with separate basis and event times."""

from math import cos, pi, sin, sqrt

import numpy as np


IDENTITY = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
PAULI = (X, Y, Z)
BELL = np.array([1, 0, 0, 1]) / sqrt(2)
BELL_STATE = np.outer(BELL, BELL)


def control(angle):
    return cos(angle / 2) * IDENTITY + 1j * sin(angle / 2) * Y


def conjugate(operator, state):
    return operator @ state @ operator.conj().T


def project_in_flight(sample, time, deadline, angle):
    motion_at_sample = control(angle(sample))
    motion_at_event = control(angle(time))
    motion_at_deadline = control(angle(deadline))
    transport = motion_at_event @ motion_at_sample.conj().T
    signed_axis = conjugate(transport, Z)
    initial_motion = np.kron(IDENTITY, motion_at_event)
    state_at_event = conjugate(initial_motion, BELL_STATE)
    action = np.kron(IDENTITY, signed_axis)
    kicked = (state_at_event + conjugate(action, state_at_event)) / 2
    projectors = [(np.eye(4) + sign * action) / 2 for sign in (-1, 1)]
    projected = sum(conjugate(projection, state_at_event) for projection in projectors)
    np.testing.assert_allclose(projected, kicked, atol=1e-13)

    final_motion = np.kron(IDENTITY, motion_at_deadline @ motion_at_event.conj().T)
    undo = np.kron(IDENTITY, motion_at_deadline.conj().T)
    return conjugate(undo, conjugate(final_motion, projected))


def transfer(state):
    return np.array([
        [np.trace(np.kron(reference.T, source) @ state).real for reference in PAULI]
        for source in PAULI
    ])


def output_state(schedule, deadline, angle):
    output = BELL_STATE.astype(complex)
    for sample, time, probability in schedule:
        if time <= deadline:
            output += probability * (project_in_flight(sample, time, deadline, angle) - BELL_STATE)
    return output


def check_random_timing():
    generator = np.random.default_rng(628)
    cases = 48
    for _ in range(cases):
        size = 16
        earlier = generator.uniform(0, 1, size)
        event = earlier + generator.uniform(0, 1, size)
        weights = generator.dirichlet(np.ones(size + 1))[:-1]
        schedule = list(zip(earlier, event, weights))
        frequency = generator.uniform(-8, 8)
        angle = lambda time: frequency * time
        deadline = generator.uniform(0, 2)
        active = event <= deadline
        clocks = earlier[active]
        active_weights = weights[active]
        measured = transfer(output_state(schedule, deadline, angle))
        axes = np.array([(sin(angle(clock)), 0, cos(angle(clock))) for clock in clocks]).reshape((-1, 3))
        expected = np.eye(3) * (1 - active_weights.sum()) + axes.T @ (active_weights[:, None] * axes)
        np.testing.assert_allclose(measured, expected, atol=1e-13)
        transform = measured[2, 2] - measured[0, 0] + 2j * measured[0, 2]
        np.testing.assert_allclose(transform, active_weights @ np.exp(2j * frequency * clocks), atol=1e-13)

        # Subtracting two deadlines gives one cell of the joint timing law.
        begin, end = (0.3, 0.5)
        pulse = lambda time: pi / 4 if begin <= time < end else 0
        first, second = deadline / 2, deadline
        cumulative_before = transfer(output_state(schedule, first, pulse))[0, 2]
        cumulative_after = transfer(output_state(schedule, second, pulse))[0, 2]
        in_cell = (earlier >= begin) & (earlier < end) & (event > first) & (event <= second)
        np.testing.assert_allclose(2 * (cumulative_after - cumulative_before), weights[in_cell].sum(), atol=1e-13)

        # Compare the actual Born label on one rank-two input to its sampled-frame effect.
        density = np.array([[0.61, 0.20j], [-0.20j, 0.39]])
        move_at_sample = control(angle(earlier[0]))
        move_at_event = control(angle(event[0]))
        axis = conjugate(move_at_event @ move_at_sample.conj().T, Z)
        in_event_frame = conjugate(move_at_event, density)
        measured_chance = np.trace((IDENTITY + axis) @ in_event_frame).real / 2
        sampled_chance = np.trace((IDENTITY + Z) @ conjugate(move_at_sample, density)).real / 2
        np.testing.assert_allclose(measured_chance, sampled_chance, atol=1e-13)
    return cases


def uniform_schedule(sample_offset, event_offset, deadline, window):
    # Within these intervals the drive setting at the sample and the event cut are constant.
    knots = [0, 1, window[0] - sample_offset, window[1] - sample_offset, deadline - event_offset]
    knots = sorted(point for point in knots if 0 <= point <= 1)
    return [
        ((start + end) / 2 + sample_offset, (start + end) / 2 + event_offset, end - start)
        for start, end in zip(knots, knots[1:]) if end > start
    ]


def check_worked_example():
    deadline = 0.70
    window = (0.10, 0.40)
    pulse = lambda time: pi / 4 if window[0] <= time < window[1] else 0
    examples = (
        ('emission', 0.0, 0.0, 0.7, 0.3),
        ('earlier basis at arrival', 0.0, 0.3, 0.4, 0.3),
        ('current basis at arrival', 0.3, 0.3, 0.4, 0.1),
    )
    finished = []
    for name, sample_offset, event_offset, fraction, cell in examples:
        schedule = uniform_schedule(sample_offset, event_offset, deadline, window)
        measured = transfer(output_state(schedule, deadline, pulse))
        np.testing.assert_allclose([1 - measured[1, 1], 2 * measured[0, 2]], [fraction, cell], atol=1e-13)
        finished.append(transfer(output_state(schedule, 1.31, pulse)))
        print(f'{name}: event fraction={1 - measured[1, 1]:.6f}; basis-time witness={2 * measured[0, 2]:.6f}')
    np.testing.assert_allclose(finished[0], finished[1], atol=1e-13)
    assert not np.allclose(finished[1], finished[2])
    np.testing.assert_allclose(transfer(output_state([], deadline, pulse)), np.eye(3), atol=1e-13)


if __name__ == '__main__':
    checked = check_random_timing()
    check_worked_example()
    print(f'Checked {checked} joint time laws, Born weights, deadline differences, phase kicks and the round-trip example.')
