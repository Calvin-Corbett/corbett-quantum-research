"""Check capture witnesses and the finite quantum modulation reference."""

import numpy as np


def pump_shifts(total):
    """Use left-mode occupation as the index in each fixed total-number space."""
    left = np.eye(total + 2, total + 1, k=-1)
    right = np.eye(total + 2, total + 1)
    return left, right


def check_pump_overlap():
    for total in (0, 1, 2, 4, 9, 19, 40):
        left, right = pump_shifts(total)
        assert np.allclose(left.T @ left, np.eye(total + 1))
        assert np.allclose(right.T @ right, np.eye(total + 1))
        transfer = right.T @ left
        assert np.allclose(np.diag(transfer), 0)
        optimum = np.linalg.eigvalsh((transfer + transfer.T) / 2)[-1]
        expected = np.cos(np.pi / (total + 2))
        assert abs(optimum - expected) < 1e-14
        state = np.sqrt(2 / (total + 2)) * np.sin(np.pi * np.arange(1, total + 2) / (total + 2))
        assert abs(np.linalg.norm(state) - 1) < 1e-14
        assert abs(np.vdot(right @ state, left @ state) - optimum) < 1e-14
        assert abs(np.trace(transfer @ np.diag(state**2))) < 1e-14
        print(f"{total:2d} pump quanta: optimal overlap {optimum:.9f}, locally dephased overlap 0")


def detector_state(probability_left, probability_right, overlap):
    state = np.zeros((9, 9), dtype=complex)
    gg, ge, gf, eg, fg = 0, 1, 2, 3, 6
    state[gf, gf], state[fg, fg] = probability_right, probability_left
    state[eg, eg], state[ge, ge] = 0.23, 0.24
    state[gg, gg] = 1 - state.trace()
    state[fg, gf] = np.sqrt(probability_left * probability_right) * overlap
    state[gf, fg] = state[fg, gf].conjugate()
    assert np.min(np.linalg.eigvalsh(state)) > -1e-14
    return state


def max_sharp_fraction(left, right, coherence):
    if coherence == 0:
        return 1.0
    smaller = min(left, right)
    surviving = 2 * coherence if coherence <= smaller else smaller + coherence**2 / smaller
    return 1 - surviving / (left + right)


def check_detector_witness():
    x = np.array([[0, 0, 1], [0, 0, 0], [1, 0, 0]])
    y = np.array([[0, 0, -1j], [0, 0, 0], [1j, 0, 0]])
    real_witness = (np.kron(x, x) + np.kron(y, y)) / 4
    imag_witness = (np.kron(y, x) - np.kron(x, y)) / 4
    p_left, p_right = 0.18, 0.19
    gg, gf, fg, ff = 0, 2, 6, 8
    maximum = np.sqrt(p_left * p_right)
    for overlap in (0, 0.5, np.exp(0.63j) * 0.98, 1):
        state = detector_state(p_left, p_right, overlap)
        assert np.allclose(state.diagonal(), detector_state(p_left, p_right, 0).diagonal())
        implied = np.trace(real_witness @ state) + 1j * np.trace(imag_witness @ state)
        assert abs(implied - state[fg, gf]) < 1e-14
        transposed = state.reshape(3, 3, 3, 3).transpose(0, 3, 2, 1).reshape(9, 9)
        assert abs(transposed[ff, gg] - state[fg, gf]) < 1e-14
        partial_transpose_determinant = np.linalg.det(transposed[np.ix_([gg, ff], [gg, ff])]).real
        assert abs(partial_transpose_determinant + abs(implied)**2) < 1e-14
        result = max_sharp_fraction(p_left, p_right, abs(implied))
        assert -1e-14 <= result <= 1
        print(f"Overlap {abs(overlap):.2f}: measured |z| {abs(implied):.9f}, "
              f"maximum branch-sharp part {max(result, 0):.6f}")
    print(f"Capture fraction {p_left + p_right:.2f}, ideal |z| {maximum:.9f}, "
          f"ideal aligned XX+YY {4*maximum:.9f}")


def phase_scan_with_loss():
    # A detector contrast lower bounds path coherence with phase-independent
    # efficiency and nonnegative background. All data in Fig. 3 are upstream
    # of the modulated two-phonon capture operation tested in Fig. 4.
    for p_left, p_right in ((0.5, 0.5), (0.17, 0.74)):
        ideal = np.sqrt(p_left * p_right)
        for fraction in (0.0, 0.12, 1.0):
            surviving = ideal * (1 - fraction)
            for efficiency, background in ((1.0, 0.0), (0.72, 0.02), (0.37, 0.05)):
                midpoint = background + efficiency * (p_left + p_right) / 2
                difference = efficiency * surviving
                visibility = difference / midpoint
                assert visibility <= 1 - fraction + 1e-14
    reported_dip_depth = 0.968
    reported_visibility = reported_dip_depth / (2 - reported_dip_depth)
    print(f"Common upstream sharp projection ceiling at the reported point: {1 - reported_visibility:.6f}")


if __name__ == "__main__":
    check_pump_overlap()
    check_detector_witness()
    phase_scan_with_loss()
