#!/usr/bin/env bash
# SCRIPT: test_run_rules.sh
# Control for run_rules.sh: builds throwaway repositories whose base branch holds good, failing, broken and silent
# rules, and checks the runner's exit code and its logged SKIP. Run from the repository root:
#   bash tools/checks/test_run_rules.sh        (also run by the 'runner-control' job of .github/workflows/checks.yml)
set -uo pipefail
here=$(cd "$(dirname "$0")" && pwd)
runner="$here/run_rules.sh"; lib="$here/rules/_lib.py"
[ -f "$runner" ] && [ -f "$lib" ] || { echo "FAIL: run_rules.sh or rules/_lib.py missing next to this script"; exit 1; }
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
mkdir -p "$work/rt" || exit 1
bad=0
newrepo() {  # newrepo <dir> : empty repo with one commit on main
  rm -rf "$1"; git init -q "$1"; git -C "$1" config user.email t@t; git -C "$1" config user.name t
  echo x > "$1/f"; git -C "$1" add -A; git -C "$1" commit -qm base; git -C "$1" branch -M main
}
withrule() {  # withrule <dir> <name> <python body>: add tools/checks/rules/<name> (+ _lib.py) and commit on main
  mkdir -p "$1/tools/checks/rules"; cp "$lib" "$1/tools/checks/rules/_lib.py"
  printf '%s\n' "$3" > "$1/tools/checks/rules/$2"; git -C "$1" add -A; git -C "$1" commit -qm "rule $2"
}
expect() {  # expect <label> <want: 0|nonzero> <pattern or ''> <dir> <base-ref>
  local out rc=0
  out=$(cd "$4" && RUNNER_TEMP="$work/rt" PR_BODY="Author: samwise" bash "$runner" "$5" HEAD 2>&1) || rc=$?
  local ok=1
  if [ "$2" = 0 ] && [ "$rc" -ne 0 ]; then ok=0; fi
  if [ "$2" = nonzero ] && [ "$rc" -eq 0 ]; then ok=0; fi
  if [ -n "$3" ] && ! printf '%s' "$out" | grep -q -- "$3"; then ok=0; fi
  if [ "$ok" = 1 ]; then echo "ok   $1 (exit $rc)"; else echo "FAIL $1 (exit $rc, wanted $2, pattern '$3')"; printf '%s\n' "$out" | tail -n 6; bad=1; fi
}
GOOD='import sys
from _lib import run
def rule(c):
    return []
run("R11 no-review-status", rule)'
FAILING='from _lib import run
def rule(c):
    yield "FAIL", "planted failure"
