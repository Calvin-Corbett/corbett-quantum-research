#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$here"/../first_click/{pair,modular,verify,build.sh} "$work/"
cp "$here"/{search,audit}.py "$work/"
cp "$here"/checks.py "$work/verify/"
if [ -f "$here/e24.py" ]; then cp "$here/e24.py" "$work/"; else cp "$here/../../2026-12-spacetime-toy/code/e24.py" "$work/"; fi
export OPENBLAS_NUM_THREADS=1
cd "$work"
bash build.sh
python search.py
python audit.py
(cd verify && python checks.py)
