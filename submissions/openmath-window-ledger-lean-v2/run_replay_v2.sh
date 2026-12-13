#!/usr/bin/env bash
# SCRIPT: run_replay_v2.sh
set -euo pipefail
cd -- "$(dirname -- "$0")"
out=$(mktemp -d)
trap 'rm -rf -- "$out"' EXIT
sha256sum -c --quiet SHA256SUMS
python3 generate_headers.py > "$out/headers.tsv"
cmp HEADER_MANIFEST.tsv "$out/headers.tsv"
python3 verify_theoremD.py record_witnesses.txt > "$out/theoremD.log"
cmp receipts/verify_theoremD.log "$out/theoremD.log"
echo 'PASS 13 header records, 22812 numerical cases'
case "${1:-all}" in
  numeric) echo 'Lean not run'; exit 0 ;;
  all) ;;
  *) echo 'use numeric or all' >&2; exit 2 ;;
esac
unset LEAN_PATH
LEAN_PATH=$(lake env printenv LEAN_PATH)
test -n "$LEAN_PATH"
export LEAN_PATH="$out:$LEAN_PATH"
[[ "$(lean --version)" == "Lean (version 4.35.0,"* ]]
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = 1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa
sha256sum -c --quiet SHA256SUMS
for m in Bands Bridge Constants FlatSpectra Foundation K2 KillArithmetic LagDeficit M4Check SixPhase TheoremA TheoremD lemma2prime; do
  lean -j1 -DElab.async=false -o "$out/$m.olean" "$m.lean" > "$out/$m.log" 2>&1 || { cat "$out/$m.log" >&2; exit 1; }
  grep -E "depends on axioms|does not depend on any axioms" "$out/$m.log" > "$out/actual"
  grep -E "depends on axioms|does not depend on any axioms" "../openmath-coordinator-window-ledger-review/axioms/$m.axioms.txt" > "$out/expected"
  cmp "$out/actual" "$out/expected"
  if grep -F 'sorryAx' "$out/$m.log"; then exit 1; fi
  leanchecker --verbose "$m"
done
cp LagDeficit.lean "$out/negative.lean"
lines=$(wc -l < LagDeficit.lean)
cat >> "$out/negative.lean" <<'LEAN'

example : ¬ Monotone (LagDeficit.deficit {0, 1, 2}) :=
  LagDeficit.deficit_mono {0, 1, 2}
LEAN
rc=0
(cd "$out" && lean negative.lean) > "$out/bad.log" 2>&1 || rc=$?
test "$rc" = 1
test "$(grep -c 'error:' "$out/bad.log")" = 1
awk -F: -v n="$lines" '/error: [Tt]ype mismatch/ && $2+0 > n {ok=1} END {exit !ok}' "$out/bad.log"
echo 'PASS 13 exports and kernel replays, printed axioms and intended type mismatch'
