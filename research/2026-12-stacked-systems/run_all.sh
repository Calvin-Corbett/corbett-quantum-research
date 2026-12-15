#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 scan.py
python3 attribute.py
