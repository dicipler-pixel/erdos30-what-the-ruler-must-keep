#!/bin/sh
# SCRIPT: replay.sh -- exact small rank+halving DP replay.
set -eu
cd "$(dirname "$0")"
mkdir -p _build
cc='g++ -O2 -std=c++17'
$cc rank_dp.cpp -o _build/rank_dp
$cc rank_dp_bitset.cpp -o _build/rank_dp_bitset_k33
{
  for pair in '17 26' '17 27' '17 28' '33 53' '33 54'; do
    set -- $pair
    echo "$ ./rank_dp $1 $2"
    _build/rank_dp "$1" "$2" || true
  done
  python3 verify_independent.py
} > _build/fast.out
cmp receipt_fast.out _build/fast.out
_build/rank_dp_bitset_k33 33 54 > _build/witness_k33.out
cmp receipt_witness_k33.out _build/witness_k33.out
python3 verify_witness_receipts.py > _build/witness_checks.out
cmp witness_checks.out _build/witness_checks.out
if [ "${FULL:-0}" = 1 ]; then
  {
    for pair in '65 105' '65 106' '65 107'; do
      set -- $pair
      echo "$ ./rank_dp $1 $2"
      _build/rank_dp "$1" "$2" || true
    done
  } > _build/k65.out
  cmp receipt_k65.out _build/k65.out
  $cc rank_dp_bitset.cpp -o _build/rank_dp_bitset_k65
  _build/rank_dp_bitset_k65 65 107 > _build/witness_k65.out
  cmp receipt_witness_k65.out _build/witness_k65.out
fi
echo "PASS: exact rank+halving replay${FULL:+ (FULL)}"
