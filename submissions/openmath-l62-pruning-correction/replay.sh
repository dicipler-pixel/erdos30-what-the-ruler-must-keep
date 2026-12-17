#!/usr/bin/env bash
# SCRIPT: replay.sh
set -euo pipefail
cd -- "$(dirname -- "$0")"
sha256sum --quiet -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
run() {
  local src=$1 name=$2
  shift 2
  c++ -O2 -std=c++17 "$@" "$src.cpp" -o "$out/$name"
  "$out/$name" > "$out/$name.out" 2> "$out/$name.trace"
  cmp "$out/$name.out" "receipt_$name.out"
}
run recon recon -DTRACE_CLEAN
run check brute
test "$(wc -l < "$out/brute.trace")" -eq 7146
cmp "$out/recon.trace" "$out/brute.trace"
run recon24 orders
extrema=$(awk '
  NR > 1 {
    nodes = $NF + 0
    order = $0
    sub(/[[:space:]]+[0-9]+$/, "", order)
    gsub(/[[:space:]]/, "", order)
    ++n
    if (min == "" || nodes < min) { min = nodes; min_orders = order }
    else if (nodes == min) { min_orders = min_orders " " order }
    if (max == "" || nodes > max) { max = nodes; max_orders = order }
    else if (nodes == max) { max_orders = max_orders " " order }
  }
  END { print n, min, min_orders, max, max_orders }
' "$out/orders.out")
test "$extrema" = '24 32194 11,1,0,12 185158 0,12,1,11 12,0,1,11'
echo 'PASS 24 orders: unique min=32194 (11,1,0,12); tied max=185158 (0,12,1,11 and 12,0,1,11)'
run addr_cut addr_baseline
run addr_cut negative -DADDRESSED=2
grep -Fx 'ADDRESSED=2 nodes=64 leaves=0 exactly_once=0' "$out/negative.out"
python3 -B control_four_mark.py > "$out/four"
cmp "$out/four" receipt_control_four_mark.out
cat "$out/brute.out" "$out/recon.out"
echo 'PASS six receipts, all 7146 clean tuples and 24 order counts'
