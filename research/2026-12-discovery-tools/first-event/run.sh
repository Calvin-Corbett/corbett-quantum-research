#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$here"/../first_click/{pair,modular,verify,build.sh,recover.py} "$work/"
cp "$here"/audit.py "$work/"
cp "$here"/checks.py "$work/verify/"
cd "$work"
bash build.sh
python recover.py
python audit.py
(cd verify && python checks.py)
