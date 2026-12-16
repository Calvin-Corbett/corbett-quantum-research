#!/bin/bash
# Replay without updating any weights. Supply a new work directory.
set -eu
cd "$(dirname "$0")"
mkdir "${1:?provide an unused work directory}"
work=$(cd "$1" && pwd)
python unpack.py --verify > "$work/inventory.log"
cp -r first_click "$work/"
bash "$work/first_click/run.sh" > "$work/first.log"
tail -2 "$work/first.log" | diff results/bound.txt -
cp fit.py example.csv "$work/"
python "$work/fit.py" "$work/example.csv" > "$work/example.txt"
diff results/example.txt "$work/example.txt"
for name in Quantum_Transfer_Run Outcome_Process Navier_Stokes_Joint_Run Bruting_10_IMO_checks bruting_10; do
 python unpack.py "$name" "$work/$name"
 (cd "$work/$name"
  case "$name" in
   Bruting_10_IMO_checks) bash build.sh > run.log; diff checks.log run.log ;;
   bruting_10) python check.py > run.log ;;
   *) bash replay.sh > run.log ;;
  esac)
 echo "$name replayed"
done
bash first-event/run.sh > "$work/first-event.log"
bash side-score/run.sh > "$work/side-score.log"
python side-score/comparison.py > "$work/comparison.txt"
diff side-score/results/comparison.txt "$work/comparison.txt"
bash hidden-exit/run.sh > "$work/hidden-exit.log"
bash record-sufficiency/run.sh > "$work/record-sufficiency.log"
bash global-consistency/run.sh > "$work/global-consistency.log"
bash joint-history/run.sh > "$work/joint-history.log"
bash link-memory/run.sh > "$work/link-memory.log"
echo "Completed in $work"
