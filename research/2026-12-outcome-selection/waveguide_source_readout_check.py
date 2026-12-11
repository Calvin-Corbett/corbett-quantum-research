"""Fit published waveguide spectra and check time-resolved source records."""

import argparse
from hashlib import md5
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from scipy.integrate import quad, quad_vec
from scipy.linalg import expm
from scipy.optimize import least_squares

ARCHIVE_MD5 = "af6b93e40c522f0c17f044f943860bbf"
FIGURE_FOLDER = "all_data/Fig 1/"
IDENTITY = np.eye(2)
PAULI_X = np.array([[0, 1], [1, 0]])
PAULI_Y = np.array([[0, -1j], [1j, 0]])
PAULI_Z = np.diag([1, -1])


def spectrum_blocks(archive, prefix):
    file, = [
        name for name in archive.namelist()
        if name.startswith(f"{FIGURE_FOLDER}{prefix}") and name.endswith(".txt")
    ]
    blocks = []
    for line in archive.read(file).decode("utf-8").splitlines():
        line = line.strip()
        if line.startswith("%"):
            blocks.append([])
        elif line:
            blocks[-1].append(np.fromstring(line, sep="\t"))
    return [np.asarray(block) for block in blocks]


def fit_spectra(archive):
    _, background_f, bg_i, bg_q = spectrum_blocks(archive, "vna_trans_base")
    for qubit in ("Q1", "Q2"):
        powers, f, i, q = spectrum_blocks(archive, qubit)
        np.testing.assert_allclose(f, background_f)
        np.testing.assert_allclose(powers[0, :5], [-60, -57, -54, -51, -48])

        detuning = f[0] * 1000 - 6129
        normalized = ((i + 1j * q) / (bg_i[0] + 1j * bg_q[0]))[:5].mean(axis=0)
        fits = []
        for width in (12, 17, 24):
            valid = np.abs(detuning) <= width
            frequency = detuning[valid]
            measured = normalized[valid]

            def residual(parameters):
                center, radiative, coherence, gain_i, gain_q, slope_i, slope_q = parameters
                gain = gain_i + 1j * gain_q + (slope_i + 1j * slope_q) * frequency / width
                predicted = gain * (
                    1 - radiative / (2 * (coherence + 1j * (frequency - center)))
                )
                delta = predicted - measured
                return np.r_[delta.real, delta.imag]

            fit = least_squares(
                residual, [0, 4.4, 4.0, 1, 0, 0, 0],
                bounds=([-8, 0, 0, 0.8, -0.3, -0.3, -0.3],
                        [8, 10, 10, 1.3, 0.3, 0.3, 0.3]),
            )
            assert fit.success
            center, radiative, coherence = fit.x[:3]
            if width == 17:
                fits.append((radiative, coherence))
            rms = np.sqrt(np.mean(residual(fit.x)**2))
            print(f"{qubit}, +/-{width} MHz: center {6129+center:.4f} MHz, "
                  f"radiative {radiative:.4f}, coherence {coherence:.4f}, RMS {rms:.5f}")
        yield fits[0]


def report_record_predictions(radiative_mhz, coherence_mhz, label):
    # Equal-rate quarter-wave benchmark. Units of time are inverse
    # population decay rate; exchange is J = radiative rate / 2.
    gamma_mhz = np.mean(radiative_mhz)
    relative_dephasing = np.sum(coherence_mhz - radiative_mhz / 2) / gamma_mhz
    drift = np.array([[-relative_dephasing, -1], [1, 0]])

    def bloch(time):
        return expm(time * drift)[:, 1]

    def weighted(function):
        return quad(lambda t: np.exp(-t) * function(bloch(t)), 0, 30, epsabs=1e-8)[0]

    ports = (1 + abs(weighted(lambda r: r[0]))) / 2
    timed_ports = (1 + weighted(lambda r: abs(r[0]))) / 2
    mixed_ports = (1 + weighted(np.linalg.norm)) / 2
    np.testing.assert_allclose(ports, 0.5 + 0.5 / (2 + relative_dephasing), atol=2e-12)

    # Same averaged phase generator can represent actual sharp projections
    # at the stated rate, if outcomes are ignored.
    projection_fraction = relative_dephasing / (1 + relative_dephasing)
    print(f"{label}: lifetime {1000/(2*np.pi*gamma_mhz):.2f} ns, "
          f"coherence loss / radiative rate {relative_dephasing:.5f}")
    print(f"  Correct site guess with port / port+time / coherent port mixer: "
          f"{ports:.5f} / {timed_ports:.5f} / {mixed_ports:.5f}")
    print(f"  Hypothetical unobserved projection before emission: {projection_fraction:.5f}; "
          f"Bell-overlap ceiling {1-projection_fraction/2:.5f}")


