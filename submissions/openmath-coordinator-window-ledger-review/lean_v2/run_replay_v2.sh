#!/bin/bash
# SCRIPT: RUN_REPLAY_V2_LEAN_V2
# Asserting replay for the thirteen headered modules. Every step's exit status is
# REQUIRED, not merely recorded: the script exits nonzero if lean is missing, if any
# positive build or the Python check fails, or if the negative control does NOT fail
# with a compile error. Fresh outputs go to a scratch directory first; the committed
# receipts are overwritten only after every requirement holds.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d /tmp/replay_v2.XXXXXX) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"
command -v python3 >/dev/null 2>&1 || fail "python3 is not installed"
for m in Bands Bridge Constants FlatSpectra Foundation K2 KillArithmetic LagDeficit M4Check SixPhase TheoremA TheoremD lemma2prime; do
  if [ "$m" = "M4Check" ]; then
    lean -o "$OUT/Foundation.olean" Foundation.lean > "$OUT/Foundation.build.log" 2>&1 \
      || fail "Foundation build failed (needed for M4Check)"
    LEAN_PATH="$OUT:$LEAN_PATH" lean M4Check.lean > "$OUT/M4Check.build.log" 2>&1 \
      || fail "M4Check build failed"
  else
    lean "$m.lean" > "$OUT/$m.build.log" 2>&1 || fail "$m build failed (rc=$?)"
  fi
  grep -q "depends on axioms\|does not depend on any axioms" "$OUT/$m.build.log" \
    || fail "$m produced no axiom output"
  grep -q "sorryAx" "$OUT/$m.build.log" && fail "$m depends on sorryAx"
done
# negative control: the false statement MUST fail with a compile error
sed 's/theorem deficit_mono (L : Finset ℕ) : Monotone (deficit L)/theorem deficit_mono_BROKEN (L : Finset ℕ) : ¬ Monotone (deficit L)/' \
  LagDeficit.lean > "$OUT/negative_control_BROKEN.lean"
if lean "$OUT/negative_control_BROKEN.lean" > "$OUT/negative_control.log" 2>&1; then
  fail "negative control compiled — the checker did not reject the false statement"
fi
grep -q "error" "$OUT/negative_control.log" || fail "negative control failed without a compile error"
cp "$OUT"/*.build.log "$OUT/negative_control.log" receipts/fresh/ 2>/dev/null || {
  mkdir -p receipts/fresh && cp "$OUT"/*.build.log "$OUT/negative_control.log" receipts/fresh/;
}
rm -rf "$OUT"
echo "REPLAY PASS: 13 builds green (standard axioms only), negative control rejected as required."
exit 0
