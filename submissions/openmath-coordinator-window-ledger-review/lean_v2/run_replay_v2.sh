#!/bin/bash
# SCRIPT: RUN_REPLAY_V2_LEAN_V2
# Asserting replay for the thirteen headered modules. Every step's exit status is
# REQUIRED, not merely recorded: the script exits nonzero if lean is missing, if any
# positive build fails or falls outside the exact axiom allowlist, if the numerical
# replay (verify_theoremD.py) exits nonzero or reports a FAIL, or if the negative
# control does not fail exactly at its intended type mismatch. Generated logs stay
# in a mktemp scratch directory: the tracked receipts are refreshed by explicit
# coordinator runs, never by this script.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"

allowlist_check() {
  local log="$1" mod="$2"
  if grep "depends on axioms" "$log" | grep -vE "\[propext, Classical\.choice, Quot\.sound\]|\[propext, Quot\.sound\]|\[propext\]$|does not depend on any axioms" | grep -q .; then
    fail "$mod: axiom line outside the exact allowlist (propext/Classical.choice/Quot.sound or fewer)"
  fi
  if grep -q "sorryAx" "$log"; then fail "$mod: sorryAx present"; fi
  return 0
}

for m in Bands Bridge Constants FlatSpectra Foundation K2 KillArithmetic LagDeficit M4Check SixPhase TheoremA TheoremD lemma2prime; do
  if [ "$m" = "M4Check" ]; then
    lean -o "$OUT/Foundation.olean" Foundation.lean > "$OUT/Foundation.build.log" 2>&1 \
      || fail "Foundation build failed (needed for M4Check)"
    LEAN_PATH="$OUT:$LEAN_PATH" lean M4Check.lean > "$OUT/M4Check.build.log" 2>&1 \
      || fail "M4Check build failed"
    allowlist_check "$OUT/M4Check.build.log" M4Check
  else
    lean "$m.lean" > "$OUT/$m.build.log" 2>&1 || fail "$m build failed (rc=$?)"
    allowlist_check "$OUT/$m.build.log" "$m"
  fi
  grep -q "depends on axioms\|does not depend on any axioms" "$OUT/$m.build.log" \
    || fail "$m produced no axiom output"
done

# numerical replay: the exact-integer verifier of Theorem D must run against the
# record witnesses, exit 0, verify a nonzero number of cases, and report FAIL: 0.
python3 verify_theoremD.py record_witnesses.txt > "$OUT/verify_theoremD.log" 2>&1 \
  || fail "verify_theoremD.py exited nonzero"
grep -q "FAIL: 0" "$OUT/verify_theoremD.log" || fail "numerical replay reported failures"
grep -q "PASS: [1-9]" "$OUT/verify_theoremD.log" || fail "numerical replay verified no cases"

# negative control: appended to an UNMODIFIED copy of LagDeficit.lean — the theorem
# proves `Monotone (deficit L)`, so the false negation citing the theorem itself
# must be rejected at the type, and that must be the ONLY error (nothing inside
# the original 508 lines). (The earlier sed renamed the theorem but left its
# `#print axioms` line dangling, which produced a collateral unknown-identifier
# error; the append form has none.)
cp LagDeficit.lean "$OUT/negative_control.lean"
ORIGLINES=$(wc -l < LagDeficit.lean)
cat >> "$OUT/negative_control.lean" <<'LEANEOF'

-- APPENDED NEGATIVE CONTROL (by the replay wrapper, never in the tracked file):
-- deficit_mono proves `Monotone (deficit L)`; the false negation must be
-- rejected at the type when it cites the theorem itself.
example : ¬ Monotone (LagDeficit.deficit {0, 1, 2}) :=
  LagDeficit.deficit_mono {0, 1, 2}
LEANEOF
if lean "$OUT/negative_control.lean" > "$OUT/negative_control.log" 2>&1; then
  fail "negative control compiled — the checker did not reject the false statement"
fi
grep -q "error" "$OUT/negative_control.log" || fail "negative control failed without a compile error"
grep -qi "type mismatch" "$OUT/negative_control.log" \
  || fail "negative control failed for an unintended reason (no type mismatch)"
grep -q "unknownIdentifier" "$OUT/negative_control.log" \
  && fail "negative control failed at name resolution, not mathematics"
if grep "error" "$OUT/negative_control.log" | awk -F: -v n="$ORIGLINES" '$2+0 <= n { bad = 1 } END { exit bad ? 1 : 0 }'; then
  : # every error sits inside the appended false claim
else
  fail "negative control: an error inside the original module, not the appended claim"
fi
rm -rf "$OUT"
echo "REPLAY PASS: 13 builds green inside the exact axiom allowlist; numerical replay verified with FAIL: 0; negative control rejected at its type mismatch."
exit 0
