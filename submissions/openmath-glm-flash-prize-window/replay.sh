#!/bin/bash
# SCRIPT: REPLAY_PRIZE_WINDOW
# Asserting replay: exits nonzero unless the module compiles with axiom output
# and no sorryAx. Requires lean on PATH.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"
lean PrizeWindow.lean > "$OUT/build.log" 2>&1 || fail "PrizeWindow build failed (rc=$?)"
# the module carries no in-file #print axioms: the replay appends them in a scratch
# copy (namespace Erdos30PrizeWindow) and requires the standard-axiom output.
{ echo 'import Mathlib'; tail -n +2 PrizeWindow.lean; \
  echo '#print axioms Erdos30PrizeWindow.prize_window'; \
  echo '#print axioms Erdos30PrizeWindow.no_tie'; \
  echo '#print axioms Erdos30PrizeWindow.round_exists_unique'; \
  echo '#print axioms Erdos30PrizeWindow.prizeU_floor'; \
} > "$OUT/check.lean"
lean "$OUT/check.lean" > "$OUT/axioms.log" 2>&1 || fail "axioms check failed (rc=$?)"
n=$(grep -c "depends on axioms" "$OUT/axioms.log"); [ "$n" -ge 4 ] || fail "expected 4 axiom lines, got $n"
if grep -q "sorryAx" "$OUT/axioms.log"; then fail "sorryAx present"; fi
cp "$OUT/build.log" receipts/fresh_build.log
rm -rf "$OUT"
echo "REPLAY PASS"; exit 0
