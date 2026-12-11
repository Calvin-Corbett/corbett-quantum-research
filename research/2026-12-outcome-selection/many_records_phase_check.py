"""Reproduce the H2 record bounds and the Bao et al. phase-scan check."""
import ast
import hashlib
import io
import json
import math
import re
import urllib.request

import numpy as np
from scipy.io import loadmat
from scipy.optimize import brentq


H2_REPO = 'Quantinuum/quantinuum-hardware-h2-benchmark'
H2_REVISION = 'd422a716977899d7d6603c9efadb44e89e495125'
H2_FILES = (
    (20, '', '67be4df0efdeb9d70bc322d3e1106f1694e2c7ab10d526d1f59eb96735abc76f'),
    (26, '', 'b4fba12ad11e3b1301d503da44090ad4c8004378d8819f22eb70dd421f84d524'),
    (32, '', '4d6741f76830ef711b501c82372d1d3d630f0654e8107b1032bd4001b0af3db4'),
    (32, '_adap', '37808ae6d986d135f52de7e56bd055c34a72030ba816bec393b251789259b07f'),
)
BAO_REPO = 'ZJU-zbao/ghz-60q-data'
BAO_REVISION = '401ccc15a252f076a1aacd252fc876b2a4634330'
BAO_HASHES = {
    'fig1': 'ebf05fc18f88d65b25c19eedac727b961e1d336937ac8a38397a5c4185ef426a',
    'fig2': '01ad450bd00167da532ff47b60acc78d8c86d5e7366106f8ca0c7eea1accdcc5',
    'fig3': 'f3b191d916040f68a592fe28a5c9fd7aa11d1bf082bf96a9b19642343e43cfd4',
}


def read(repo, revision, path, checksum):
    url = f'https://raw.githubusercontent.com/{repo}/{revision}/{path}'
    request = urllib.request.Request(url, headers={'User-Agent': 'Detector-record-audit'})
    with urllib.request.urlopen(request, timeout=30) as response:
        payload = response.read()
    if hashlib.sha256(payload).hexdigest() != checksum:
        raise ValueError(f'SHA-256 mismatch for {path}')
    return payload


def count_h2():
    for n, suffix, checksum in H2_FILES:
        path = f'ghz/data/GHZ_N{n}{suffix}.json'
        data = json.loads(read(H2_REPO, H2_REVISION, path, checksum))
        all_zero = all_one = z_shots = even_signed = parity_shots = 0
        phases = []
        unitary_prefixes = set()
        for key, result in data['results'].items():
            _, label = ast.literal_eval(key)
            words = result['c']
            if len(words) != 50 or any(len(w) != n or set(w)-{'0', '1'} for w in words):
                raise ValueError(f'Unexpected bitstrings in {path}, {key}')
            if label == 'Z':
                all_zero += words.count('0' * n)
                all_one += words.count('1' * n)
                z_shots += len(words)
                continue

            k = int(label.removeprefix('theta'))
            phases.append(k)
            if not suffix:
                circuit = data['qasm'][key]
                angles = re.findall(r'^rz\(([\d.]+)\*pi\) q\[\d+\];$', circuit, re.M)
                multiples = (np.array(angles, dtype=float) + k/n)/2
                np.testing.assert_allclose(multiples, np.rint(multiples), atol=1e-12)
                assert len(angles) == circuit.count('ry(3.5*pi)') == n
                preparation = circuit.split('barrier', 1)[0]
                assert preparation.count('\ncx ') == n-1 and 'measure' not in preparation
                unitary_prefixes.add(preparation)
            even_signed += sum((word.count('1') + k) % 2 == 0 for word in words)
            parity_shots += len(words)

        assert suffix or len(unitary_prefixes) == 1
        assert sorted(phases) == list(range(1, n+1))
        assert z_shots == parity_shots == 50*n
        contrast = 2*even_signed/parity_shots-1
        fidelity = 0.5*((all_zero+all_one)/z_shots + contrast)
        lower_contrast = contrast - math.sqrt(2*math.log(100)/parity_shots)
        print(f'{n}{suffix}: Z counts {all_zero}, {all_one} / {z_shots}; '
              f'positive signed parity {even_signed} / {parity_shots}')
        print(f'  contrast = {contrast:.9f}, fidelity = {fidelity:.9f}, '
              f'99% collapse upper bound = {1-lower_contrast:.9f}, '
              f'with parity bias 0.02 = {(1-lower_contrast)/0.98:.9f}')
        if not suffix:
            print(f'  99% per-copy event bound = {1-lower_contrast**(1/(n-1)):.9f}')


def figure(name):
    data = read(BAO_REPO, BAO_REVISION, f'data/{name}.mat', BAO_HASHES[name])
    return loadmat(io.BytesIO(data))


def coefficient(phase, probability, order):
    return np.mean(np.exp(-1j*order*phase) * probability)


def check_bao():
    initial = figure('fig1')
    phase = initial['phi'][0]
    np.testing.assert_allclose(phase, 2*np.pi*np.arange(122)/122, atol=1e-12)
    strength = abs(coefficient(phase, initial['k_phi'][0], 60))
    print(f'60 transmons: order 60 = {strength:.10f}, conditional point bound {1-4*strength:.9f}')

    scan = figure('fig2')
    series = figure('fig3')
    n = int(series['N'].item())
    x = n * scan['phi'][0, :-1]  # Remove the repeated phase endpoint.
    expected = series['kf_DTC'][0, [0, 2]]
    measured = [abs(coefficient(x, prob, 2)) for prob in
                (scan['k_phi_0'][0, :-1], scan['k_phi_dtc'][0, 1, :-1])]
    np.testing.assert_allclose(measured, expected, atol=1e-6)
    print('36 transmons: rederived short-scan magnitudes', *measured)

    ratio = (n-2)/n  # Two disjoint basis strings with charge gap N-2.
    full_phase = 2*np.pi*np.arange(4*n+1)/(4*n+1)
    near_signal = np.cos(2*(n-2)*full_phase)
    assert abs(coefficient(full_phase, near_signal, 2*n)) < 1e-12
    contamination = 2*abs(coefficient(x, np.cos(2*ratio*x), 2))
    print(f'Short-scan response to order {2*n-4} relative to correct order {2*n}: '
          f'{contamination:.9f}')

    def initial_echo(w):
        return (w*w*(1+np.cos(2*x)) + (1-w)**2*(1-np.cos(2*ratio*x)))/2

    def classical_echo(w):
        return (w*w*(1+np.cos(x)**2) + (1-w)**2*(1+np.cos(ratio*x)**2))/2

    def flat_echo(w):
        return (w*w+(1-w)**2)/2

    w = brentq(lambda p: abs(coefficient(x, initial_echo(p), 2))-expected[0], 0.5, 1)
    weight = brentq(lambda p: abs(coefficient(
        x, p*classical_echo(w)+(1-p)*flat_echo(w), 2))-expected[1], 0, 1)
    values = [
        abs(coefficient(x, initial_echo(w), 2)),
        abs(coefficient(x, weight*classical_echo(w)+(1-weight)*flat_echo(w), 2)),
    ]
    np.testing.assert_allclose(values, expected, atol=1e-12)
    print(f'Measure-and-prepare example: w = {w:.9f}, mixture = {weight:.9f}, magnitudes {values}')


if __name__ == '__main__':
    count_h2()
    check_bao()
