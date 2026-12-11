"""Bound a sharp occupation projection during the published two-phonon drive."""

import argparse
import hashlib
from pathlib import Path

import h5py
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

from marti_threshold_check import DATA_MD5, fit_density, loss_only_threshold_bound, parity_data, parity_integral, parity_operators


DRIVE_SNAPSHOTS = ((1, "20230913_231145"), (3, "20230913_232248"), (5, "20230913_233357"),
                   (6, "20230913_234926"), (9, "20230914_000047"), (12, "20230914_001218"),
                   (15, "20230914_002812"))


def occupation_ceiling(elapsed, drive, upward_rate, initial_occupation):
    if upward_rate == 0:
        return np.sinh(np.arcsinh(np.sqrt(initial_occupation)) + 2*drive*elapsed)**2
    growth = 4*drive + upward_rate
    injection = 2*drive + upward_rate
    return initial_occupation * np.exp(growth*elapsed) + injection/growth * np.expm1(growth*elapsed)


def coherence_ceiling(end, start, drive, decay, heating, initial_occupation, selection_rate):
    def supply(time):
        population = occupation_ceiling(time, drive, heating, initial_occupation)
        return np.sqrt(6)*drive + decay*population/2 + heating/np.sqrt(2)

    return quad(lambda time: np.exp(-selection_rate*(end-time))*supply(time), start, end, epsabs=2e-11)[0]


def check_lindblad_model():
    dimension = 10
    annihilation = np.diag(np.sqrt(np.arange(1, dimension)), k=1)
    creation = annihilation.T
    number = creation @ annihilation
    ground = np.zeros((dimension, dimension), dtype=complex)
    ground[0, 0] = 1
    drive, decay, heating = 0.08, 0.1, 0.012
    hamiltonian = drive*(creation@creation + annihilation@annihilation) + .13*number + .015*number@number

    def dissipator(operator, state):
        operator_square = operator.T @ operator
        return operator@state@operator.T - (operator_square@state + state@operator_square)/2

    def derivative(_, flat, selection):
        state = flat.reshape(dimension, dimension)
        result = -1j*(hamiltonian@state-state@hamiltonian)
        result += decay*dissipator(annihilation, state) + heating*dissipator(creation, state)
        result[:2, 2:] -= selection*state[:2, 2:]
        result[2:, :2] -= selection*state[2:, :2]
        return result.ravel()

    extents = np.linspace(0, 6, 30)
    for rate in (0, 0.15, 1, 3):
        solution = solve_ivp(derivative, (0, 6), ground.ravel(), args=(rate,), t_eval=extents,
                             rtol=2e-10, atol=2e-12)
        assert solution.success
        for time, flat in zip(solution.t, solution.y.T):
            state = flat.reshape(dimension, dimension)
            maximum = coherence_ceiling(time, 0, drive, decay, heating, 0, rate)
            assert np.linalg.svd(state[:2, 2:], compute_uv=False).sum() <= maximum + 1e-10


def print_clock_bounds(instant, point, drive, decay, heating, initial_occupation):
    initial_cross = np.sqrt(initial_occupation/2)

    def above_point(rate):
        return (initial_cross*np.exp(-rate*instant)
                + coherence_ceiling(instant, 0, drive, decay, heating, initial_occupation, rate) - point)

    def refill(duration):
        return coherence_ceiling(instant, instant-duration, drive, decay, heating, initial_occupation, 0) - point

    rate_cap = brentq(above_point, 0, 10)
    minimum_rebuild = brentq(refill, 0, instant)
    fast_clock_cap = above_point(1000) + point
    extra_passive_delay = loss_only_threshold_bound(np.exp(-15/132))
    print(f"At {instant:g} us and drive cap {drive*1e3/(2*np.pi):.1f} kHz: coherence {point:.6f}, "
          f"clock <= {rate_cap:.6f}/us, last sharp projection >= {minimum_rebuild:.6f} us earlier, "
          f"1 ns clock coherence <= {fast_clock_cap:.6f} (with up to 15 us extra loss <= "
          f"{fast_clock_cap+extra_passive_delay:.6f})")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("hdf5", type=Path)
    args = parser.parse_args()
    check_lindblad_model()
    with args.hdf5.open("rb") as file:
        if hashlib.file_digest(file, "md5").hexdigest() != DATA_MD5:
            parser.error("File does not match the published HDF5 archive.")
    points = {}
    with h5py.File(args.hdf5, "r") as archive:
        keys = list(archive.keys())
        for time, key in DRIVE_SNAPSHOTS:
            alpha, data, calibration, _, _ = parity_data(archive, keys, key)
            state, _ = fit_density(parity_operators(alpha, 16), data)
            point = abs(state[0, 2])
            check, _ = parity_integral(alpha, data, 1)
            points[time] = point
            print(f"{time:2} us archive {key}, calibration {calibration}: |rho02|={point:.6f}, parity={check:.6f}")
    for time in (6, 9):
        for drive_khz, heating in ((7.6, 0.0), (15.0, 0.0), (15.0, 0.01)):
            print_clock_bounds(time, points[time], 2*np.pi*drive_khz/1000, 0.1, heating, 0.05)


if __name__ == "__main__":
    main()
