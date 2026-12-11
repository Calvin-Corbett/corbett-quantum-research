"""Check whether fractional heating can give a partition-independent switch rate."""

from argparse import ArgumentParser
from hashlib import md5
from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import re

import numpy as np
from scipy.constants import elementary_charge, hbar, k
from scipy.integrate import quad
from scipy.io import loadmat
from scipy.optimize import brentq, minimize
from scipy.special import gamma, gammaincc, xlogy

ROOT = "Publicly Available Data"
ARCHIVE_HASH = "db79da385e90ae2fd7065dc8400be456"
ABSORBED_FLUX = 1e-15 / 1.28e-19 * 0.023 * (0.56 / 2.06) * 0.95
CURRENT_RAMP = 8e-6 * 11.234
CURRENT_STEP = 0.0236 * 1.7e-6
CAPACITANCE = 9e-15
RESISTANCE = 50
BARRIER_K = 7.0


def read_mat(archive, path):
    return loadmat(BytesIO(archive.read(f"{ROOT}/{path}")), squeeze_me=True, struct_as_record=False)


def report_flux_curve(archive):
    prefix = f"{ROOT}/Fig1/Fig1E_SwitchingRate_vs_LaserPower/Ib=0p94Is/"
    records = sorted(
        name for name in archive.namelist()
        if re.fullmatch(re.escape(prefix) + r"K\d+SwitchTimes\.mat", name)
    )
    power = np.array([
        0, 0, 0, 0, 0, 0, 0, 0.6, 1.5, 4, 5, 14, 24, 33, 46, 54, 63, 71, 81, 90, 100,
        110, 119, 128, 139, 148, 158, 168, 178, 201, 223, 245, 268, 293, 318, 343, 370,
        399, 453, 515, 578, 645, 712, 787, 860, 938,
    ]) / 100
    assert len(records) == len(power)
    counts = []
    for name in records:
        times = loadmat(BytesIO(archive.read(name)))["SwitchEventsTimes"].ravel()
        counts.append(np.count_nonzero((times >= 0) & (times < 240)))
    observed = np.asarray(counts)

    def fit_exponent(fixed):
        def neg_log_likelihood(parameters):
            dark, signal = np.exp(parameters[:2])
            exponent = parameters[2] if fixed is None else fixed
            mean = dark + signal * power**exponent
            return np.sum(mean - xlogy(observed, mean))

        initial = np.log([4, 400])
        if fixed is None:
            initial = np.r_[initial, 1.0]
        result = minimize(
            neg_log_likelihood, initial, method="Nelder-Mead", options={"maxiter": 2000}
        )
        if not result.success:
            raise RuntimeError(result.message)
        return result

    fit, linear, quadratic = [fit_exponent(choice) for choice in (None, 1, 2)]
    print(f"Figure 1e: {len(records)} records, {observed.sum()} clicks.")
    print(f"Free flux exponent: {fit.x[2]:.5f}.")
    print(f"Deviance penalty for linear and quadratic flux: {2*(linear.fun-fit.fun):.2f}, "
          f"{2*(quadratic.fun-fit.fun):.2f}.")


def barrier_kelvin(bias_fraction, critical):
    return hbar * critical / (elementary_charge * k) * (
        np.sqrt(1 - bias_fraction**2) - bias_fraction * np.arccos(bias_fraction)
    )


def attempt_rate(barrier, critical):
    bias = brentq(lambda ratio: barrier_kelvin(ratio, critical) - barrier, 0, 1)
    plasma = np.sqrt(2 * elementary_charge * critical / (hbar * CAPACITANCE)) * (1 - bias**2)**0.25
    quality = plasma * RESISTANCE * CAPACITANCE
    return plasma / (2 * np.pi) * (np.sqrt(1 + 1 / (4 * quality**2)) - 1 / (2 * quality))


def switching_rate(histogram):
    at_risk = np.cumsum(histogram[::-1])[::-1]
    with np.errstate(divide="ignore", invalid="ignore"):
        return CURRENT_RAMP / CURRENT_STEP * np.log(at_risk[:-1] / at_risk[1:])


def measure_barrier_curve(archive):
    path = "Fig3/Fig3E_QuEff_Vg_DeltaU_Run06/K734toK799Stats.mat"
    dark, light = read_mat(archive, path)["JJStats"][9, :]
    critical = float(dark.AvgIc)
    edges = CURRENT_STEP * np.arange(int(4e-6 / CURRENT_STEP) + 1)
    midpoints = 0.5 * (edges[:-2] + edges[1:-1])
    usable = midpoints < critical
    indices = np.flatnonzero(usable)[::-1]
    barrier = barrier_kelvin(midpoints[indices] / critical, critical)
    dark_hist = np.histogram(dark.Ic, edges)[0]
    light_hist = np.histogram(light.Ic, edges)[0]
    assert dark_hist.sum() == len(dark.Ic) and light_hist.sum() == len(light.Ic)
    return barrier, critical, dark_hist, light_hist, indices


