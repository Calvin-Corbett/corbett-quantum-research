#!/usr/bin/env bash
set -euo pipefail
task_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
python_bin="${PYTHON_BIN:-python3}"
export OPENBLAS_NUM_THREADS="${OPENBLAS_NUM_THREADS:-1}"
mkdir -p "$task_dir/results/stdout"
if [[ "${1:-}" == "--calibration-only" ]]; then
    if [[ $# -ne 1 ]]; then
        printf 'Usage: bash run_all.sh [--calibration-only | --with-posterior /path/to/chain.mat]\n' >&2
        exit 2
    fi
    scripts=(
        "$task_dir/scripts/block_event_weight_audit.py"
        "$task_dir/scripts/calibration_consistency_audit.py"
        "$task_dir/scripts/calibration_physical_fit.py"
        "$task_dir/scripts/independent_calibration_fit.py"
        "$task_dir/scripts/source_filtering_audit.py"
    )
else
    scripts=("$task_dir"/scripts/*.py)
fi
for script in "${scripts[@]}"; do
    script_name="$(basename -- "$script" .py)"
    "$python_bin" "$script" > "$task_dir/results/stdout/$script_name.txt" 2>&1
    printf '%s: PASS\n' "$script_name"
done
if [[ "${1:-}" == "--with-posterior" ]]; then
    if [[ $# -ne 2 ]]; then
        printf 'Usage: bash run_all.sh [--with-posterior /path/to/Figure4_Bayesian_rec_chain.mat]\n' >&2
        exit 2
    fi
    "$python_bin" "$task_dir/scripts/emission_dephasing_data_audit.py" --chain "$2" --plot > "$task_dir/results/dephasing_audit_stdout.txt" 2>&1
    printf 'emission_dephasing_data_audit full source posterior: PASS\n'
elif [[ $# -ne 0 && "${1:-}" != "--calibration-only" ]]; then
    printf 'Usage: bash run_all.sh [--calibration-only | --with-posterior /path/to/Figure4_Bayesian_rec_chain.mat]\n' >&2
    exit 2
fi
