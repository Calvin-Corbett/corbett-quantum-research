"""Audit the all-trial Storz et al. Bell archive and its local-outcome budget."""
import argparse
import hashlib
import io
from pathlib import Path
import urllib.request
import zipfile

import numpy as np

URL = 'https://www.research-collection.ethz.ch/server/api/core/bitstreams/88466bab-6aba-46e8-bd18-9a62c2c45ea5/content'
SHA256 = '2d39d1b6898480d3de0134e2d55ac3faee87af32c8db5bc6fdf6fa6997296909'
EVENTS = 'ETH_repo_upload/main_dataset_all_events.txt'
SIGNS = np.array([[1, -1], [1, 1]])
LAMBDAS = 2.0 ** -np.arange(1, 9)


def read_trials(payload):
    if hashlib.sha256(payload).hexdigest() != SHA256:
        raise ValueError('Unexpected archive checksum')
    with zipfile.ZipFile(io.BytesIO(payload)) as archive:
        with archive.open(EVENTS) as stream:
            rows = np.loadtxt(stream, dtype=np.int8, delimiter=',', skiprows=3)
    if rows.shape != (2**20, 4):
        raise ValueError('Unexpected number of trials or columns')
    if not np.isin(rows[:, [0, 2]], [0, 1]).all() or not np.isin(rows[:, [1, 3]], [-1, 1]).all():
        raise ValueError('Invalid setting or outcome')
    return rows


def counts_and_score(rows):
    a, x, b, y = rows.T
    indices = (8*a + 4*b + 2*(x == -1) + (y == -1))
    table = np.bincount(indices, minlength=16).reshape(2, 2, 2, 2)
    count = table.sum(axis=(2, 3))
    cross_product = np.array([[1, -1], [-1, 1]])
    correlator = (table*cross_product).sum(axis=(2, 3))/count
    wins = np.count_nonzero(x*y == SIGNS[a, b])
    return table, correlator, wins


def lower_bounds(n, wins, setting_floor, alpha):
    """Bounds at one minus alpha for a prespecified experiment and setting floor."""
    slack = np.sqrt(np.log(1/alpha)/(2*n))
    hoeffding = max(0., (wins/n-slack-(1-setting_floor))/setting_floor)
    rate = -np.log1p(setting_floor*np.expm1(-LAMBDAS))
    local_cap = (np.log(len(LAMBDAS)/alpha)+LAMBDAS*(n-wins))/rate
    grid = max(0., 1-np.floor(local_cap.min())/n)
    return hoeffding, grid


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, help='A local copy of the ETH ZIP.')
    args = parser.parse_args()
    if args.archive:
        payload = args.archive.read_bytes()
    else:
        req = urllib.request.Request(URL, headers={'User-Agent': 'Bell-record-check/1.0'})
        with urllib.request.urlopen(req, timeout=30) as download:
            payload = download.read()

    rows = read_trials(payload)
    table, corr, wins = counts_and_score(rows)
    n = len(rows)
    print(f'{n} trials, {wins} wins, {n-wins} losses, win rate {wins/n:.9f}')
    print('Settings (a,b) and outcomes (++,+-,-+,--):')
    for a in range(2):
        for b in range(2):
            print(a, b, *table[a, b].flat, f'E={corr[a, b]:+.9f}')
    print(f'CHSH conditional on settings: {np.sum(corr*SIGNS):.9f}')
    print(f'Unrestricted component lower bound at the observed CHSH: {(np.sum(corr*SIGNS)-2)/2:.9f}')
    freedom_limit = 0.5 - np.sqrt(1-wins/n + np.sqrt(np.log(100)/(2*n)))
    print(f'Minimum independent per-bit imbalance to evade this 99% bound on a fully local model: {freedom_limit:.9f}')
    print('Eight equal blocks in archive order, simultaneous 99% Hoeffding bounds:')
    for i, block in enumerate(np.split(rows, 8), 1):
        a, x, b, y = block.T
        n_block = len(block)
        win_block = np.count_nonzero(x*y == SIGNS[a, b])
        bound, _ = lower_bounds(n_block, win_block, 0.25, 0.01/8)
        print(i, win_block, f'{win_block/n_block:.9f}', f'{bound:.9f}')
    print('One-sided 99% lower bounds on pre-setting nonlocal fraction, separately by setting assumption')
    for floor in (0.25, (0.5-0.001)**2, (0.5-0.005)**2, (0.5-0.01)**2):
        print(f'm={floor:.6f}, Hoeffding and fixed grid:', *(f'{x:.9f}' for x in lower_bounds(n, wins, floor, 0.01)))


if __name__ == '__main__':
    main()
