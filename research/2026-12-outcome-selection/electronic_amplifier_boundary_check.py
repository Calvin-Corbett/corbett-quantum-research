"""Verify the entanglement-breaking condition for a noisy signal and idler."""

import math

import numpy as np
from scipy.constants import Boltzmann, Planck


I = np.eye(2)
J = np.array([[0, 1], [-1, 0]])
Z = np.diag([1, -1])
J2 = np.kron(np.eye(2), J)
J3 = np.kron(np.eye(3), J)


def output_model(gain, occupation, signal, idler):
    signal_scale, signal_noise = signal
    idler_scale, idler_noise = idler
    signal_gain = np.sqrt(signal_scale * gain)
    conjugate_gain = np.sqrt(idler_scale * (gain - 1))
    X = np.vstack((signal_gain * I, conjugate_gain * Z))
    idler_input = np.vstack((np.sqrt(signal_scale * (gain - 1)) * Z,
                             np.sqrt(idler_scale * gain) * I))
    added_noise = np.diag(np.repeat([signal_noise, idler_noise], 2))
    Y = (occupation + 0.5) * idler_input @ idler_input.T + added_noise
    return X, Y


def joint_margin(gain, occupation, signal, idler):
    signal_scale, signal_noise = signal
    idler_scale, idler_noise = idler
    signal_excess = signal_noise - (1 + signal_scale) / 2
    idler_floor = idler_noise + (1 + idler_scale) / 2
    thermal_contribution = occupation * signal_scale * (gain - 1)
    return signal_excess + thermal_contribution * idler_floor / (
        idler_floor + occupation * idler_scale * gain)


def minimum_partial_transpose_eigenvalue(X, Y, squeezing):
    variance = np.cosh(2 * squeezing) / 2
    amplitude = np.sinh(2 * squeezing) / 2
    # The reference has already been transposed, converting its cross block
    # from amplitude * Z @ X.T to amplitude * X.T.
    covariance = np.block([[variance * I, amplitude * X.T],
                           [amplitude * X, variance * X @ X.T + Y]])
    omega = J3 if X.shape[0] == 4 else J2
    return np.linalg.eigvalsh(covariance + 0.5j * omega)[0]


def check_noisy_channels():
    rng = np.random.default_rng(5816)
    cases = 0
    for _ in range(700):
        gain, occupation, squeezing = rng.uniform(1, 12), rng.uniform(0, 1.5), rng.uniform(0.1, 1.6)
        scales = rng.uniform(0, 3, 2)
        noises = abs(1 - scales) / 2 + rng.uniform(0, 1.0, 2)
        signal, idler = tuple(zip(scales, noises))
        X, Y = output_model(gain, occupation, signal, idler)
        assert np.linalg.eigvalsh(Y + 0.5j*(J2 - X @ J @ X.T))[0] >= -1e-12
        margin = joint_margin(gain, occupation, signal, idler)
        if abs(margin) < 1e-9:
            continue
        direct = np.linalg.eigvalsh(Y + 0.5j*(J2 + X @ J @ X.T))[0]
        finite = minimum_partial_transpose_eigenvalue(X, Y, squeezing)
        assert (margin >= 0) == (direct >= 0) == (finite >= 0)
        cases += 1
    assert cases >= 690


def check_signal_readout():
    gain = 3.7
    z = 0.63 + 0.41j
    amplitude = np.sqrt(1 - 1/gain)
    # Input photon number n and output idler photon number k.
    for n in range(8):
        for k in range(8):
            pair = np.sqrt(math.comb(n+k, k)) * amplitude**k / gain**((n+1)/2)
            bra = np.exp(-abs(z)**2/2) * z.conjugate()**(n+k) / np.sqrt(math.factorial(n+k))
            idler = np.exp(-abs(amplitude*z)**2/2) * (amplitude*z.conjugate())**k / np.sqrt(math.factorial(k))
            source = np.exp(-abs(z)**2/(2*gain)) * (z.conjugate()/np.sqrt(gain))**n / np.sqrt(math.factorial(n))
            np.testing.assert_allclose(pair*bra, idler*source/np.sqrt(gain), atol=1e-13)


def main():
    check_noisy_channels()
    check_signal_readout()
    calibrated_noise = Boltzmann * 2.62 / (Planck * 7.62e9)
    hemt_gain = 10**(40 / 10)
    threshold = (1 + 1/hemt_gain) / 2
    print(f"Published noise calibration: {calibrated_noise:.5f} input-referred quanta")
    print(f"Gaussian entanglement-breaking threshold at 40 dB: {threshold:.5f} quanta")
    print(f"Measured noise divided by threshold: {calibrated_noise/threshold:.2f}")
    allowed_squeezing = np.log(calibrated_noise / threshold) / 2
    for angle in np.linspace(0, np.pi, 24):
        rotation = np.array([[np.cos(angle), -np.sin(angle)], [np.sin(angle), np.cos(angle)]])
        extremal_seed = rotation @ np.diag(np.exp([2*allowed_squeezing, -2*allowed_squeezing])) @ rotation.T / 2
        extra_noise = calibrated_noise * hemt_gain * I - (1 + hemt_gain) * extremal_seed
        assert np.linalg.eigvalsh(extra_noise)[0] >= -1e-9
    print(f"Equivalent Gaussian readout descriptions allow up to r={allowed_squeezing:.5f} at any angle.")

    X, Y = output_model(5, 0.25, (1, 0.30), (1, 0))
    signal_only = minimum_partial_transpose_eigenvalue(X[:2], Y[:2, :2], 0.4)
    with_idler = minimum_partial_transpose_eigenvalue(X, Y, 0.4)
    print(f"Thermal idler control: signal PPT eigenvalue {signal_only:.6f}, "
          f"joint PPT eigenvalue {with_idler:.6f}")
    assert signal_only > 0 and with_idler < 0
    print("For the control, the joint boundary is 0.555556 output-referred noise quanta.")
    np.testing.assert_allclose(joint_margin(5, 0.25, (1, 5/9), (1, 0)), 0, atol=1e-13)


if __name__ == "__main__":
    main()
