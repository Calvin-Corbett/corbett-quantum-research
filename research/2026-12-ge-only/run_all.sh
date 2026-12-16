#!/bin/bash
set -eu
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cp -r "$here"/../2026-12-discovery-tools/first_click/verify/. "$tmp/"
cp "$here/ge.py" "$tmp/"
cd "$tmp"
g++ -shared -fPIC -O3 -march=native -fopenmp -fno-strict-aliasing bridge.cpp -o bridge.so
python -u ge.py
