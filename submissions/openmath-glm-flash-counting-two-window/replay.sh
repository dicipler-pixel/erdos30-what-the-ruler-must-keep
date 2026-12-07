#!/bin/bash
# SCRIPT: REPLAY_COUNTING_TWO_WINDOW
# Asserting replay for both modules: exits nonzero unless each builds with
# axiom output (scratch olean + import, the modules carry no in-file prints
# for all theorems) and no sorryAx. Requires lean on PATH.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"
for m in CountingBound TwoWindow; do
  lean "$m.lean" > "$OUT/$m.build.log" 2>&1 || fail "$m build failed (rc=$?)"
  lean -o "$OUT/$m.olean" "$m.lean" > /dev/null 2>&1 || fail "$m olean build failed"
  main_thm="span_ge_choose_two"; \
  [ "$m" = "TwoWindow" ] && main_thm="no_binding_span_ge_205_ends"; \
  { echo "import $m"; \
    echo "#print axioms Erdos30.$main_thm"; } > "$OUT/$m.check.lean"
  LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/$m.check.lean" > "$OUT/$m.axioms.log" 2>&1 \
    || fail "$m axioms check failed (rc=$?)"
  grep -q "span_ge_choose_two.*depends on axioms\|no_binding_span_ge_205_ends.*depends on axioms" "$OUT/$m.axioms.log" \
    || fail "$m: no axiom line for the main theorems"
done
grep -q "sorryAx" "$OUT"/*.axioms.log && fail "sorryAx present"
grep -q "depends on axioms" "$OUT/CountingBound.axioms.log" || fail "CountingBound: no axiom output"
cp "$OUT"/*.build.log "$OUT"/*.axioms.log receipts/fresh/ 2>/dev/null || { mkdir -p receipts/fresh; cp "$OUT"/*.build.log "$OUT"/*.axioms.log receipts/fresh/; }
rm -rf "$OUT"
echo "REPLAY PASS"; exit 0
