#!/usr/bin/env bash
# Re-runs every experiment in order and writes each printout to ../results/.
# Needs: python3, numpy, scipy.  Total runtime: a few minutes on 2 cores.
set -e
cd "$(dirname "$0")"
for s in toy toy2 toy3 e1 e2 e3 e4 e5 e6 e7 e8 e9 e10 e12 e13 e14 e15 e16 e17 e18 e19 e20 e21 e22; do
  echo "== $s"; python3 "$s.py" > "../results/$s.txt"
done
python3 e11.py scratch > ../results/e11_scratch.txt
python3 e11.py big     > ../results/e11_big.txt