run("R99 failing-rule", rule)'
SYNTAX='from _lib import run
def rule(c:
    return []'
BADIMPORT='import module_that_does_not_exist
print("R99 never PASS")'
SILENT='import sys
sys.exit(0)'

d="$work/a"; newrepo "$d"
expect "base has no rules directory: logged SKIP, exit 0" 0 "SKIP: no tools/checks/rules/" "$d" main
withrule "$d" rule_no_review_status.py "$GOOD"
expect "good rule runs and passes" 0 "R11 no-review-status PASS" "$d" main
d="$work/b"; newrepo "$d"; withrule "$d" rule_fail.py "$FAILING"
expect "rule that reports FAIL fails the job" nonzero "R99 failing-rule" "$d" main
d="$work/c"; newrepo "$d"; withrule "$d" rule_syntax.py "$SYNTAX"
expect "broken rule (syntax error) fails the job" nonzero "rule_syntax.py exited" "$d" main
d="$work/e"; newrepo "$d"; withrule "$d" rule_import.py "$BADIMPORT"
expect "rule that cannot load (missing import) fails the job" nonzero "rule_import.py exited" "$d" main
d="$work/f"; newrepo "$d"; withrule "$d" rule_silent.py "$SILENT"
expect "rule that exits 0 without a PASS line fails the job" nonzero "requires exactly one" "$d" main
d="$work/protocol"; newrepo "$d"
rulecase() {
  withrule "$d" rule_no_review_status.py "$3"
  expect "$1" "$2" "$4" "$d" main
}
error="::error::rule_no_review_status.py"
rulecase "warning then pass" 0 'print("WARN R11 no-review-status: caution\nR11 no-review-status PASS")' 'R11 no-review-status PASS'
rulecase "warning only" nonzero 'print("WARN R11 no-review-status: caution")' "$error"
rulecase "duplicate" nonzero 'print("R11 no-review-status PASS\nR11 no-review-status PASS")' "$error"
rulecase "contradiction" nonzero 'print("FAIL R11 no-review-status: rejected\nR11 no-review-status PASS")' "$error"
rulecase "failure in warning" nonzero 'print("WARN R11 no-review-status: [FAIL]\nR11 no-review-status PASS")' "$error"
rulecase "stderr failure" nonzero 'import sys; print("FAIL",file=sys.stderr); print("R11 no-review-status PASS")' "$error"
rulecase "stderr FAILED with zero exit" nonzero 'import sys; print("FAILED",file=sys.stderr); print("R11 no-review-status PASS")' "$error"
rulecase "stderr Traceback with zero exit" nonzero 'import sys; print("Traceback (most recent call last):",file=sys.stderr); print("R11 no-review-status PASS")' "$error"
rulecase "stdout warning with failure" nonzero 'print("WARN R11 no-review-status: FAILED\nR11 no-review-status PASS")' "$error"
rulecase "stderr only" nonzero 'import sys; print("R11 no-review-status PASS",file=sys.stderr)' "$error"
rulecase "nonzero after success" nonzero 'print("R11 no-review-status PASS"); raise SystemExit(2)' "$error"
rulecase "unrelated suffix" nonzero 'print("did not PASS")' "$error"
rulecase "trailing warning" nonzero 'print("R11 no-review-status PASS\nWARN R11 no-review-status: caution")' "$error"
rulecase "wrong rule" nonzero 'print("R12 other PASS")' "$error"
rulecase "valid sibling record" nonzero 'print("R12 claim-matches-receipt PASS")' "$error"
rulecase "wrong number" nonzero 'print("R12 no-review-status PASS")' "$error"
rulecase "wrong label" nonzero 'print("R11 other PASS")' "$error"
rulecase "case mismatch" nonzero 'print("R11 No-review-status PASS")' "$error"
rulecase "extra space" nonzero 'print("R11 no-review-status  PASS")' "$error"
d="$work/registered"; newrepo "$d"
withrule "$d" rule_no_review_status.py "$GOOD"
withrule "$d" rule_through_l.py 'print("R12 claim-matches-receipt PASS")'
withrule "$d" rule_folder_manifest.py 'print("R13 folder-manifest PASS")'
withrule "$d" rule_script_header.py 'print("R14 script-header PASS")'
withrule "$d" rule_grade_line.py 'print("R15 one-grade-vocabulary PASS")'
withrule "$d" rule_control_section.py 'print("R16 control-is-stated PASS")'
expect "all six registered files" 0 "R16 control-is-stated PASS" "$d" main
withrule "$d" rule_unknown.py "$GOOD"
expect "unregistered file cannot borrow PASS" nonzero "UNREGISTERED" "$d" main
d="$work/g"; newrepo "$d"; withrule "$d" rule_no_review_status.py "$GOOD"; withrule "$d" rule_syntax.py "$SYNTAX"
expect "one broken rule among good ones still fails" nonzero "R11 no-review-status PASS" "$d" main
d="$work/h"; newrepo "$d"; withrule "$d" rule_no_review_status.py "$GOOD"
expect "extraction error (unknown base ref) fails the job" nonzero "" "$d" no-such-ref
d="$work/i"; newrepo "$d"; mkdir -p "$d/tools/checks/rules"; cp "$lib" "$d/tools/checks/rules/_lib.py"; git -C "$d" add -A; git -C "$d" commit -qm lib
expect "rules directory with no rule_*.py: logged SKIP, exit 0" 0 "has no rule_\*.py yet" "$d" main
# Keep the tree entry intact while making the referenced blob unavailable.
with_missing_blob() {
  mkdir -p "$1/tools/checks"
  printf 'print("must never run")\n' > "$1/$2"
  git -C "$1" add -A
  git -C "$1" commit -qm broken-object
  local blob
  blob=$(git -C "$1" rev-parse "HEAD:$2")
  rm "$1/.git/objects/${blob:0:2}/${blob:2}"
  [ -n "$(git -C "$1" ls-tree HEAD -- "$2")" ]
}
d="$work/j"; newrepo "$d"
with_missing_blob "$d" tools/checks/check_pr_body.py || exit 1
expect "tracked author checker with missing blob fails" nonzero "fatal:" "$d" main
d="$work/k"; newrepo "$d"
with_missing_blob "$d" tools/checks/run_rules.sh || exit 1
awk '/name: extra rules and PR-body check/{step=1} step && /^        run: \|/{body=1; next}
     body && /^          /{print substr($0, 11); next} body{exit}' \
  "$here/../../.github/workflows/checks.yml" > "$work/workflow.sh"
[ -s "$work/workflow.sh" ] || exit 1
mkdir -p "$work/workflow-temp"
if (cd "$d" && BASE=main RUNNER_TEMP="$work/workflow-temp" bash "$work/workflow.sh") > "$work/w.out" 2>&1 ||
   ! grep -q 'fatal:' "$work/w.out" || grep -q 'SKIP:' "$work/w.out"; then
  echo "FAIL workflow guard for tracked runner with missing blob"; cat "$work/w.out"; bad=1
else
  echo "ok   workflow guard for tracked runner with missing blob"
fi
d="$work/body"; newrepo "$d"
withrule "$d" rule_no_review_status.py "$GOOD"
expect "absent author checker is an explicit skip" 0 "SKIP: no tools/checks/check_pr_body.py" "$d" main
bodycase() {
  printf '%s' "$3" > "$d/tools/checks/check_pr_body.py"
  git -C "$d" add -A && git -C "$d" commit -qm "$1" || exit 1
  expect "$1" "$2" "$4" "$d" main
}
error="::error::R17"
bodycase "empty checker" nonzero '' "$error"
bodycase "failure exits zero" nonzero 'print("FAIL author line")' "$error"
bodycase "unrelated pass" nonzero 'print("R1 PASS")' "$error"
bodycase "contradictory success" nonzero 'print("FAIL\nR17 author-line PASS")' "$error"
bodycase "exact success but nonzero" nonzero 'print("R17 author-line PASS"); raise SystemExit(2)' "$error"
bodycase "stderr success only" nonzero 'import sys; print("R17 author-line PASS",file=sys.stderr)' "$error"
bodycase "exact success" 0 'print("R17 author-line PASS")' 'R17 author-line PASS'

# A changed checkout must never supply the grade parser used by a trusted rule.
d="$work/shared"; newrepo "$d"
withrule "$d" rule_grade_line.py 'from atlas_gate import tag
print(tag + " PASS")'
mkdir -p "$d/tools/checks/atlas"
echo 'tag="R15 one-grade-vocabulary"' > "$d/tools/checks/atlas/atlas_gate.py"
git -C "$d" add -A && git -C "$d" commit -qm "trusted parser" || exit 1
echo 'raise RuntimeError("wrong parser")' > "$d/tools/checks/atlas/atlas_gate.py"
expect "shared parser comes from the base" 0 "one-grade-vocabulary PASS" "$d" main
[ "$bad" = 0 ] && echo "PASS run_rules.sh control" || { echo "run_rules.sh control: failures above"; exit 1; }
