#!/bin/bash
# SCRIPT: REPLAY_COMPONENT_BUDGET
# Asserting replay: exits nonzero unless the module compiles with axiom output
# (via a scratch copy with appended #print axioms, the module carries none
# in-file) and no sorryAx. Requires lean on PATH.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"
lean ComponentBudget.lean > "$OUT/build.log" 2>&1 || fail "ComponentBudget build failed (rc=$?)"
lean -o "$OUT/ComponentBudget.olean" ComponentBudget.lean > /dev/null 2>&1 \
  || fail "olean build failed"
{ echo 'import ComponentBudget'; \
  echo '#print axioms ComponentBudget.component_budget'; \
  echo '#print axioms ComponentBudget.component_budget_gaps'; \
} > "$OUT/check.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/check.lean" > "$OUT/axioms.log" 2>&1 \
  || fail "axioms check failed (rc=$?)"
grep -q "component_budget.*depends on axioms" "$OUT/axioms.log" || fail "no axiom line for component_budget"
if grep -q "sorryAx" "$OUT/axioms.log"; then fail "sorryAx present"; fi
cp "$OUT/build.log" "$OUT/axioms.log" receipts/fresh/ 2>/dev/null || { mkdir -p receipts/fresh; cp "$OUT/build.log" "$OUT/axioms.log" receipts/fresh/; }
rm -rf "$OUT"
echo "REPLAY PASS"; exit 0
