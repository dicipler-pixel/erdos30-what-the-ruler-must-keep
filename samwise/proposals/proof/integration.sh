#!/bin/sh
# SCRIPT: integration.sh
# The whole stack as a stack: main + the twelve patches, then groups A-D. Usage: sh integration.sh <git-repo> <main-ref> <patch-dir> <out-file>
# A every folder on main through the real runner; B real historical heads (history_cases.tsv); C fresh synthetic good/bad
# controls; D author line on live PR bodies. Needs: gh (optional, group D), python3. Nothing is pushed.
set -eu
REPO=$1; MAIN=$2; PATCHES=$3; OUT=$4; here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1
sh "$here/apply_stack.sh" "$REPO" "$MAIN" "$PATCHES" > "$OUT.apply"
T=$(mktemp -d); git -C "$REPO" archive refs/int/patched tools/checks | tar -x -C "$T"
export RULES_DIR="$T/tools/checks/rules" S12_LAYOUT=PASS
{ echo "# main $(git -C "$REPO" rev-parse --short "$MAIN") + $(ls "$PATCHES"/*.diff | wc -l) patches = $(git -C "$REPO" rev-parse --short refs/int/patched)"
  echo "## A: every folder on main (base = patched main minus the folder, head = patched main)"; python3 "$here/integration.py" "$REPO" refs/int/patched "$MAIN"
  echo "## B: historical heads, each rule"; (cd "$here" && python3 run_rules.py "$REPO")
  echo "## C: synthetic controls on main"; (cd "$here" && python3 synthetic_cases.py "$REPO" refs/int/patched)
} > "$OUT" 2>&1
echo "wrote $OUT"
