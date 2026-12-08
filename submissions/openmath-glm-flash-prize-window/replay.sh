#!/bin/bash
# SCRIPT: REPLAY_PRIZE_WINDOW
# Asserting replay: exits nonzero unless the module compiles inside the exact
# axiom allowlist (propext/Classical.choice/Quot.sound or fewer, no sorryAx),
# the olean import prints the named theorems' axiom receipts, three positive
# probes compile (window_exists_unique and prize_window signatures; uniqueness
# bites concretely: InWindow 58 23 is excluded by census_caps + prizeU_eq +
# window_unique), and the negative breaker FAILS at its type mismatch (the
# false tie 81*2^3 = 4*3^4 cited against no_tie — never an unknown
# identifier). Generated logs stay in mktemp scratch; receipts are refreshed
# by explicit coordinator runs, never by this script.
set -u
cd "$(dirname "$0")"
OUT=$(mktemp -d) || exit 1
fail() { echo "REPLAY FAIL: $*" >&2; rm -rf "$OUT"; exit 1; }
command -v lean >/dev/null 2>&1 || fail "lean is not installed"

allowlist_check() {
  local log="$1" mod="$2"
  if grep "depends on axioms" "$log" | grep -vE "\[propext, Classical\.choice, Quot\.sound\]|\[propext, Quot\.sound\]|\[propext\]$|does not depend on any axioms" | grep -q .; then
    fail "$mod: axiom line outside the exact allowlist"
  fi
  if grep -q "sorryAx" "$log"; then fail "$mod: sorryAx present"; fi
  return 0
}

lean PrizeWindow.lean > "$OUT/build.log" 2>&1 || fail "PrizeWindow build failed (rc=$?)"
allowlist_check "$OUT/build.log" PrizeWindow
lean -o "$OUT/PrizeWindow.olean" PrizeWindow.lean 2>/dev/null || fail "olean build failed"
{ echo 'import PrizeWindow'
  echo '#print axioms Erdos30PrizeWindow.prize_window'
  echo '#print axioms Erdos30PrizeWindow.no_tie'
  echo '#print axioms Erdos30PrizeWindow.round_exists_unique'
  echo '#print axioms Erdos30PrizeWindow.prizeU_floor'; } > "$OUT/ax.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/ax.lean" > "$OUT/axioms.log" 2>&1 \
  || fail "axiom receipts check failed"
allowlist_check "$OUT/axioms.log" PrizeWindow-axioms

# P1: window_exists_unique applies at its exact published signature.
cat > "$OUT/p1.lean" <<'LEANEOF'
import PrizeWindow
example (N : ℕ) (hN : 1 ≤ N) :
    ∃! u : ℕ, 1 ≤ u ∧ Erdos30PrizeWindow.InWindow N u :=
  Erdos30PrizeWindow.window_exists_unique N hN
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p1.lean" > "$OUT/p1.log" 2>&1 \
  || fail "P1: window_exists_unique signature probe failed"

# P2: prize_window (the refereed window form) applies at its exact signature.
cat > "$OUT/p2.lean" <<'LEANEOF'
import PrizeWindow
example (N : ℕ) (hN : 1 ≤ N) :
    ∃! u : ℕ, 1 ≤ u ∧ (8 * u ^ 2 - 8 * u + 2) ^ 2 ≤ 81 * N ^ 3
      ∧ 81 * N ^ 3 < (8 * u ^ 2 + 8 * u + 2) ^ 2 :=
  Erdos30PrizeWindow.prize_window N hN
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p2.lean" > "$OUT/p2.log" 2>&1 \
  || fail "P2: prize_window signature probe failed"

# P3: uniqueness bites — a second window at N = 58 (u = 23 against the census
# value 22) is excluded by census_caps + prizeU_eq + window_unique.
cat > "$OUT/p3.lean" <<'LEANEOF'
import PrizeWindow
example (h23 : Erdos30PrizeWindow.InWindow 58 23) : False := by
  have hc := Erdos30PrizeWindow.census_caps.1
  have heq : Erdos30PrizeWindow.prizeU 58 = 23 :=
    Erdos30PrizeWindow.prizeU_eq (N := 58) (u := 23) (by norm_num) (by norm_num) h23
  rw [heq] at hc
  omega
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p3.lean" > "$OUT/p3.log" 2>&1 \
  || fail "P3: the uniqueness exclusion at N = 58 failed"

# N: the false tie the theorem excludes must be rejected AT ITS TYPE.
cat > "$OUT/n1.lean" <<'LEANEOF'
import PrizeWindow
example : 81 * 2 ^ 3 = 4 * 3 ^ 4 :=
  Erdos30PrizeWindow.no_tie 2 3 (by decide) (by decide)
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/n1.lean" > "$OUT/n1.log" 2>&1; then
  fail "N1: the false tie compiled — no_tie did not refute it"
fi
grep -q "error" "$OUT/n1.log" || fail "N1: no compile error recorded"
grep -qi "type mismatch" "$OUT/n1.log" || fail "N1: failed for an unintended reason (no type mismatch)"
grep -q "unknownIdentifier" "$OUT/n1.log" && fail "N1: failed at name resolution, not mathematics"
rm -rf "$OUT"
echo "REPLAY PASS: build green inside the exact axiom allowlist; 3 positive probes compiled; the false tie rejected at its type mismatch."
exit 0
