#!/usr/bin/env bash
# SCRIPT: replay.sh -- reproduce dependency counterexample and conditional Lean compilation.
set -euo pipefail
cd "$(dirname "$0")"
# Required environment: Lean leanprover/lean4:v4.35.0 and already built
# Mathlib 1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa on LEAN_PATH.
actual_lean=$(lean --version)
case "$actual_lean" in
  "Lean (version 4.35.0,"*) ;;
  *) printf 'FAIL: Lean 4.35.0 required; got %s\n' "$actual_lean" >&2; exit 2 ;;
esac
printf '%s\n' 'Required pins: Lean 4.35.0; Mathlib 1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa.'
mkdir -p _build
python3 check_counterexample.py > _build/counterexample.out
cmp receipts/counterexample.out _build/counterexample.out
python3 check_parameters.py > _build/cap-arithmetic.out
cmp receipts/cap-arithmetic.out _build/cap-arithmetic.out
mkdir -p _build/evidence
cp src/TwoWindow.lean _build/evidence/TwoWindow.pr48.lean
( cd _build && lean evidence/TwoWindow.pr48.lean > pr48_compile.log 2>&1 )
cmp receipts/pr48_compile.log _build/pr48_compile.log
printf '%s\n' 'PASS: finite counterexample, exact window arithmetic, and conditional Lean compilation reproduced.'
