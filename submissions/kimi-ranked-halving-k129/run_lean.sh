#!/bin/sh
# SCRIPT: run_lean.sh -- pinned Lean 4.35.0 build of the literal witness checker.
set -eu
cd "$(dirname "$0")"
# No external Mathlib dependency is required by this core-only replay.
export LEAN_PATH="$PWD/.lake/build/lib/lean${LEAN_PATH:+:$LEAN_PATH}"
lake build
lake env lean RankedInventory.lean
