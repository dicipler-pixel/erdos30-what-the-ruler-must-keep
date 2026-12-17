#!/bin/bash
# SCRIPT: REPLAY_COMPONENT_BUDGET
# Asserting replay: exits nonzero unless the module compiles inside the exact
# axiom allowlist (propext/Classical.choice/Quot.sound or fewer, no sorryAx),
# the olean import prints the two principal theorems' axiom receipts, two
# positive probes compile (component_budget and component_budget_gaps at
# their exact published signatures), and the negative breaker FAILS at its
# type mismatch (the theorem's conclusion is the budget inequality, not
# False — the expected-False cite must be rejected at the type, never at
# name resolution). Generated logs stay in mktemp scratch; receipts are
# refreshed by explicit coordinator runs, never by this script.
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
    fail "$mod: axiom line outside the exact allowlist"
  fi
  if grep -q "sorryAx" "$log"; then fail "$mod: sorryAx present"; fi
  return 0
}

lean ComponentBudget.lean > "$OUT/build.log" 2>&1 || fail "ComponentBudget build failed (rc=$?)"
allowlist_check "$OUT/build.log" ComponentBudget
lean -o "$OUT/ComponentBudget.olean" ComponentBudget.lean 2>/dev/null || fail "olean build failed"
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose ComponentBudget || fail "ComponentBudget kernel replay"
{ echo 'import ComponentBudget'
  echo '#print axioms ComponentBudget.component_budget'
  echo '#print axioms ComponentBudget.component_budget_gaps'; } > "$OUT/ax.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/ax.lean" > "$OUT/axioms.log" 2>&1 \
  || fail "axiom receipts check failed"
allowlist_check "$OUT/axioms.log" ComponentBudget-axioms

# P1: component_budget applies at its exact published signature.
cat > "$OUT/p1.lean" <<'LEANEOF'
import ComponentBudget
example {a : ℕ → ℕ} {k u N c : ℕ}
    (hmono : StrictMonoOn a (Set.Iio k)) (hsidon : ComponentBudget.IsSidonOn a k)
    (hrange : a (k - 1) < N)
    (hbind : ∀ d, 1 ≤ d → d ≤ u - 1 → ∃ i j, i < j ∧ j < k ∧ a j - a i = d)
    (hcomp : c = Fintype.card (ComponentBudget.closePairGraph a k u).ConnectedComponent) :
    (k - c + 1).choose 2 + (c - 1) * u + (c - 1).choose 2 ≤ N - 1 :=
  ComponentBudget.component_budget hmono hsidon hrange hbind hcomp
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p1.lean" > "$OUT/p1.log" 2>&1 \
  || fail "P1: component_budget signature probe failed"

# P2: component_budget_gaps applies at its exact published signature.
cat > "$OUT/p2.lean" <<'LEANEOF'
import ComponentBudget
example (a : ℕ → ℕ) (k u : ℕ)
    (hmono : StrictMonoOn a (Set.Iio k)) (hsidon : ComponentBudget.IsSidonOn a k) :
    (k - (ComponentBudget.longGapIdx a k u).card).choose 2
        + (ComponentBudget.longGapIdx a k u).card * u
        + (ComponentBudget.longGapIdx a k u).card.choose 2 ≤ a (k - 1) - a 0 :=
  ComponentBudget.component_budget_gaps a k u hmono hsidon
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p2.lean" > "$OUT/p2.log" 2>&1 \
  || fail "P2: component_budget_gaps signature probe failed"

# N: the theorem's conclusion is the budget inequality, NOT False — the
# expected-False cite must be rejected at its type.
cat > "$OUT/n1.lean" <<'LEANEOF'
import ComponentBudget
example {a : ℕ → ℕ} {k u N c : ℕ}
    (hmono : StrictMonoOn a (Set.Iio k)) (hsidon : ComponentBudget.IsSidonOn a k)
    (hrange : a (k - 1) < N)
    (hbind : ∀ d, 1 ≤ d → d ≤ u - 1 → ∃ i j, i < j ∧ j < k ∧ a j - a i = d)
    (hcomp : c = Fintype.card (ComponentBudget.closePairGraph a k u).ConnectedComponent) :
    False :=
  ComponentBudget.component_budget hmono hsidon hrange hbind hcomp
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/n1.lean" > "$OUT/n1.log" 2>&1; then
  fail "N1: the expected-False cite compiled — the conclusion is not the budget inequality"
fi
grep -q "error" "$OUT/n1.log" || fail "N1: no compile error recorded"
grep -qi "type mismatch" "$OUT/n1.log" || fail "N1: failed for an unintended reason (no type mismatch)"
grep -q "unknownIdentifier" "$OUT/n1.log" && fail "N1: failed at name resolution, not mathematics"
diff -u receipts/ComponentBudget.axioms.out "$OUT/axioms.log" || fail "principal axiom output changed"

# S2: the finite numeric receipt (nine four-block rows and the 181/182 boundary), regenerated and compared.
python3 receipts/numeric_replay_check.py > "$OUT/numeric.out" 2>&1 \
  || fail "finite numeric replay check failed"
diff -u receipts/numeric_replay_check.out "$OUT/numeric.out" \
  || fail "finite numeric output differs from receipts/numeric_replay_check.out"

rm -rf "$OUT"
echo "REPLAY PASS: build green inside the exact axiom allowlist; 2 positive probes compiled; the expected-False cite rejected at its type mismatch."
exit 0
