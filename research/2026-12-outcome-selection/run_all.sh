#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
"${PYTHON:-python3}" tidal_bright_loss_code_check.py
