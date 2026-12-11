#!/usr/bin/env bash
# SCRIPT: replay.sh -- reproduce dependency counterexample and conditional Lean compilation.
set -euo pipefail
cd "$(dirname "$0")"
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
