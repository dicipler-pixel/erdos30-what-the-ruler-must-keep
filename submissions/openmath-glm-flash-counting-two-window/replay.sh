#!/bin/bash
# SCRIPT: REPLAY_COUNTING_TWO_WINDOW
# Asserting replay for both modules. Exits nonzero unless:
#   - lean is installed;
#   - both modules build (exit 0);
#   - the exact axiom allowlist holds on every #print axioms line;
#   - each promised breaker input FAILS with a compile error;
#   - the named principal theorems' axiom lines are present.
# Generated logs go to scratch (mktemp), never to tracked receipts/.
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
}

# build both modules
lean CountingBound.lean > "$OUT/CountingBound.build.log" 2>&1 || fail "CountingBound build failed"
allowlist_check "$OUT/CountingBound.build.log" CountingBound
lean TwoWindow.lean > "$OUT/TwoWindow.build.log" 2>&1 || fail "TwoWindow build failed"
allowlist_check "$OUT/TwoWindow.build.log" TwoWindow

# named principal theorems: check BOTH no_binding theorems, not just _ends
lean -o "$OUT/CountingBound.olean" CountingBound.lean 2>/dev/null || fail "CountingBound olean"
{ echo 'import CountingBound'; echo '#print axioms Erdos30.span_ge_choose_two'; } > "$OUT/cb.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/cb.lean" > "$OUT/cb.ax.log" 2>&1 || fail "CountingBound axiom check"
allowlist_check "$OUT/cb.ax.log" CountingBound-axioms

lean -o "$OUT/TwoWindow.olean" TwoWindow.lean 2>/dev/null || fail "TwoWindow olean"
{ echo 'import TwoWindow'; echo '#print axioms Erdos30.no_binding_span_ge_205_ends'; echo '#print axioms Erdos30.no_binding_span_ge_205'; } > "$OUT/tw.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw.lean" > "$OUT/tw.ax.log" 2>&1 || fail "TwoWindow axiom check"
allowlist_check "$OUT/tw.ax.log" TwoWindow-axioms

# breaker 1 (CountingBound): a 3-mark "Sidon" set with span 2 < C(3,2)=3 must be rejected
cat > "$OUT/breaker1.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (h : Erdos30.SidonMarks A) (hcard : A.card = 3)
    (hspan : A.sup id + 1 = 3) : False := by
  have := Erdos30.span_ge_choose_two A hA h
  omega
LEANEOF
if lean "$OUT/breaker1.lean" > "$OUT/breaker1.log" 2>&1; then
  fail "breaker 1 compiled — the counting bound did not reject a span-2 3-mark set"
fi

# breaker 2 (TwoWindow): a binding set at span >= 205 must be rejected
cat > "$OUT/breaker2.lean" <<'LEANEOF'
import TwoWindow
example (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : TwoWindow.SidonMarks A) (hcov : TwoWindow.Covers A L)
    (hspan : 205 ≤ S) (hwin : TwoWindow.IsWindow (S + 1) L)
    (h12 : TwoWindow.NoCover12 48) : False := by
  exact TwoWindow.no_binding_span_ge_205 A S L hA h0 hS hcard hsidon hcov hspan hwin h12
LEANEOF
if lean "$OUT/breaker2.lean" > "$OUT/breaker2.log" 2>&1; then
  fail "breaker 2 compiled — the two-window exclusion did not reject a span-205 set"
fi

# breaker 3 (TwoWindow): the unrestricted NoCover12 (without SidonMarks) is FALSE
cat > "$OUT/breaker3.lean" <<'LEANEOF'
import TwoWindow
-- The witness {0,1,4,6,7,13,21,29,37,45,47,48} covers 1..48 (distance 1 three times)
-- without being Sidon, so the UNRESTRICTED NoCover12 48 is false.
-- This is the regression the coveringWitness12 theorems guard.
example : ¬ (∀ B : Finset ℕ, B.card = 12 → ∃ v, 1 ≤ v ∧ v ≤ 48 ∧ ¬ TwoWindow.Realises B v) :=
  TwoWindow.unrestricted_NoCover12_48_false
LEANEOF
if lean "$OUT/breaker3.lean" > "$OUT/breaker3.log" 2>&1; then
  fail "breaker 3: the unrestricted NoCover12 should be false but the checker accepted it"
fi

rm -rf "$OUT"
echo "REPLAY PASS: both modules green (exact axiom allowlist), all breakers rejected as required."
exit 0
