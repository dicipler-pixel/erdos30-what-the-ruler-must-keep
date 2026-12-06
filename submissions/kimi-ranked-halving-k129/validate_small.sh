#!/bin/sh
# SCRIPT: validate_small.sh -- independent recomputation of the reviewed exact
# integer maxima (kimi-halving-rank-small-reviewed) with a different algorithm:
# exact branch-and-bound on exact rational LP bounds instead of their root DP.
set -e
cd "$(dirname "$0")"
for a in "17 26" "17 27" "17 28" "33 53" "33 54" "65 106" "65 107"; do
  set -- $a
  BNB_KMOD=$1 python3 bnb.py $2 2>&1 | grep -E "EXACT INTEGER MAX" | sed "s/^/k=$1 /"
done
