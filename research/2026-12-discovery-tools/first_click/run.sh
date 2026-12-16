set -eu
cd "$(dirname "$0")"
bash build.sh
python recover.py
python bound.py
