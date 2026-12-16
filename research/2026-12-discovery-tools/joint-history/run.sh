#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$here"/../first_click/{pair,modular,verify,build.sh} "$work/"
cp "$here"/{search,audit}.py "$work/"
cp "$here"/checks.py "$work/verify/"
cd "$work"
bash build.sh
python search.py
python audit.py
(cd verify && python checks.py)
