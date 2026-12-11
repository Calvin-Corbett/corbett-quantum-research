#!/usr/bin/env bash
set -euo pipefail
task_dir="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
python_bin="${PYTHON_BIN:-python3}"
export OPENBLAS_NUM_THREADS="${OPENBLAS_NUM_THREADS:-1}"
mkdir -p "$task_dir/results/stdout"
for script in "$task_dir"/scripts/*.py; do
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
elif [[ $# -ne 0 ]]; then
    printf 'Usage: bash run_all.sh [--with-posterior /path/to/Figure4_Bayesian_rec_chain.mat]\n' >&2
    exit 2
fi
