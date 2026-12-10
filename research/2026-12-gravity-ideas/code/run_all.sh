#!/usr/bin/env bash
# Regenerates every printout in ../results/. Needs numpy, scipy, matplotlib. CPU only, under a minute.
set -e
cd "$(dirname "$0")"
mkdir -p ../results
for s in i45_clocks i47_rate i49_kugelblitz i54_drift i56_scales i58_penrose i63_fusion i64_entropy i67_bmv_dp i69_numbers i57_chart i67_mediator_zeno i67_threshold_tangency; do
  echo "== $s"
  python "$s.py" > "../results/$s.txt"
done
