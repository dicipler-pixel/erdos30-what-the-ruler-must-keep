#!/bin/bash
# SCRIPT: REPLAY_MIRROR_PARITY
# Asserting replay: exits nonzero unless the module compiles inside the exact
# axiom allowlist (propext/Classical.choice/Quot.sound or fewer, no sorryAx),
# the module prints the principal theorems' axiom receipts, two positive
# probes compile (the span-form signature; the concrete self-mirror 3-mark
# instance), and the negative breaker FAILS at its type mismatch (the false
# IsSidon claim the principal theorem itself refutes — never an unknown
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
lean -o "$OUT/MirrorParity.olean" MirrorParity.lean > "$OUT/build.log" 2>&1 \
  || { cat "$OUT/build.log" >&2; fail "MirrorParity build failed"; }
diff -u receipts/MirrorParity.axioms.txt "$OUT/build.log" || fail "mirror axiom output changed"
LEAN_PATH="$OUT:$LEAN_PATH" leanchecker --verbose MirrorParity || fail "kernel replay failed"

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
grep -Eiq "unknown (identifier|constant)|unknownIdentifier|failed to synthesize" "$OUT/n1.log" && fail "N1: failed at name resolution, not mathematics"
# N2: the numeric mirror-parity control, regenerated from scratch and compared.
python3 receipts/MirrorParity_check.py > "$OUT/mirror_check.out" 2>&1 \
  || fail "numeric mirror-parity check failed"
diff -u receipts/MirrorParity_check.out "$OUT/mirror_check.out" \
  || fail "numeric mirror-parity output differs from receipts/MirrorParity_check.out"
[[ $(wc -l < "$OUT/build.log") == 17 ]] || fail "expected 17 axiom lines"
if grep -Ev "^'[^']+' depends on axioms: \[propext(, Classical\.choice)?(, Quot\.sound)?\]$" "$OUT/build.log"; then
  fail "unexpected axiom dependencies"
fi
echo "REPLAY PASS: build green inside the exact axiom allowlist; 2 positive probes compiled; the false claim rejected at its type mismatch; numeric mirror control reproduced."
exit 0
