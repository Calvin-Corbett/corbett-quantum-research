#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$here"/../first_click/{pair,modular,verify,build.sh} "$work/"
cp "$here"/{search,verify_bounds,opt}.py "$work/"
cp "$here"/linear.py "$work/verify/"
cd "$work"
bash build.sh
python opt.py
python search.py
python verify_bounds.py
(cd verify && python linear.py)