def report_fractional_predictions(archive):
    barrier, critical, dark, light, indices = measure_barrier_curve(archive)
    cases = [(1.0, 1.0), (0.5, 2.0), (0.5, 3.0), (1/3, 2.0), (1/3, 3.0)]
    shifted = np.array([BARRIER_K / w**(1/p) for w, p in cases])
    rate_ratio = attempt_rate(BARRIER_K, critical) / np.array(
        [attempt_rate(value, critical) for value in shifted]
    )
    arm_count = np.array([1 / w for w, p in cases])
    time_scale = np.array([w**(-(4 - p) / p) for w, p in cases])

    def probabilities(dark_counts, light_counts, flux):
        dark_rate = switching_rate(dark_counts)[indices]
        light_rate = switching_rate(light_counts)[indices]
        efficiency = np.interp(shifted, barrier, (light_rate - dark_rate) / flux)
        if np.any(efficiency >= 1):
            raise ValueError("Optical-efficiency normalization is out of range")
        # Negative estimates near zero come from dark-subtraction noise.
        hazard = -np.log1p(-np.maximum(0, efficiency)) * rate_ratio
        return efficiency, -np.expm1(-arm_count * hazard), -np.expm1(-arm_count * hazard * time_scale)

    response, fixed_duration, cooling = probabilities(dark, light, ABSORBED_FLUX)
    print(f"Figure 3e: {dark.sum()} dark and {light.sum()} illuminated current ramps.")
    print(f"Estimated absorbed-photon flux: {ABSORBED_FLUX:.4f}/s.")
    print("Arms, heat exponent, shifted barrier (K), shifted efficiency, fixed duration, cooling:")
    for (w, p), b, eta, fixed, cold in zip(cases, shifted, response, fixed_duration, cooling):
        label = "either" if w == 1 else f"{p:.0f}"
        print(f"  {round(1/w)}  {label}  {b:.4f}  {eta:.5f}  {fixed:.5f}  {cold:.5f}")

    rng = np.random.default_rng(73121)
    replicates = np.array([
        probabilities(
            rng.multinomial(dark.sum(), dark / dark.sum()),
            rng.multinomial(light.sum(), light / light.sum()),
            ABSORBED_FLUX,
        )[2]
        for _ in range(2000)
    ])
    print("Ramp-only percentile intervals for cold-cooling predictions:")
    for interval in np.quantile(replicates, [0.025, 0.975], axis=0).T:
        print(f"  {interval[0]:.5f} to {interval[1]:.5f}")
    print("Cold-cooling predictions at 90% and 110% assumed flux:")
    for scale in (0.9, 1.1):
        print(np.round(probabilities(dark, light, scale * ABSORBED_FLUX)[2], 5))
    assert cooling[-1] < cooling[0] - 0.20


def verify_cold_similarity():
    rng = np.random.default_rng(541)
    for p in (2.0, 3.0):
        for _ in range(24):
            weight = rng.uniform(0.05, 0.9)
            initial = rng.uniform(1.5, 3.0)
            barrier = rng.uniform(4.0, 14.0)
            deadline = rng.uniform(0.1, 3.0)

            def hazard(temp_initial, barrier_k, stop):
                exponent = 4 - p
                return quad(
                    lambda t: np.exp(-barrier_k * (temp_initial**(-exponent) + exponent*t)**(1/exponent)),
                    0, stop,
                )[0]

            direct = hazard(weight**(1/p) * initial, barrier, deadline)
            scaled = weight**(-(4-p)/p) * hazard(
                initial, barrier / weight**(1/p), deadline * weight**((4-p)/p)
            )
            np.testing.assert_allclose(direct, scaled, atol=1e-12)
            exponent = 4 - p
            peak = weight**(1/p) * initial
            analytic = barrier**(-exponent) * gamma(exponent) * gammaincc(exponent, barrier / peak)
            np.testing.assert_allclose(
                hazard(peak, barrier, np.inf), analytic, rtol=2e-6, atol=2e-10
            )
    print("48 finite-window heat-scaling and complete-pulse integral checks passed.")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("detector_archive", type=Path, help="Huang et al. Zenodo ZIP")
    args = parser.parse_args()
    with args.detector_archive.open("rb") as archive_file:
        if file_digest(archive_file) != ARCHIVE_HASH:
            raise ValueError("ZIP checksum differs from the Zenodo deposit")
    verify_cold_similarity()
    with ZipFile(args.detector_archive) as archive:
        report_flux_curve(archive)
        report_fractional_predictions(archive)


def file_digest(stream):
    digest = md5()
    for block in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(block)
    return digest.hexdigest()


if __name__ == "__main__":
    main()
