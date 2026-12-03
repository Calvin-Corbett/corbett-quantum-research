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

# e23 / e24: scaled runs.  e23 needs an NVIDIA GPU with cupy (pip install "cupy-cuda12x[ctk]");
# without one it falls back to numpy and the 20/24-particle runs become impractically slow.
# Timings on an RTX 3080: gate 2 min, n=16 3 min, n=20 8 min, n=24 about 4 h; fragility about 1 h.
# e24 runs on the CPU: P=6 about 1 min, P=7 about 20 min (needs about 4 GB RAM), controls about 2 min.
echo "== e23"
python3 e23.py gate > ../results/e23_gate.txt
for n in 16 20 24; do python3 e23.py size $n > ../results/e23_n$n.txt; done
python3 e23.py fragility                         > ../results/e23_fragility.txt
python3 e23.py fragility 20 0.3,0.5 10           > ../results/e23_fragility_n20.txt
python3 e23.py fragility 10,12,16,20 0.3,0.5 10 fair > ../results/e23_fragility_fair.txt
python3 e23.py fragility 24 0.3 3 fair           > ../results/e23_fragility_fair_n24.txt
echo "== e24"
python3 e24.py gate     > ../results/e24_gate.txt
python3 e24.py 6        > ../results/e24_p6.txt
python3 e24.py 7        > ../results/e24_p7.txt
python3 e24.py controls > ../results/e24_controls.txt
echo "== e25"
python3 e25.py 16 > ../results/e25_n16.txt
python3 e25.py 20 > ../results/e25_n20.txt
python3 -c "import e25; e25.main(20, (0.25, 0.75), ())" > ../results/e25_n20_single.txt
python3 e25.py pairs 16 0.25 2,3,4,5,6,7,8 10 > ../results/e25_pairs_n16_h025.txt
python3 e25.py pairs 16 0.0 2,3,4,5,6,7,8 10  > ../results/e25_pairs_n16_h0.txt
python3 check_dilution_h0.py > ../results/check_dilution_h0.txt
echo "== e26 (stability map, LITERATURE_OPEN Q2)"
python3 e26.py ring12 0.5 1.0 4 1     > ../results/e26_ring12.txt
python3 e26.py ring12 0.5 1.0 4 2     > ../results/e26_ring12_start2.txt
python3 e26_ring_starts.py            > ../results/e26_ring12_starts.txt
python3 e26.py torus3x4 0.5 1.0 4 1   > ../results/e26_torus3x4.txt
python3 e26.py torus4x4 0.5 1.0 4 1   > ../results/e26_torus4x4_start1.txt
python3 e26.py torus4x4 0.5 1.0 4 2.5 > ../results/e26_torus4x4_start2.5.txt
