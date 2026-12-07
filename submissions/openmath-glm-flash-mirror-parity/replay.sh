#!/bin/bash
# SCRIPT: REPLAY_MIRROR_PARITY
# Asserting replay: exits nonzero unless the module compiles with axiom output
# and no sorryAx. Requires lean on PATH (a missing lean is a required failure,
# not a pass).
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"
lean MirrorParity.lean > "$OUT/build.log" 2>&1 || fail "MirrorParity build failed (rc=$?)"
grep -q "depends on axioms\|does not depend on any axioms" "$OUT/build.log" || fail "no axiom output"
grep -q "sorryAx" "$OUT/build.log" && fail "sorryAx present"
cp "$OUT/build.log" receipts/fresh_build.log
rm -rf "$OUT"
echo "REPLAY PASS"; exit 0
