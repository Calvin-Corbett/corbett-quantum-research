#!/bin/bash
# Reproduce every output in results/. Needs python3 numpy scipy sympy, gcc, and the frozen fit tool.
set -eu; cd "$(dirname "$0")"; r=results; mkdir -p $r
python3 code/make_fit_data.py $r
for f in A B C; do python3 ../2026-12-discovery-tools/fit.py $r/$f.csv > $r/fit_$f.txt; done
python3 code/b.py > $r/local_vs_nonlocal_search.txt
python3 code/nonlocal_rule.py > $r/nonlocal_rule.txt
gcc -O3 -march=native code/ramp.c -o /tmp/ramp -lm && /tmp/ramp > $r/ramp.txt
python3 code/sd.py 2>/dev/null > $r/superdeterminism_ramp.txt
python3 code/raqm.py > $r/raqm_niven.txt
python3 code/csl_targets.py > $r/csl_targets.txt
