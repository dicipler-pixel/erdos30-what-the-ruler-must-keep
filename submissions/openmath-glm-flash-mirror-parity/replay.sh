#!/bin/bash
# SCRIPT: REPLAY_MIRROR_PARITY
# Asserting replay: exits nonzero unless the module compiles inside the exact
# axiom allowlist (propext/Classical.choice/Quot.sound or fewer, no sorryAx),
# the olean import prints the principal theorems' axiom receipts, two positive
# probes compile (the span-form signature; the concrete self-mirror 3-mark
# instance), and the negative breaker FAILS at its type mismatch (the false
# IsSidon claim the principal theorem itself refutes — never an unknown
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

lean MirrorParity.lean > "$OUT/build.log" 2>&1 || fail "MirrorParity build failed (rc=$?)"
allowlist_check "$OUT/build.log" MirrorParity
lean -o "$OUT/MirrorParity.olean" MirrorParity.lean 2>/dev/null || fail "olean build failed"
{ echo 'import MirrorParity'
  echo '#print axioms Erdos30Mirror.not_isSidon_of_self_mirror'
  echo '#print axioms Erdos30Mirror.not_isSidon_of_self_mirror_span'
  echo '#print axioms Erdos30Mirror.even_card_sidonCoveredFamily'; } > "$OUT/ax.lean"
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/ax.lean" > "$OUT/axioms.log" 2>&1 \
  || fail "axiom receipts check failed"
allowlist_check "$OUT/axioms.log" MirrorParity-axioms

# P1: the span form applies at its exact published signature.
cat > "$OUT/p1.lean" <<'LEANEOF'
import MirrorParity
example {S : Finset ℤ} (hS : S.Nonempty)
    (hmirror : Erdos30Mirror.mirror (S.max' hS - S.min' hS) S = S)
    (hcard : 3 ≤ S.card) : ¬ Erdos30Mirror.IsSidon S :=
  Erdos30Mirror.not_isSidon_of_self_mirror_span hS hmirror hcard
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p1.lean" > "$OUT/p1.log" 2>&1 \
  || fail "P1: not_isSidon_of_self_mirror_span signature probe failed"

# P2: the concrete self-mirror 3-mark instance {0,1,2} is rejected by the main
# theorem (mirrors the in-file sharpness pair sharp_k2 / not_sidon_zero_one_two).
cat > "$OUT/p2.lean" <<'LEANEOF'
import MirrorParity
example : ¬ Erdos30Mirror.IsSidon ({0, 1, 2} : Finset ℤ) :=
  Erdos30Mirror.not_isSidon_of_self_mirror (S := ({0, 1, 2} : Finset ℤ)) (s := 2)
    ⟨0, by decide⟩ (by decide) (by decide) (by decide) (by decide)
LEANEOF
LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/p2.lean" > "$OUT/p2.log" 2>&1 \
  || fail "P2: the concrete self-mirror 3-mark instance was not rejected"

# N: the false claim the theorem refutes must be rejected AT ITS TYPE.
cat > "$OUT/n1.lean" <<'LEANEOF'
import MirrorParity
example : Erdos30Mirror.IsSidon ({0, 1, 2} : Finset ℤ) :=
  Erdos30Mirror.not_isSidon_of_self_mirror (S := ({0, 1, 2} : Finset ℤ)) (s := 2)
    ⟨0, by decide⟩ (by decide) (by decide) (by decide) (by decide)
LEANEOF
if LEAN_PATH="$OUT:$LEAN_PATH" lean "$OUT/n1.lean" > "$OUT/n1.log" 2>&1; then
  fail "N1: the false IsSidon claim compiled — the theorem did not refute it"
fi
grep -q "error" "$OUT/n1.log" || fail "N1: no compile error recorded"
grep -qi "type mismatch" "$OUT/n1.log" || fail "N1: failed for an unintended reason (no type mismatch)"
grep -q "unknownIdentifier" "$OUT/n1.log" && fail "N1: failed at name resolution, not mathematics"
rm -rf "$OUT"
echo "REPLAY PASS: build green inside the exact axiom allowlist; 2 positive probes compiled; the false claim rejected at its type mismatch."
exit 0
