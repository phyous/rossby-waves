#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 arithmetic.py > arithmetic.txt
python3 signed.py > signed.txt
uv run --python 3.12 tail.py > coefficient.txt
uv run --python 3.12 integral.py > width.txt
for name in triads growing profile fast; do
    echo "Computing $name"
    c++ -std=c++17 -O3 "$name.cpp" -o "$tmp/$name"
    case "$name" in
      triads|growing) "$tmp/$name" > "$name.txt";;
      fast) "$tmp/$name" > intervals.csv;;
      profile) "$tmp/$name" > profile.csv;;
    esac
done
python3 compare.py
uv run --python 3.12 plot.py
(cd paper && tectonic paper.tex)
