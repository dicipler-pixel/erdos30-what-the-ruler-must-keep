#!/bin/sh
# SCRIPT: replay.sh -- rebuilt arc/rank, census and corrected knapsack replay.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
gcc -O2 -o _build/dilate_census dilate_census.c
{
  for m in 4 5 6 7 8 9 10; do _build/dilate_census "$m"; done
  echo '=== verify_arcs.py'
  python3 verify_arcs.py
} > _build/replay.out
cmp receipt.out _build/replay.out
gcc -O2 -o _build/knapsack knapsack.c
gcc -O2 -o _build/knapsack2 knapsack2.c
{
  echo '=== knapsack.c  (FLOOR_inv and rank-only thresholds)'
  _build/knapsack
  echo
  echo '=== knapsack2.c  (smallest elements of the chain optimum + rank test)'
  for k in 33 257 513 1025; do _build/knapsack2 "$k" "$k"; done
  echo
  echo '=== knapsack2.c  sweep k=9..40 and every 97th k'
  _build/knapsack2 9 40 | awk '/k=  40 |# tested/'
  _build/knapsack2 41 2037 | awk '/k=2037 |# tested/'
} > _build/knapsack_replay.out
cmp knapsack_receipt.out _build/knapsack_replay.out
echo 'PASS: census, arc/rank and corrected knapsack receipts agree byte-for-byte'
