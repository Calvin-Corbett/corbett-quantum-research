"""Read selected prefixes of the randomized SNSPD pulse archive by HTTP range."""

from concurrent.futures import ThreadPoolExecutor
import argparse
import hashlib
import io
from pathlib import Path
import re
from time import sleep
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import zipfile

import numpy as np


ARCHIVE_SIZES = [5271872797, 5271874313, 5272383216, 5269729307, 5279405911,
                 5271608720, 5268407417, 5272263899, 5274193925, 5270498407]
RECORD = 10600595
SAMPLES_PER_TRACE = 30_000
TRACES_IN_MEMBER = 1000
TRACES_PER_PREFIX = 96
POWER_SETTINGS = (0.5, 1.0, 2.0, 5.0)


class RemoteZipFile(io.RawIOBase):
    def __init__(self, number):
        self.url = f"https://zenodo.org/records/{RECORD}/files/data{number:02}.zip?download=1"
        self.size = ARCHIVE_SIZES[number - 1]
        self.position = 0
        self.cached_at = self.size
        self.cached = b""

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.position

    def seek(self, distance, whence=io.SEEK_SET):
        base = {io.SEEK_SET: 0, io.SEEK_CUR: self.position, io.SEEK_END: self.size}[whence]
        self.position = base + distance
        if self.position < 0:
            raise ValueError("Negative ZIP offset")
        return self.position

    def read(self, size=-1):
        start = self.position
        end = self.size if size < 0 else min(self.size, start + size)
        if start >= end:
            return b""
        if start < self.cached_at or end > self.cached_at + len(self.cached):
            cache_end = min(self.size, max(end, start + 131_072))
            if cache_end - start > 80_000_000:
                raise ValueError("Requested archive range is too large")
            header = f"bytes={start}-{cache_end - 1}"
            request = Request(self.url, headers={"Range": header, "Accept-Encoding": "identity"})
            for attempt in range(3):
                try:
                    with urlopen(request, timeout=45) as source:
                        expected = f"bytes {start}-{cache_end - 1}/{self.size}"
                        if source.status != 206 or source.headers["Content-Range"] != expected:
                            raise ValueError("Server returned an unexpected archive range")
                        data = source.read(cache_end - start + 1)
                    break
                except (HTTPError, URLError, TimeoutError) as error:
                    if attempt == 2 or isinstance(error, HTTPError) and error.code not in (429, 500, 502, 503, 504):
                        raise
                    sleep(2 * (attempt + 1))
            if len(data) != cache_end - start:
                raise ValueError("Incomplete archive range")
            self.cached = data
            self.cached_at = start
        self.position = end
        return self.cached[start - self.cached_at:end - self.cached_at]


def zip_catalog(number):
    with RemoteZipFile(number) as source, zipfile.ZipFile(source) as archive:
        return {member.filename: (member.file_size, member.CRC) for member in archive.infolist()
                if not member.is_dir()}


def members_and_settings():
    with ThreadPoolExecutor(max_workers=5) as executor:
        catalogs = list(executor.map(zip_catalog, range(1, len(ARCHIVE_SIZES) + 1)))
    membership = {}
    for number, catalog in enumerate(catalogs, start=1):
        for name, metadata in catalog.items():
            match = re.fullmatch(r"TracesNr(\d+)\.npy", name.rsplit("/", 1)[-1], re.IGNORECASE)
            if match:
                membership[int(match.group(1))] = (number, name, *metadata)

    with RemoteZipFile(1) as source, zipfile.ZipFile(source) as archive:
        settings = {}
        for name in archive.namelist():
            short_name = name.rsplit("/", 1)[-1].lower()
            if short_name in ("db.npy", "db_shuffled.npy"):
                settings[short_name] = np.load(io.BytesIO(archive.read(name)), allow_pickle=False)
    assert len(membership) == len(settings["db_shuffled.npy"]) == 1100
    return membership, settings["db.npy"], settings["db_shuffled.npy"]


def trace_prefix(member, trace_count):
    number, name, length, crc = member
    with RemoteZipFile(number) as source, zipfile.ZipFile(source) as archive:
        info = archive.getinfo(name)
        if (info.file_size, info.CRC) != (length, crc):
            raise ValueError("ZIP member metadata changed")
        with archive.open(info) as stream:
            version = np.lib.format.read_magic(stream)
            readers = {(1, 0): np.lib.format.read_array_header_1_0,
                       (2, 0): np.lib.format.read_array_header_2_0}
            shape, fortran_order, dtype = readers[version](stream)
            if shape != (TRACES_IN_MEMBER * SAMPLES_PER_TRACE,) or fortran_order or dtype.kind not in "iu":
                raise ValueError("Unexpected waveform array layout")
            count = trace_count * SAMPLES_PER_TRACE
            prefix = stream.read(count * dtype.itemsize)
    if len(prefix) != count * dtype.itemsize:
        raise ValueError("Truncated NPY prefix")
    traces = np.frombuffer(prefix, dtype=dtype).reshape(trace_count, SAMPLES_PER_TRACE)
    return traces, hashlib.sha256(prefix).hexdigest()


def select_blocks(attenuations, shuffled):
    choices = []
    expected_powers = np.arange(0.5, 5.5, 0.5)
    assert len(attenuations) == len(expected_powers) + 1
    # Balance acquisition period across settings. Within each period take
    # the block nearest its center, using the archive's randomized settings.
    for interval in range(len(shuffled) // 100):
        center = 100 * interval + 49.5
        for power in POWER_SETTINGS:
            target = attenuations[np.nonzero(expected_powers == power)[0][0]]
            in_period = np.flatnonzero(shuffled[interval * 100:(interval + 1) * 100] == target)
            assert len(in_period) > 0
            indexes = in_period + 100 * interval
            best = indexes[np.argmin(abs(indexes - center))]
            choices.append((interval, power, int(best)))
    return choices


def download_sample(destination):
    destination.mkdir(parents=True, exist_ok=True)
    catalog, attenuations, shuffled = members_and_settings()
    chosen = select_blocks(attenuations, shuffled)

    def save(choice):
        interval, power, block = choice
        target = destination / f"pulse-block-{block:04d}.npz"
        if target.exists():
            with np.load(target, allow_pickle=False) as saved:
                assert int(saved["interval"]) == interval
                assert float(saved["power"]) == power
                return block, power, str(saved["sha256"])
        traces, digest = trace_prefix(catalog[block], TRACES_PER_PREFIX)
        # Preserve the leading edge plus the late-region maximum used in
        # the authors' pulse picker rejection. Physical voltages increase
        # when the stored ADC value decreases.
        early = -traces[:, 1000:6000]
        late = -traces[:, 6000:20000].min(axis=1)
        pending = target.with_suffix(".npz.tmp")
        with pending.open("wb") as output:
            np.savez_compressed(output, interval=interval, power=power, block=block,
                                sha256=digest, wave=early, late_peak=late)
        pending.replace(target)
        return block, power, digest

    with ThreadPoolExecutor(max_workers=4) as executor:
        for block, power, digest in executor.map(save, chosen):
            print(f"block {block:04d} at {power:g} mean photons, prefix SHA-256 {digest}", flush=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache_directory", type=Path)
    arguments = parser.parse_args()
    download_sample(arguments.cache_directory)


if __name__ == "__main__":
    main()
