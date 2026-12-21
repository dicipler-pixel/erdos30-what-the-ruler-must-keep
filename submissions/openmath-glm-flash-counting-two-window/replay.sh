#!/bin/bash
# SCRIPT: REPLAY_COUNTING_TWO_WINDOW
# Asserting replay for both modules. Exits nonzero unless:
#   - lean is installed;
#   - both modules build (exit 0);
#   - every #print axioms line stays inside the exact allowlist (no sorryAx);
#   - the axiom receipts of span_ge_choose_two AND of BOTH no_binding theorems
#     print through a scratch olean import;
#   - five POSITIVE probes compile: the counting bound bites (span 2 < C(3,2)
#     rejected), both no_binding signatures apply, the covering-witness
#     regression data is real, and the full span-137 sub-threshold instance
#     holds (so the exclusion is not vacuous below 205);
#   - two NEGATIVE breakers fail at the intended step: at span exactly C(3,2)
#     the bound is tight (False must be underivable), and at span 137 the
#     exclusion must not fire (the only failure is the span argument — an
#     omega derivation failure, never an unknown identifier).
# Generated logs go to scratch (mktemp), never to tracked receipts/.
set -u
cd "$(dirname "$0")" || exit 1
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
sha256sum -c --quiet SHA256SUMS || fail "packet digest mismatch"
command -v lake >/dev/null || fail "Lake missing. Install Lean via elan and run lake exe cache get"
unset LEAN_PATH
LEAN_PATH=$(lake env printenv LEAN_PATH) || fail "cannot obtain the project's LEAN_PATH"
export LEAN_PATH
[[ -n "$LEAN_PATH" ]] || fail "empty Lake search path"
sha256sum -c --quiet SHA256SUMS || fail "Lake changed the locked inputs"
[[ $(lean --version) == "Lean (version 4.35.0,"* ]] || fail "Lean 4.35.0 required"
[[ $(git -C .lake/packages/mathlib rev-parse HEAD) == "1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa" ]] || fail "wrong Mathlib revision"
command -v leanchecker >/dev/null || fail "leanchecker missing"

allowlist_check() {
  local log="$1" mod="$2"
  if grep "depends on axioms" "$log" | grep -vE "\[propext, Classical\.choice, Quot\.sound\]|\[propext, Quot\.sound\]|\[propext\]$|does not depend on any axioms" | grep -q .; then
    fail "$mod: axiom line outside the exact allowlist (propext/Classical.choice/Quot.sound or fewer)"
  fi
  if grep -q "sorryAx" "$log"; then fail "$mod: sorryAx present"; fi
}

neg_reject_check() {
  # A negative breaker must fail at the mathematics, not at name resolution.
  local log="$1" mod="$2"
  grep -q "error" "$log" || fail "$mod: no error recorded"
  grep -q "could not prove" "$log" || fail "$mod: failed for an unintended reason (no derivation failure)"
  grep -q "unknownIdentifier" "$log" && fail "$mod: failed at name resolution, not mathematics"
  grep -qi "sorryAx" "$log" && fail "$mod: sorryAx in breaker"
  return 0
}

# build both modules
lean CountingBound.lean > "$OUT/CountingBound.build.log" 2>&1 || fail "CountingBound build failed"
allowlist_check "$OUT/CountingBound.build.log" CountingBound
lean TwoWindow.lean > "$OUT/TwoWindow.build.log" 2>&1 || fail "TwoWindow build failed"
allowlist_check "$OUT/TwoWindow.build.log" TwoWindow

for module in CountingBound TwoWindow; do
  expected="receipts/$module.axioms.txt"
  if [[ $module == TwoWindow ]]; then expected=receipts/TwoWindow.v2.axioms.txt; fi
  grep "^'Erdos30[.].*' depends on axioms:" "$OUT/$module.build.log" > "$OUT/$module.axioms" || fail "$module missing axioms"
  diff -u "$expected" "$OUT/$module.axioms" || fail "$module axiom receipt differs"
done

