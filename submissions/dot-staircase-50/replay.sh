#!/bin/sh
# SCRIPT: replay.sh
set -eu
cd "$(dirname "$0")"
: "${JOBS:=6}"
: "${PAUSE_DIR:=/tmp/dot-staircase-50-replay}"
build="$PAUSE_DIR"
mkdir -p "$build"
g++ -O3 -std=c++17 -Wall -Wextra search.cpp -o "$build/search"
g++ -O3 -std=c++17 -Wall -Wextra prefix.cpp -o "$build/prefix"
export PYTHONDONTWRITEBYTECODE=1
{
    python3 verify.py
    "$build/search" 49 1 2 12
    "$build/search" 57 1 1 12
    "$build/prefix" 60 26 12
} | diff -u controls.out -
{
    python3 sweep.py "$build/search" search 48 10 "$build/shards" -j "$JOBS"
    python3 sweep.py "$build/search" search 48 11 "$build/shards" -j "$JOBS"
    python3 sweep.py "$build/search" search 50 12 "$build/shards" -j "$JOBS" --skip-single
    python3 sweep.py "$build/search" search 61 12 "$build/shards" -j "$JOBS"
} > "$build/centered.out"
diff -u centered.out "$build/centered.out"
{
    python3 sweep.py "$build/prefix" prefix 50 12 "$build/shards" -j "$JOBS" --skip-single
    python3 sweep.py "$build/prefix" prefix 61 12 "$build/shards" -j "$JOBS"
} > "$build/independent.out"
diff -u independent.out "$build/independent.out"
(cd ../kimi-ranked-halving-k129 && python3 verify_dual.py 209) > "$build/generic.out"
diff -u generic.out "$build/generic.out"
sha256sum -c SHA256SUMS