def check_readout_bounds():
    rng = np.random.default_rng(574)
    for _ in range(40):
        output = rng.normal(size=(3, 2)) + 1j * rng.normal(size=(3, 2))
        gram = output.conj().T @ output
        h = np.linalg.eigvalsh(gram)[0]
        receiver = np.sqrt(h) * np.linalg.pinv(output)
        recovered = receiver @ output
        np.testing.assert_allclose(recovered, np.sqrt(h) * IDENTITY, atol=2e-13)
        np.testing.assert_allclose(np.linalg.norm(receiver, ord=2), 1, atol=2e-13)
    print("40 balanced error-free output filters verified.")

    for overlap in (0, 0.1, 0.5, 0.9, 0.99):
        low, high = 1 - overlap, 1 + overlap
        density = lambda t: min(low * np.exp(-low*t), high * np.exp(-high*t))
        if overlap:
            crossing = np.log(high / low) / (high - low)
            exact = -np.expm1(-low * crossing) + np.exp(-high * crossing)
            numeric = quad(density, 0, crossing)[0] + quad(density, crossing, np.inf)[0]
        else:
            exact = 1
            numeric = quad(density, 0, np.inf)[0]
        np.testing.assert_allclose(numeric, exact, atol=2e-10)
        # Full interval sum gives identity even when every small time bin
        # pays a penalty for nonorthogonal site waveforms.
        decay = IDENTITY + overlap * PAULI_X
        integrated = quad_vec(lambda t: decay @ expm(-t * decay), 0, np.inf)[0]
        np.testing.assert_allclose(integrated, IDENTITY, atol=2e-11)
        print(f"Matched instantaneous success at |cos(kd)|={overlap:.2f}: {exact:.6f}")

    for overlap in (0.5, 0.9):
        rates = np.array([1 - overlap, 1 + overlap])
        times = np.array([0.0, 0.7, 1.4, 2.1, np.inf])
        probabilities = np.exp(-times[:, None] * rates)
        by_bin = -np.diff(probabilities, axis=0)
        accepted = by_bin.min(axis=1)
        for i, rate in enumerate(accepted):
            matrix = quad_vec(
                lambda t: np.diag(rates * np.exp(-rates * t)), times[i], times[i + 1]
            )[0]
            np.testing.assert_allclose(matrix, np.diag(by_bin[i]), atol=1e-11)
            assert np.linalg.eigvalsh(matrix - rate * IDENTITY)[0] >= -1e-10
        assert accepted.sum() <= 1 + 1e-12
        print(f"  At overlap {overlap:.1f}, four coherent time bins accept {accepted.sum():.6f}")


def check_noise_equivalence():
    rng = np.random.default_rng(733)
    for _ in range(24):
        vector = rng.normal(size=2) + 1j * rng.normal(size=2)
        vector /= np.linalg.norm(vector)
        state = np.outer(vector, vector.conj())
        rate = rng.uniform(0.1, 3)
        recycled = PAULI_Z @ state @ PAULI_Z
        coin_flips = rate * (recycled - state) / 2
        sharp_projections = rate * (np.diag(np.diag(state)) - state)
        np.testing.assert_allclose(coin_flips, sharp_projections, atol=1e-14)

    for time in (0.02, 0.1, 0.3, 0.6, 1, 3):
        for exchange in (0.25, 0.5, 1.0):
            for rate in (0.25, 1, 2):
                drift = np.array([[-rate, -2 * exchange], [2 * exchange, 0]])
                vector = expm(time * drift)[:, 1]
                assert np.linalg.norm(vector) < 1
    print("24 noise-generator identities and 54 full-rank conditional fields verified.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zipfile", type=Path, help="Redchenko et al. all_data.zip")
    args = parser.parse_args()
    if md5(args.zipfile.read_bytes()).hexdigest() != ARCHIVE_MD5:
        raise ValueError("Archive checksum mismatched")
    check_readout_bounds()
    check_noise_equivalence()
    with ZipFile(args.zipfile) as archive:
        rates = np.array(list(fit_spectra(archive)))
    report_record_predictions(rates[:, 0], rates[:, 1], "Archive refit")
    report_record_predictions(np.array([4.4, 4.4]), np.array([3.9, 4.3]),
                              "Published rates")
    average = np.mean(rates[:, 0])
    report_record_predictions(np.full(2, average), np.full(2, average / 2),
                              "No-phase-noise reference")


if __name__ == "__main__":
    main()