# named principal theorems: axiom receipts for BOTH no_binding theorems, not just _ends
lean -o "$OUT/CountingBound.olean" CountingBound.lean 2>/dev/null || fail "CountingBound olean"
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose CountingBound || fail "CountingBound kernel replay"
{ echo 'import CountingBound'; echo '#print axioms Erdos30.span_ge_choose_two'; } > "$OUT/cb.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/cb.lean" > "$OUT/cb.ax.log" 2>&1 || fail "CountingBound axiom check"
allowlist_check "$OUT/cb.ax.log" CountingBound-axioms

lean -o "$OUT/TwoWindow.olean" TwoWindow.lean 2>/dev/null || fail "TwoWindow olean"
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose TwoWindow || fail "TwoWindow kernel replay"
{ echo 'import TwoWindow'
  echo '#print axioms Erdos30.no_binding_span_ge_205_ends'
  echo '#print axioms Erdos30.no_binding_span_ge_205'; } > "$OUT/tw.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw.lean" > "$OUT/tw.ax.log" 2>&1 || fail "TwoWindow axiom check"
allowlist_check "$OUT/tw.ax.log" TwoWindow-axioms
cat "$OUT/cb.ax.log" "$OUT/tw.ax.log" > "$OUT/principal.ax.out"
diff -u receipts/PrincipalTheorems.axioms.out "$OUT/principal.ax.out" \
  || fail "principal-theorem axiom receipt differs"

# ---- POSITIVE probes: each MUST compile ----
# P1 (CountingBound): the bound bites — a 3-mark Sidon set at span 2 < C(3,2) = 3
# is rejected through span_ge_choose_two itself.
cat > "$OUT/cb_pos.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (h : Erdos30.SidonMarks A)
    (hcard : A.card = 3) (hspan : A.max' hA - A.min' hA = 2) : False := by
  have h1 := Erdos30.span_ge_choose_two A hA h
  rw [hcard] at h1
  have h3 : (3 : ℕ).choose 2 = 3 := by decide
  rw [h3] at h1
  omega
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/cb_pos.lean" > "$OUT/cb_pos.log" 2>&1 \
  || fail "P1: span_ge_choose_two did not reject a span-2 3-mark Sidon set"

# P2: no_binding_span_ge_205 applies at its exact published signature.
cat > "$OUT/tw_pos1.lean" <<'LEANEOF'
import TwoWindow
example (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : Erdos30.SidonMarks A) (hcov : Erdos30.Covers A L)
    (hspan : 205 ≤ S) (hwin : Erdos30.IsWindow (S + 1) L)
    (h12 : Erdos30.NoCover12 48) : False :=
  Erdos30.no_binding_span_ge_205 A S L hA h0 hS hcard hsidon hcov hspan hwin h12
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw_pos1.lean" > "$OUT/tw_pos1.log" 2>&1 \
  || fail "P2: no_binding_span_ge_205 signature probe failed"

