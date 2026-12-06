#!/bin/sh
# SCRIPT: apply_all.sh
# Apply every proposal patch, in order, to a fresh detached worktree of main and run the full proof.
# Usage: sh apply_all.sh <git-repo> <proposals-dir> <out-dir>
set -eu
REPO=$1; PROP=$(cd "$2" && pwd); OUT=$3; mkdir -p "$OUT"; OUT=$(cd "$OUT" && pwd)
MAIN=$(git -C "$REPO" rev-parse origin/main)
WT=$(mktemp -d)/main-patched
git -C "$REPO" worktree add --detach "$WT" "$MAIN" >/dev/null
# original checker for the 'layout before' column
git -C "$REPO" show "$MAIN:tools/checks/check_branch_layout.py" > "$OUT/layout_main.py"
for d in 00-rules-runner W47-review-status-in-readme W48-claim-typed-not-derived W49-folder-without-manifest \
         W50-script-header-gaps W51-grade-vocabulary W52-control-denied-passes W53-author-line-unenforced \
         W54-template-edit-blocked W55-manifest-parse-crash W36-template-author-line W56-contributing-stale; do
  git -C "$WT" apply --check "$PROP/$d/patch.diff" && git -C "$WT" apply "$PROP/$d/patch.diff" && echo "applied $d"
done | tee "$OUT/apply.out"
export RULES_DIR="$WT/tools/checks/rules"
cp -r "$PROP/proof/." "$WT/proof_run/" 2>/dev/null || { mkdir -p "$WT/proof_run"; cp -r "$PROP/proof/." "$WT/proof_run/"; }
cd "$WT/proof_run"
python3 run_rules.py "$REPO" > "$OUT/history.out" 2>&1 || true
LAYOUT="$OUT/layout_main.py" python3 synthetic_cases.py "$REPO" > "$OUT/synthetic_layout_before.out" 2>&1 || true
S12_LAYOUT=PASS python3 synthetic_cases.py "$REPO" > "$OUT/synthetic_layout_after.out" 2>&1 || true
TREE="$WT" python3 test_runner_step.py "$REPO" > "$OUT/runner_step.out" 2>&1 || true
git -C "$REPO" worktree remove --force "$WT"
echo done
