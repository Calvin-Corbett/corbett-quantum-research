"""Recompute the NV memory contrasts and verify the optical spin-flip echo bound."""

import argparse
import hashlib
import io
import math
from pathlib import Path
import pickle
from urllib.request import urlopen
from zipfile import ZipFile

import numpy as np


SOURCE_ARCHIVE = (
    "https://codeload.github.com/sjoerdloenen/Spectator_Qubit_Figure_Data/zip/"
    "95ae9a22efb89243f72f20b7d467b192a0c6f611"
)
SOURCE_HASHES = {
    "SI_Fig3_data.pkl": "ca228c04a2afdb81034569bfcf1f7e8c84d60f68f27f90af2c37976effb834f4",
    "Fig3c_data_XY_BVL_plot.pkl": "3f7f75e511443064e36eed10d0833fb3a2297525e3092f3ea39f8fa90683f5ed",
    "SI_fig6_SSRO.pkl": "82f39e0d4134990ed680aaeabe40b444cf7ea0eab60dd5b70cb86c17e919987d",
}


def restore_array(reconstruct, args, state, attributes):
    if reconstruct is not np._core.multiarray._reconstruct or attributes is not None:
        raise pickle.UnpicklingError("Unsupported array metadata")
    array = reconstruct(*args)
    array.__setstate__(state)
    return array


class NumericUnpickler(pickle.Unpickler):
    def find_class(self, module, name):
        if module == "numpy" and name in {"ndarray", "dtype"}:
            return getattr(np, name)
        if module in {"numpy.core.multiarray", "numpy._core.multiarray"} and name in {
            "_reconstruct", "scalar",
        }:
            return getattr(np._core.multiarray, name)
        if (module, name) == ("dill._dill", "_create_array"):
            return restore_array
        raise pickle.UnpicklingError(f"Unsupported pickle type: {module}.{name}")


def figure_data(archive, filename):
    entry, = [entry for entry in archive.namelist() if entry.endswith("/" + filename)]
    payload = archive.read(entry)
    if hashlib.sha256(payload).hexdigest() != SOURCE_HASHES[filename]:
        raise ValueError(f"Unexpected contents for {filename}")
    return NumericUnpickler(io.BytesIO(payload)).load()


def verify_archive(archive):
    experiment = figure_data(archive, "SI_Fig3_data.pkl")["experiment"]["msmt"]
    controls = experiment[2]  # both spectators prepared in all three entries
    assert all(controls[count]["x"][0] == 0 for count in controls)
    contrast = np.array([controls[count]["y"][0] for count in (0, 1, 2)])
    readout_losses = 1 - contrast[1:] / contrast[0]
    np.testing.assert_allclose(readout_losses, [0.1147284, 0.1929769], atol=1e-7)
    print("Zero-attempt contrasts:", np.round(contrast, 5))
    print("One and two readout losses:", np.round(readout_losses, 5))

    gate_scan = figure_data(archive, "Fig3c_data_XY_BVL_plot.pkl")[30]
    waits = sorted(gate_scan)
    for index, expected in ((0, 0.4452974), (1, 0.5208494), (3, 0.1410911)):
        time = waits[index]
        measurement = gate_scan[time]
        transverse = math.hypot(measurement["x_diff"], measurement["y_diff"])
        assert math.isclose(transverse, expected, abs_tol=1e-7)
        print(f"Gate at {time:.3f} us: transverse contrast {transverse:.6f}")

    readout = figure_data(archive, "SI_fig6_SSRO.pkl")
    gate_index = np.flatnonzero(readout["time_arr"] == 98).item()
    np.testing.assert_allclose(
        [readout["fid0_arr"][gate_index], readout["fid1_arr"][gate_index]],
        [0.884275, 0.9654583333], atol=1e-8,
    )


def toggling_primitive(time, spacing):
    phase = np.remainder(time, 2 * spacing)
    return np.minimum(phase, 2 * spacing - phase)


def verify_echo_bound():
    rng = np.random.default_rng(64011)
    spacing = 1.0  # microseconds between ideal memory inversions
    omega = 2 * np.pi * 24.4e-3  # radians per microsecond
    phases = []
    jumps = []
    selected = []
    for _ in range(2000):
        stop = rng.uniform(0.0, 98.0)  # the bound allows a variable readout duration
        flip_count = rng.poisson(stop / 98)
        endpoints = np.r_[0.0, np.sort(rng.uniform(0.0, stop, flip_count)), stop]
        occupations = (np.arange(flip_count + 1) + rng.integers(0, 2)) % 2
        phase = omega * np.dot(occupations, np.diff(toggling_primitive(endpoints, spacing)))
        assert abs(phase) <= omega * spacing * (1 + flip_count) + 1e-12
        phases.append(phase)
        jumps.append(flip_count)
        # Let a hypothetical projection depend on the optical path's flip count.
        selected.append(rng.random() < min(0.1 + flip_count * 0.1, 1.0))

    error_ceiling = (omega * spacing) ** 2 * np.mean((1 + np.array(jumps)) ** 2) / 2
    survival = np.logical_not(selected)
    measured_real = np.mean(survival * np.cos(phases))
    assert survival.mean() - error_ceiling <= measured_real <= survival.mean()
    mean_flip_cap = 1.0
    second_moment_cap = mean_flip_cap**2 + 3 * mean_flip_cap + 1
    poisson_cap = (omega * spacing) ** 2 * second_moment_cap / 2
    assert math.isclose(poisson_cap, 0.05875968, abs_tol=1e-7)
    print(f"Example echo error ceiling at 1 us and one mean-rate cap: {poisson_cap:.4%}")

    memory_coupling = 24.4
    second_coupling = 20.6
    spacing_gain = memory_coupling / (memory_coupling - second_coupling)
    assert math.isclose(spacing_gain, 6.4210526316)
    print(f"Illustrative two-spin encoded pulse-spacing gain: {spacing_gain:.4f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", nargs="?", type=Path)
    args = parser.parse_args()
    if args.archive is None:
        with urlopen(SOURCE_ARCHIVE, timeout=30) as response:
            data = response.read()
    else:
        data = args.archive.read_bytes()
    with ZipFile(io.BytesIO(data)) as archive:
        verify_archive(archive)
    verify_echo_bound()


if __name__ == "__main__":
    main()