# P3: no_binding_span_ge_205_ends applies at its exact published signature.
cat > "$OUT/tw_pos2.lean" <<'LEANEOF'
import TwoWindow
example (A : Finset ℕ) (S L : ℕ) (hA : A.Nonempty)
    (h0 : 0 ∈ A) (hS : A.max' hA = S) (hcard : A.card = 13)
    (hsidon : Erdos30.SidonMarks A) (hcov : Erdos30.Covers A L)
    (hspan : 205 ≤ S) (hwin : Erdos30.IsWindow (S + 1) L) (h3L : 3 * L < S)
    (ha2 : 2 ≤ (Erdos30.leftPart A L).card)
    (hb2 : 2 ≤ (Erdos30.rightPart A S L).card) : False :=
  Erdos30.no_binding_span_ge_205_ends A S L hA h0 hS hcard hsidon hcov hspan hwin h3L ha2 hb2
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw_pos2.lean" > "$OUT/tw_pos2.log" 2>&1 \
  || fail "P3: no_binding_span_ge_205_ends signature probe failed"

# P4: the covering-witness regression data is real: 12 marks, not Sidon, covers 1..48.
cat > "$OUT/tw_pos3.lean" <<'LEANEOF'
import TwoWindow
example : Erdos30.coveringWitness12.card = 12 ∧
    ¬ Erdos30.SidonMarks Erdos30.coveringWitness12 ∧
    Erdos30.Covers Erdos30.coveringWitness12 48 :=
  ⟨Erdos30.coveringWitness12_card, Erdos30.coveringWitness12_notSidon,
    Erdos30.covers_coveringWitness12⟩
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw_pos3.lean" > "$OUT/tw_pos3.log" 2>&1 \
  || fail "P4: covering-witness regression probe failed"

# P5: the sub-threshold instance is real — every hypothesis of
# no_binding_span_ge_205 except the span bound holds at the census record
# span 137 (13 Sidon marks covering 1..42, IsWindow 138 42).
cat > "$OUT/tw_facts.lean" <<'LEANEOF'
import TwoWindow
def RA : Finset ℕ := {0, 2, 26, 60, 81, 92, 95, 99, 100, 112, 122, 128, 137}
example : RA.Nonempty := ⟨0, by decide⟩
example : 0 ∈ RA := by decide
example : RA.max' ⟨0, by decide⟩ = 137 := by decide
example : RA.card = 13 := by decide
example : Erdos30.SidonMarks RA := by unfold Erdos30.SidonMarks; decide
example : Erdos30.Covers RA 42 := by
  intro v hv1 hv2
  interval_cases v
  all_goals (unfold Erdos30.Realises; decide)
example : Erdos30.IsWindow (137 + 1) 42 := by unfold Erdos30.IsWindow; decide
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw_facts.lean" > "$OUT/tw_facts.log" 2>&1 \
  || fail "P5: the sub-threshold record instance at span 137 failed to verify"

# ---- NEGATIVE breakers: each MUST fail, for the intended reason ----
# N1 (CountingBound, tightness): at span exactly C(3,2) = 3 the bound is tight
# ({0,1,3} is Sidon), so False is not derivable; the attempted omega must fail.
cat > "$OUT/cb_neg.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (h : Erdos30.SidonMarks A)
    (hcard : A.card = 3) (hspan : A.max' hA - A.min' hA = 3) : False := by
  have h1 := Erdos30.span_ge_choose_two A hA h
  rw [hcard] at h1
  have h3 : (3 : ℕ).choose 2 = 3 := by decide
  rw [h3] at h1
  omega
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/cb_neg.lean" > "$OUT/cb_neg.log" 2>&1; then
  fail "N1: False derived at span = C(3,2) — the counting bound would be off by one"
fi
neg_reject_check "$OUT/cb_neg.log" N1

# N2 (TwoWindow, vacuity guard): at the census record span 137 < 205 every
# hypothesis except the span bound holds, so False must be unprovable; the
# only failure point must be the span argument itself.
cat > "$OUT/tw_neg.lean" <<'LEANEOF'
import TwoWindow
def RA : Finset ℕ := {0, 2, 26, 60, 81, 92, 95, 99, 100, 112, 122, 128, 137}
example (h12 : Erdos30.NoCover12 48) : False :=
  Erdos30.no_binding_span_ge_205 RA 137 42 ⟨0, by decide⟩ (by decide)
    (by decide) (by decide) (by unfold Erdos30.SidonMarks; decide)
    (by intro v hv1 hv2; interval_cases v; all_goals (unfold Erdos30.Realises; decide))
    (show 205 ≤ 137 by omega)
    (by unfold Erdos30.IsWindow; decide) h12
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tw_neg.lean" > "$OUT/tw_neg.log" 2>&1; then
  fail "N2: False derived at span 137 — the exclusion fired below its threshold"
fi
neg_reject_check "$OUT/tw_neg.log" N2

python3 receipts/validation_v2.py > "$OUT/validation.out" || fail "finite validation failed"
diff -u receipts/validation_v2.out "$OUT/validation.out" || fail "finite validation differs"

# N3: the 322-row census check, regenerated from scratch and compared. Scope: the census subset only.
python3 receipts/census_322_rows.py > "$OUT/census.out" 2>&1 \
  || fail "322-row census check failed"
diff -u receipts/census_322_rows.out "$OUT/census.out" \
  || fail "322-row census output differs from receipts/census_322_rows.out"
rm -rf "$OUT"
echo "REPLAY PASS: both modules green (exact axiom allowlist); 5 positive probes compiled; 2 negative breakers rejected at the intended step; 322-row census check reproduced."
exit 0
