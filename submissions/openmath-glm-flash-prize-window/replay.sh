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
set -euo pipefail
export LC_ALL=C
cd "$(dirname "$0")"
OUT=$(mktemp -d)
trap 'rm -rf "$OUT"' EXIT
fail() { echo "REPLAY FAIL: $*" >&2; exit 1; }
sha256sum -c --quiet SHA256SUMS || fail "manifest mismatch"
command -v lake >/dev/null || fail "install Lean 4.35.0 with Lake"
unset LEAN_PATH
if ! LEAN_PATH=$(lake env printenv LEAN_PATH); then
  fail "cannot load pinned dependencies (run lake exe cache get)"
fi
export LEAN_PATH
[[ -n "$LEAN_PATH" ]] || fail "empty Lake search path"
[[ "$(lean --version)" == "Lean (version 4.35.0,"* ]] || fail "expected Lean 4.35.0"
[[ "$(git -C .lake/packages/mathlib rev-parse HEAD)" == 1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa ]] \
  || fail "wrong Mathlib revision"
sha256sum -c --quiet SHA256SUMS || fail "Lake changed the locked inputs"
lean -o "$OUT/PrizeWindow.olean" PrizeWindow.lean > "$OUT/build.log" 2>&1 \
  || { cat "$OUT/build.log" >&2; fail "PrizeWindow build failed"; }
[[ ! -s "$OUT/build.log" ]] || { cat "$OUT/build.log" >&2; fail "unexpected diagnostics"; }
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose PrizeWindow || fail "kernel replay failed"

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
  Erdos30PrizeWindow.no_tie 2 3 (by decide) ⟨1, by decide⟩
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/n1.lean" > "$OUT/n1.log" 2>&1; then
  fail "N1: the false tie compiled — no_tie did not refute it"
fi
grep -q "error" "$OUT/n1.log" || fail "N1: no compile error recorded"
grep -qi "type mismatch" "$OUT/n1.log" || fail "N1: failed for an unintended reason (no type mismatch)"
grep -Eiq "unknown (identifier|constant)|unknownIdentifier|failed to synthesize" "$OUT/n1.log" && fail "N1: failed at name resolution, not mathematics"
# S1: the supplemental axiom receipt, regenerated for every exported theorem and compared.
{ echo 'import PrizeWindow'
  grep -oE '^theorem [A-Za-z0-9_]+' PrizeWindow.lean | awk '{print "#print axioms Erdos30PrizeWindow."$2}' | sort -u
} > "$OUT/axall.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/axall.lean" > "$OUT/axall.out" 2>&1 \
  || fail "supplemental axiom regeneration failed"
[[ $(wc -l < "$OUT/axall.out") == 38 ]] || fail "expected 38 axiom lines"
diff -u receipts/PrizeWindow.axioms.out "$OUT/axall.out" \
  || fail "regenerated axiom output differs from receipts/PrizeWindow.axioms.out"

# S2: the finite numeric window receipt, regenerated and compared (range N = 1..200000).
python3 receipts/window_check.py > "$OUT/window.out" 2>&1 \
  || fail "finite window check failed"
diff -u receipts/window_check.out "$OUT/window.out" \
  || fail "finite window output differs from receipts/window_check.out"

if grep -Ev "^'[^']+' depends on axioms: \[propext(, Classical\.choice)?(, Quot\.sound)?\]$" "$OUT/axall.out"; then
  fail "unexpected axiom dependencies"
fi
echo "REPLAY PASS: build green inside the exact axiom allowlist; 3 positive probes compiled; the false tie rejected at its type mismatch."
exit 0
