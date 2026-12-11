"""Decompose counts from mechanically tagged qubit errors in the published archive."""

import argparse
import io
import pickle
import pickletools
import zipfile
from contextlib import ExitStack
from pathlib import Path

import numpy as np
import requests


ZENODO_URL = "https://zenodo.org/api/records/11034817/files/Zenodo.zip/content"
ZENODO_SIZE = 3112174133
PHASE_COUNTS = "Zenodo/Fig3aceFig5Fig7FigS11/data/statistics_wrapped_period"


class ArchiveRanges(io.RawIOBase):
    """Read a few members of the 3.1 GB public archive by bounded HTTP ranges."""

    def __init__(self, session):
        self.session = session
        self.position = 0

    def seekable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, amount, origin=io.SEEK_SET):
        start = {io.SEEK_SET: 0, io.SEEK_CUR: self.position, io.SEEK_END: ZENODO_SIZE}[origin]
        self.position = start + amount
        if self.position < 0:
            raise OSError("Invalid archive offset")
        return self.position

    def read(self, count=-1):
        if count == 0 or self.position >= ZENODO_SIZE:
            return b""
        stop = ZENODO_SIZE if count < 0 else min(ZENODO_SIZE, self.position + count)
        if stop - self.position > 32 * 1024**2:
            raise ValueError("Requested archive range is too large for this verifier")
        span = f"{self.position}-{stop - 1}"
        with self.session.get(ZENODO_URL, headers={"Range": f"bytes={span}"},
                              stream=True, timeout=30) as response:
            expected = f"bytes {span}/{ZENODO_SIZE}"
            if response.status_code != 206 or response.headers.get("Content-Range") != expected:
                raise OSError(f"Zenodo did not return archive range {span}")
            data = response.content
        if len(data) != stop - self.position:
            raise OSError("Truncated archive range")
        self.position = stop
        return data


def phase_counts(archive):
    member = archive.getinfo(PHASE_COUNTS)
    if member.file_size != 9560:
        raise ValueError("Unexpected phase-count table size")
    payload = archive.read(member)
    # The authors stored this table as nested lists of plain integers. Refuse
    # object construction, references to globals and every executable opcode.
    allowed = {"PROTO", "FRAME", "EMPTY_LIST", "MEMOIZE", "MARK", "BININT1",
               "BININT2", "BININT", "APPEND", "APPENDS", "STOP"}
    if any(op.name not in allowed for op, _, _ in pickletools.genops(payload)):
        raise ValueError("Unexpected serialization of the phase counts")
    counts = np.asarray(pickle.loads(payload))
    if counts.shape != (714, 4) or counts.dtype.kind not in "iu" or np.any(counts < 0):
        raise ValueError("Expected 714 rows of four nonnegative integer joint counts")
    return counts


def within_phase_expectation(counts):
    total = counts.sum(axis=1, dtype=float)
    if np.any(total <= 0):
        raise ValueError("Missing data in one or more phase groups")
    first = counts[:, 2] + counts[:, 3]
    second = counts[:, 1] + counts[:, 3]
    return np.sum(first * second / total)


def report(counts):
    n = int(counts.sum())
    pairs = int(counts[:, 3].sum())
    pooled_independence = within_phase_expectation(counts.sum(axis=0, keepdims=True))
    print(f"{n:,} snapshots and {pairs:,} joint excitations.")
    print(f"Expected joint counts without matching vibration phase: {pooled_independence:,.2f}")
    print("Bin width (ms)  matched-independent  phase mixing  within-bin excess")
    for width in (1, 3, 5, 10, 25, 50):
        grouped = np.add.reduceat(counts, np.arange(0, len(counts), width), axis=0)
        expected = within_phase_expectation(grouped)
        print(f"{width:>12}  {expected:>19,.2f}  {expected-pooled_independence:>12,.2f}"
              f"  {pairs-expected:>17,.2f}")

    phase_independence = within_phase_expectation(counts)
    residual = (pairs - phase_independence) / n
    explained_share = (phase_independence - pooled_independence) / (pairs - pooled_independence)
    print(f"Phase mixing share of pooled excess {explained_share:.4%}.")
    print(f"Residual covariance {residual:.9f} per snapshot.")
    print(f"Minimum geometric-mean unresolved RMS probability spread {np.sqrt(residual):.5%}.")
    print(f"Minimum geometric-mean sub-bin timing slope {2 * np.sqrt(residual) / 0.001:.2f} /s"
          f" (arbitrary sub-bin times), {np.sqrt(12 * residual) / 0.001:.2f} /s (uniform).")

    pooled = counts.sum(axis=0).reshape((2, 2)) / n
    independent = np.outer(pooled.sum(axis=1), pooled.sum(axis=0))
    positive = pooled > 0
    raw_mi = np.sum(pooled[positive] * np.log2(pooled[positive] / independent[positive]))
    print(f"Pooled plug-in mutual information {raw_mi:.8f} bits.")
    assert explained_share > 0.8 and residual > 0


def check_decomposition():
    rng = np.random.default_rng(12697600)
    for _ in range(500):
        probability = rng.dirichlet(np.ones(4), size=8)
        weight = rng.dirichlet(np.ones(8))
        first = probability[:, 2] + probability[:, 3]
        second = probability[:, 1] + probability[:, 3]
        between = weight @ (first * second) - (weight @ first) * (weight @ second)
        within = weight @ (probability[:, 3] - first * second)
        pooled_covariance = weight @ probability[:, 3] - (weight @ first) * (weight @ second)
        np.testing.assert_allclose(pooled_covariance, between + within, atol=1e-12)

        # Structure within a bin can also be tested on continuous times.
        times = rng.uniform(0, 0.001, size=40)
        slope = rng.uniform(0, 500, size=2)
        variation = times[:, None] * slope[None, :]
        covariance = np.cov(variation.T, bias=True)[0, 1]
        assert covariance <= slope.prod() * 0.001**2 / 4 + 1e-12
    print("Verified the decomposition and sub-bin bound on 500 synthetic calibrations.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", type=Path, nargs="?", help="Optional local copy of the original Zenodo ZIP")
    arguments = parser.parse_args()
    with ExitStack() as stack:
        if arguments.archive is None:
            session = stack.enter_context(requests.Session())
            source = ArchiveRanges(session)
        else:
            source = arguments.archive
        archive = stack.enter_context(zipfile.ZipFile(source))
        counts = phase_counts(archive)
    report(counts)
    check_decomposition()
