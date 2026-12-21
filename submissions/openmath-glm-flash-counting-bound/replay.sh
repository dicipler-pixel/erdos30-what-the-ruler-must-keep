#!/bin/bash
# SCRIPT: REPLAY_COUNTING_BOUND
# Asserting standalone replay for the CountingBound half of PR #53.
set -u
cd "$(dirname "$0")" || exit 1
OUT=$(mktemp -d "${TMPDIR:-$PWD}/counting-bound-replay.XXXXXX") || exit 1
trap 'rm -rf "$OUT"' EXIT
fail() { echo "REPLAY FAIL: $*" >&2; exit 1; }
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
  local log="$1"
  if grep "depends on axioms" "$log" | grep -vE "\[propext, Classical\.choice, Quot\.sound\]|\[propext, Quot\.sound\]|\[propext\]$|does not depend on any axioms" | grep -q .; then
    fail "axiom line outside the exact allowlist (propext/Classical.choice/Quot.sound or fewer)"
  fi
  if grep -q "sorryAx" "$log"; then fail "sorryAx present"; fi
}

lean CountingBound.lean > "$OUT/CountingBound.build.log" 2>&1 || fail "CountingBound build failed"
allowlist_check "$OUT/CountingBound.build.log"
grep "^'Erdos30[.].*' depends on axioms:" "$OUT/CountingBound.build.log" > "$OUT/CountingBound.axioms" \
  || fail "missing CountingBound axiom output"
diff -u receipts/CountingBound.axioms.txt "$OUT/CountingBound.axioms" \
  || fail "seven-query axiom receipt differs"

lean -o "$OUT/CountingBound.olean" CountingBound.lean > "$OUT/CountingBound.olean.log" 2>&1 \
  || fail "CountingBound olean build failed"
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose CountingBound > "$OUT/leanchecker.log" 2>&1 \
  || fail "CountingBound standalone kernel replay"
cat > "$OUT/principal.lean" <<'LEANEOF'
import CountingBound
#print axioms Erdos30.span_ge_choose_two
#print axioms Erdos30.cover_le_choose_two
#print axioms Erdos30.span_ge_78
#print axioms Erdos30.cover_le_78
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/principal.lean" > "$OUT/principal.ax.out" 2>&1 \
  || fail "principal-theorem axiom check"
allowlist_check "$OUT/principal.ax.out"
diff -u receipts/PrincipalTheorems.axioms.out "$OUT/principal.ax.out" \
  || fail "four-principal-theorem axiom receipt differs"

# P1: the span bound rejects span 2 < C(3,2).
cat > "$OUT/span_positive.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (h : Erdos30.SidonMarks A)
    (hcard : A.card = 3) (hspan : A.max' hA - A.min' hA = 2) : False := by
  have h1 := Erdos30.span_ge_choose_two A hA h
  rw [hcard] at h1
  have h3 : (3 : ℕ).choose 2 = 3 := by decide
  rw [h3] at h1
  omega
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/span_positive.lean" > "$OUT/span_positive.log" 2>&1 \
  || fail "P1: span_ge_choose_two did not reject span 2 at three marks"

# P2: the covering form rejects L = 4 > C(3,2).
cat > "$OUT/cover_positive.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (h : Erdos30.SidonMarks A) (hcard : A.card = 3)
    (hcover : ∀ v, 1 ≤ v → v ≤ 4 → v ∈ Erdos30.diffSet A) : False := by
  have h1 := Erdos30.cover_le_choose_two A h 4 hcover
  rw [hcard] at h1
  have h3 : (3 : ℕ).choose 2 = 3 := by decide
  rw [h3] at h1
  omega
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/cover_positive.lean" > "$OUT/cover_positive.log" 2>&1 \
  || fail "P2: cover_le_choose_two did not reject L = 4 at three marks"

# P3/P4: both 13-mark corollaries apply at their exact published signatures.
cat > "$OUT/corollaries_positive.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (hcard : A.card = 13)
    (h : Erdos30.SidonMarks A) : 78 ≤ A.max' hA - A.min' hA :=
  Erdos30.span_ge_78 A hA hcard h
example (A : Finset ℕ) (hcard : A.card = 13) (h : Erdos30.SidonMarks A) (L : ℕ)
    (hcover : ∀ v, 1 ≤ v → v ≤ L → v ∈ Erdos30.diffSet A) : L ≤ 78 :=
  Erdos30.cover_le_78 A hcard h L hcover
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/corollaries_positive.lean" > "$OUT/corollaries_positive.log" 2>&1 \
  || fail "P3/P4: a 13-mark corollary signature probe failed"

# N1: at the tight span C(3,2) = 3 this derivation of False must fail in omega.
cat > "$OUT/tight_negative.lean" <<'LEANEOF'
import CountingBound
example (A : Finset ℕ) (hA : A.Nonempty) (h : Erdos30.SidonMarks A)
    (hcard : A.card = 3) (hspan : A.max' hA - A.min' hA = 3) : False := by
  have h1 := Erdos30.span_ge_choose_two A hA h
  rw [hcard] at h1
  have h3 : (3 : ℕ).choose 2 = 3 := by decide
  rw [h3] at h1
  omega
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/tight_negative.lean" > "$OUT/tight_negative.log" 2>&1; then
  fail "N1: False derived at the tight span C(3,2)"
fi
grep -q "error" "$OUT/tight_negative.log" || fail "N1: no error recorded"
grep -q "could not prove" "$OUT/tight_negative.log" \
  || fail "N1: failed for an unintended reason (no derivation failure)"
if grep -q "unknownIdentifier" "$OUT/tight_negative.log"; then
  fail "N1: failed at name resolution, not mathematics"
fi
if grep -qi "sorryAx" "$OUT/tight_negative.log"; then fail "N1: sorryAx in breaker"; fi

echo "REPLAY PASS: CountingBound green (exact axiom allowlist); standalone kernel replay; 4 positive probes compiled; tight-span negative breaker rejected at the intended step."
exit 0
