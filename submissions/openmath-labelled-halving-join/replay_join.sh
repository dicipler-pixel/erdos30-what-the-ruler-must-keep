#!/bin/sh
# SCRIPT: replay_join.sh -- all exact labelled-halving computations and controls.
set -eu
cd "$(dirname "$0")"
mkdir -p _build results
g++ -O3 -std=c++17 -Wall -Wextra labelled_halving_dp.cpp -o _build/labelled_halving_dp
g++ -O3 -std=c++17 -Wall -Wextra original_state_crosscheck.cpp -o _build/original_state_crosscheck
reject_radix_overflow() {
  output="$1"
  shift
  if "$@" > "$output" 2>&1; then
    printf '%s\n' "expected a radix-overflow refusal: $*" >&2
    exit 1
  else
    status=$?
  fi
  test "$status" -eq 2
  grep -qx 'radix overflow' "$output"
}
reject_radix_overflow _build/radix_main.out _build/labelled_halving_dp labelled11 129 210
reject_radix_overflow _build/radix_original.out _build/original_state_crosscheck 129 210
printf '%s\n' 'PASS: both C++ radix guards reject the old rank-20 overflow case'
: > receipts/original_state_crosscheck.out
for spec in '17 27' '17 28' '17 29' '33 53' '33 54' '33 55'; do
  set -- $spec
  _build/original_state_crosscheck "$1" "$2" >> receipts/original_state_crosscheck.out 2>&1 || true
done
: > receipts/witness_runs.out
for spec in \
  'generic 17 27' 'generic 17 28' \
  'labelled11 17 28' 'labelled11 17 29' \
  'generic 33 53' 'generic 33 54' \
  'labelled11 33 54' 'labelled11 33 55' \
  'labelled12 33 54' 'labelled12 33 55'
do
  set -- $spec
  _build/labelled_halving_dp "$1" "$2" "$3" >> receipts/witness_runs.out 2>&1 || true
done
: > receipts/dp_k65.out
for mode in generic labelled11 labelled12; do
  for cap in 103 104 105 106 107 108 109 110; do
    _build/labelled_halving_dp "$mode" 65 "$cap" >> receipts/dp_k65.out 2>&1 || true
  done
done
: > receipts/dp_exhaustive_crosschecks.out
for mode in generic labelled11; do
  for spec in '3 4' '4 6' '5 8' '5 10'; do
    set -- $spec
    _build/labelled_halving_dp "$mode" "$1" "$2" >> receipts/dp_exhaustive_crosschecks.out 2>&1 || true
  done
done
: > receipts/dp_k5_k9.out
for k in 5 9; do
  for mode in generic labelled11; do
    for cap in $(seq 3 20); do
      _build/labelled_halving_dp "$mode" "$k" "$cap" >> receipts/dp_k5_k9.out 2>&1 || true
      if tail -1 receipts/dp_k5_k9.out | grep -q 'target_feasible=1'; then break; fi
    done
  done
done
python3 verify_join.py > receipts/verify_join.out
cat receipts/verify_join.out
printf '%s\n' 'PASS: exact labelled-cap + halving-prefix join replay'
