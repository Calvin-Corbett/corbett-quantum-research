"""Check causal pointer-write echoes and recovery with collected output modes."""

import numpy as np


def lower_echo(duration):
    # Memory width is one in these dimensionless checks.
    if duration <= .5:
        return 2*duration**3/3
    if duration < 1:
        return 2*duration**3/3-(2*duration-1)**3/6
    return duration-.5


def switch_off(duration):
    return duration**2-duration**3/3 if duration <= 1 else duration-1/3


def box_output(time, segments):
    amplitudes = np.zeros_like(time)
    for left, right, value, slope in segments:
        end = np.minimum(time, right)
        start = np.maximum(time-1, left)
        duration = np.maximum(end-start, 0)
        amplitudes += duration*(value+slope*(start+duration/2-left))
    return amplitudes


def integrate_output(segments):
    cuts = sorted({0, *[t for left, right, _, _ in segments
                        for t in (left, right, left+1, right+1)]})
    nodes, weights = np.polynomial.legendre.leggauss(4)
    low, high = np.array(cuts[:-1]), np.array(cuts[1:])
    step = (high-low)/2
    points = (low+high)[:, None]/2+step[:, None]*nodes
    return np.dot(step, box_output(points, segments)**2 @ weights)


def tapered_optimal_control(duration, periods):
    turning = 2*duration if duration <= .5 else duration+.5
    initial = [(0, duration, 1, 0), (duration, turning, -1, 0)]
    base = [(max(left, turning-1)-turning+1, right-turning+1, value)
            for left, right, value, _ in initial if right > turning-1]
    for i in range(periods):
        for left, right, value in base:
            initial.append((turning+i+left, turning+i+right,
                            value*(1-(i+left)/periods), -value/periods))
    return initial


def echo_checks(rng):
    for _ in range(108):
        duration = np.exp(rng.uniform(-2, 2))
        assert np.isclose(integrate_output([(0, duration, 1, 0)]),
                          switch_off(duration), atol=1e-13)
        intervals = np.r_[duration, duration+np.cumsum(rng.uniform(.05, .5, 12))]
        arbitrary_tail = [(a, b, rng.uniform(-1, 1), 0)
                          for a, b in zip(intervals, intervals[1:])]
        assert integrate_output([(0, duration, 1, 0)]+arbitrary_tail) >= lower_echo(
            duration)-1e-12
        for periods in (8, 32):
            residual = integrate_output(tapered_optimal_control(duration, periods))
            assert lower_echo(duration)-1e-12 <= residual
            assert residual <= lower_echo(duration)+(periods+1)/(4*periods**2)+1e-12
    print("108 arbitrary and tapered causal-echo controls passed")


def random_channel(rng, dimension):
    raw = rng.normal(size=(3*dimension, dimension))+1j*rng.normal(
        size=(3*dimension, dimension))
    q, _ = np.linalg.qr(raw)
    return np.split(q, 3)


def apply_channel(state, operators):
    return sum(k @ state @ k.conj().T for k in operators)


def partial_trace_last(state, keep, drop):
    return np.einsum("iaja->ij", state.reshape(keep, drop, keep, drop))


def causality_checks(rng):
    for _ in range(72):
        vector = rng.normal(size=8)+1j*rng.normal(size=8)
        vector /= np.linalg.norm(vector)
        joint = np.outer(vector, vector.conj())
        hidden_counter = [np.kron(np.eye(4), k) for k in random_channel(rng, 2)]
        control = [np.kron(k, np.eye(2)) for k in random_channel(rng, 4)]
        actual = partial_trace_last(apply_channel(apply_channel(joint, hidden_counter),
                                                  control), 4, 2)
        ordinary = partial_trace_last(apply_channel(joint, control), 4, 2)
        assert np.allclose(actual, ordinary, atol=1e-14)
    print("72 hidden-record and subsequent-control equivalence cases passed")


def field_overlap(exponent):
    return np.array([np.exp(-exponent), np.sqrt(-np.expm1(-2*exponent))])


def reference_controls(rng):
    bell = np.eye(2).ravel()/np.sqrt(2)
    local_ground = np.array([1, 0])
    for _ in range(72):
        total = rng.uniform(.001, 12)
        capture = rng.uniform(0, 1)
        collected = field_overlap(capture*total)
        lost = field_overlap((1-capture)*total)
        written = (np.kron(np.kron([1, 0, 0, 0], local_ground), local_ground)
                   + np.kron(np.kron([0, 0, 0, 1], collected), lost))/np.sqrt(2)
        correction = np.eye(8)
        correction[6:8, 6:8] = [collected, [-collected[1], collected[0]]]
        joint_undo = np.kron(correction, np.eye(2)) @ written
        recovered = partial_trace_last(np.outer(joint_undo, joint_undo), 4, 4)
        assert np.isclose(bell @ recovered @ bell, (1+np.exp(-(1-capture)*total))/2)
        projected = np.outer(written, written)
        projected[:8, 8:] = 0
        projected[8:, :8] = 0
        u = np.kron(correction, np.eye(2))
        recovered_after_projection = partial_trace_last(u @ projected @ u.T, 4, 4)
        assert np.isclose(bell @ recovered_after_projection @ bell, .5)
    print("72 contained-field echo and sharp-projection controls passed")


def example():
    for duration in (.25, .5, .75, 1, 10):
        print(f"Write/memory ratio {duration:g}: stop {switch_off(duration):.8g}, "
              f"optimal late-control infimum {lower_echo(duration):.8g}")
    exponent = 8.7944
    capture = 1+np.log(2*.9-1)/exponent
    print(f"Capture for 90% ideal Bell fidelity at D={exponent:g}: {capture:.8g}")


if __name__ == "__main__":
    rng = np.random.default_rng(20261210)
    echo_checks(rng)
    causality_checks(rng)
    reference_controls(rng)
    example()
