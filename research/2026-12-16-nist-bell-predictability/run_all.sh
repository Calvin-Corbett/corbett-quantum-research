#!/bin/bash
# Downloads four public NIST runs (~190 MB, checksummed), then runs the pre-registered analysis.
set -eu; cd "$(dirname "$0")"; mkdir -p data; cd data
base=https://s3.amazonaws.com/nist-midas/1888
i=0; for f in 2017_03_08_15_58_extracted_shortTest_60s_run_0 2017_03_08_15_59_extracted_shortTest_60s_run_1 2017_03_08_16_00_extracted_shortTest_60s_run_2 2017_03_08_16_01_extracted_shortTest_60s_run_3; do
  curl -s -o run$i.bin $base/$f.bin; [ "$(curl -s $base/$f.bin.sha256|cut -c1-64)" = "$(sha256sum run$i.bin|cut -c1-64)" ]; i=$((i+1)); done
python3 ../code/analyze.py > ../results/analyze_output.txt
