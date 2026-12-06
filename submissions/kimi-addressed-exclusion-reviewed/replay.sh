#!/bin/sh
# SCRIPT: replay.sh -- exact exclusion, census and q=4096 replay; FULL=1 adds q=8192.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
python3 excl.py > _build/excl.out
cmp out/excl.txt _build/excl.out
python3 addressing.py > _build/addressing.out
cmp out/addressing2.txt _build/addressing.out
g++ -O2 -std=c++17 -o _build/dialscan dialscan.cpp
_build/dialscan 12 1 > _build/q4096.out
cmp out/q4096.txt _build/q4096.out
g++ -O2 -std=c++17 -o _build/census census.cpp
{
  echo '# SCRIPT: census.cpp receipts'
  for pair in '8 2' '16 2' '27 3' '32 2' '64 2'; do
    set -- $pair
    echo "=== ./census $1 $2"
    _build/census "$1" "$2"
  done
} > _build/census.out
cmp review/census_replay.out _build/census.out
awk '!/^witness dial:/' _build/census.out | cmp out/census.txt -
if [ "${FULL:-0}" = 1 ]; then
  _build/dialscan 13 1 > _build/q8192.out
  cmp out/q8192_verified.out _build/q8192.out
fi
echo "PASS: exclusion identity, all-planar census and exact dial replay${FULL:+ (FULL)}"
