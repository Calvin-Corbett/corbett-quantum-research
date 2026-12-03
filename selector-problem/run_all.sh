#!/usr/bin/env bash
# Reproduce the 3 December 2026 selector checks. CPU only.
# (Older scripts in this folder are run by verify_all_exact.py and by hand; they are not listed here.)
set -e
cd "$(dirname "$0")"
mkdir -p results
python3 copy_and_freeze_check.py    > results/copy_and_freeze_check.txt
python3 copy_and_freeze_controls.py > results/copy_and_freeze_controls.txt
python3 page_wootters_clocks_check.py > results/page_wootters_clocks_check.txt
python3 markov_bridge_check.py       > results/markov_bridge_check.txt
python3 markov_limit_check.py        > results/markov_limit_check.txt
