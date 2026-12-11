"""Check the Steane meter factorization and archived fluorescence channel bounds."""

import argparse
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile

import numpy as np
from numpy.testing import assert_allclose


ARCHIVE_HASH = "8ac6a2b35cc4c87da2c846a7e09311a35ae4ea331005f70ba532ba0cb51635ef"
PAULIS = (
    np.eye(2),
    np.array([[0, 1], [1, 0]]),
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)
STABILIZERS = ((1, 3, 5, 7), (4, 5, 6, 7), (2, 3, 6, 7))
DECODE_GATES = (
    (3, 1), (5, 1), (7, 1),
    (5, 4), (6, 4), (7, 4),
    (3, 2), (6, 2), (7, 2),
    (3, 6), (5, 6),
)
SYNDROME_WIRES = (1, 4, 2)
GAUGE_WIRES = (3, 5, 7)
LOGICAL_WIRE = 6


def bit(string, wire):
    return (string >> (wire - 1)) & 1


def parity(string, wires):
    return sum(bit(string, wire) for wire in wires) % 2


def readout_decoder(string):
    for source, target in DECODE_GATES:
        string ^= bit(string, source) << (target - 1)
    return string


def check_separated_meter():
    def mask(wires):
        return sum(1 << (wire - 1) for wire in wires)

    code = [0]
    for row in STABILIZERS:
        code = code + [vector ^ mask(row) for vector in code]
    assert len(set(code)) == 8
    assert len({readout_decoder(y) for y in range(128)}) == 128
    for error in range(128):
        syndrome = tuple(parity(error, row) for row in STABILIZERS)
        parity_shift = parity(error, (3, 5, 6))
        for source in (0, 1):
            for meter in (0, 1):
                gauges = set()
                for source_word in code:
                    for meter_word in code:
                        received = (
                            source_word
                            ^ (127 * source)
                            ^ meter_word
                            ^ (127 * meter)
                            ^ error
                        )
                        decoded = readout_decoder(received)
                        assert tuple(bit(decoded, wire) for wire in SYNDROME_WIRES) == syndrome
                        assert bit(decoded, LOGICAL_WIRE) == source ^ meter ^ parity_shift
                        gauges.add(tuple(bit(decoded, wire) for wire in GAUGE_WIRES))
                assert len(gauges) == 8

    # After the syndrome and gauge readout, this is the remaining logical block.
    # X-basis readout returns a known phase in either branch, even for a mixed meter.
    rng = np.random.default_rng(3937)
    for _ in range(48):
        raw = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
        meter = raw @ raw.conj().T
        meter /= np.trace(meter)
        for sign in (1, -1):
            vector = np.array([1, sign]) / np.sqrt(2)
            projector = np.outer(vector, vector.conj())
            probability = np.trace(projector @ meter)
            observed = np.array(
                [
                    [
                        np.trace(projector @ PAULIS[i] @ meter @ PAULIS[j])
                        for j in range(2)
                    ]
                    for i in range(2)
                ]
            )
            assert_allclose(
                observed, probability * np.array([[1, sign], [sign, 1]]), atol=1e-14
            )
        z = np.trace(PAULIS[3] @ meter).real
        assert 2 * abs(meter[0, 1]) <= np.sqrt(1 - z**2) + 1e-14
        for outcome in (0, 1):
            projector = np.diag([1 - outcome, outcome])
            cross = np.trace(projector @ meter @ PAULIS[1])
            assert_allclose(abs(cross), abs(meter[0, 1]), atol=1e-14)


def parse_chi(text):
    return [
        np.array(
            [
                [complex(entry.strip()) for entry in row.split(",") if entry.strip()]
                for row in block.splitlines()
            ]
        )
        for block in text.strip().split("\n\n")[1:]
    ]


def load_source(path):
    assert sha256(path.read_bytes()).hexdigest() == ARCHIVE_HASH
    with ZipFile(path) as archive:
        mean, = parse_chi(archive.read("csv_data/fig2_mean_chi.txt").decode())
        single_ions = parse_chi(archive.read("csv_data/figa8_individual_chis.txt").decode())
        data = archive.read("csv_data/fig4_steane_code_steane_ec.txt").decode()
    return mean, single_ions, data


def choi(chi):
    pauli_choi = np.column_stack([pauli.T.ravel() / np.sqrt(2) for pauli in PAULIS])
    return pauli_choi @ chi @ pauli_choi.conj().T


def selection_ceilings(chi):
    matrix = choi(chi)
    trace = np.trace(matrix).real
    off_diagonal = matrix[:2, 2:]
    singular = np.linalg.svd(off_diagonal, compute_uv=False)
    transpose = matrix.reshape(2, 2, 2, 2).transpose(2, 1, 0, 3).reshape(4, 4)
    return 1 - 2 * singular.sum() / trace, 1 + 2 * np.linalg.eigvalsh(transpose)[0] / trace


def check_saturation(chi, bound):
    matrix = choi(chi)
    block = matrix[:2, 2:]
    u, s, vh = np.linalg.svd(block)
    residual_left = (u * s) @ u.conj().T
    residual_right = (vh.conj().T * s) @ vh
    residual = np.block([[residual_left, block], [block.conj().T, residual_right]])
    projected = matrix - residual
    assert_allclose(projected[:2, 2:], 0)
    assert_allclose(np.trace(projected[:2, :2]), bound / 2)
    assert_allclose(np.trace(projected[2:, 2:]), bound / 2)
    assert np.linalg.eigvalsh(projected)[0] >= 0
    assert np.linalg.eigvalsh(residual)[0] >= -1e-14


def evaluate_logical_readout(data):
    reported = {}
    for line in data.splitlines():
        if line.startswith(("0, ", "+, ")):
            state, rounds, fidelity, _ = line.split(",", 3)
            reported[state, int(rounds)] = float(fidelity)
    for rounds in (1, 2, 3):
        x = 2 * reported["+", rounds] - 1
        z = 2 * reported["0", rounds] - 1
        # A channel that discards its input reproduces these two observables.
        norm = np.hypot(x, z)
        assert norm < 1
        print(f"full rounds={rounds}, fixed-output counterexample Bloch norm={norm:.6f}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("steane_csv_zip", type=Path)
    mean, single_ions, data = load_source(parser.parse_args().steane_csv_zip)
    check_separated_meter()
    print("11 CNOTs verified for all 128 errors and all 256 source-meter pairs per error")
    print("48 mixed meters verified for delayed X readout")
    fixed, any_rank_one = selection_ceilings(mean)
    check_saturation(mean, fixed)
    print(f"averaged physical ion Z selection upper={fixed:.8f}, arbitrary sharp upper={any_rank_one:.8f}")
    fixed_per_ion = np.array([selection_ceilings(matrix)[0] for matrix in single_ions])
    print(f"seven per-ion Z-selection ceilings range={fixed_per_ion.min():.8f}..{fixed_per_ion.max():.8f}")
    evaluate_logical_readout(data)


if __name__ == "__main__":
    main()
