#!/usr/bin/env bash
# SCRIPT: run_rules.sh
# Run every tools/checks/rules/rule_*.py of the BASE branch against a pull request head, plus the PR-body check.
# Usage: PR_BODY="<body>" bash run_rules.sh <base-ref> [<head-ref>]      (the workflow reads this file from the base too)
# Exit 0 only if every rule that exists on the base ran and printed its PASS line. Three outcomes, all logged:
#   SKIP  the base has no tools/checks/rules/ (or no rule_*.py in it) yet: printed as 'SKIP: ...', exit stays 0.
#   FAIL  any rule exits non-zero, reports FAIL, omits or duplicates the final rule PASS record,
#         cannot be loaded (syntax error, missing import), or the rules cannot be extracted from the base.
#   Any git/tar error (bad base ref, broken archive) stops the script with that error: nothing is ignored.
set -euo pipefail
BASE=${1:?usage: run_rules.sh <base-ref> [<head-ref>]}
HEAD=${2:-HEAD}
tmp=$(mktemp -d "${RUNNER_TEMP:-${TMPDIR:-/tmp}}/base-rules.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
rules="$tmp/rules"
mkdir "$rules"
status=0; ran=0

# git exits non-zero for an unknown ref, so a bad base stops here (set -e); an empty listing means 'no directory yet'.
listing=$(git ls-tree --name-only "$BASE" -- tools/checks/rules/)
if [ -z "$listing" ]; then
  echo "SKIP: no tools/checks/rules/ on $BASE yet; no extra rules to run"
else
  git archive "$BASE" tools/checks/rules | tar -x -C "$rules" --strip-components=3
  # R15 and Atlas use one packet reader. Never load it from the candidate checkout.
  parser=tools/checks/atlas/atlas_gate.py
  entry=$(git ls-tree "$BASE" -- "$parser")
  if [ -n "$entry" ]; then
    git show "$BASE:$parser" > "$rules/atlas_gate.py"
  fi
  shopt -s nullglob
  for r in "$rules"/rule_*.py; do
    ran=$((ran + 1))
    # The established rule labels are not always the filename stem.
    # Bind both number and label in the trusted base, never in candidate data.
    case "${r##*/}" in
      rule_no_review_status.py) expected='R11 no-review-status' ;;
      rule_through_l.py)        expected='R12 claim-matches-receipt' ;;
      rule_folder_manifest.py)  expected='R13 folder-manifest' ;;
      rule_script_header.py)    expected='R14 script-header' ;;
      rule_grade_line.py)       expected='R15 one-grade-vocabulary' ;;
      rule_control_section.py)  expected='R16 control-is-stated' ;;
      *)                        expected='' ;;
    esac
    rc=0
    PYTHONPATH="$rules" python3 "$r" "$BASE" "$HEAD" > "$tmp/out" 2> "$tmp/err" || rc=$?
    cat "$tmp/out"
    cat "$tmp/err" >&2
    # _lib.run emits zero or more WARN records followed by one named PASS.
    # The protocol uses stdout only. Unreported errors may still exit zero.
    if [ "$rc" -ne 0 ]; then
      echo "::error::$(basename "$r") exited $rc"; status=1
    elif [ -s "$tmp/err" ]; then
      echo "::error::$(basename "$r") wrote to stderr despite exit 0"; status=1
    elif ! LC_ALL=C awk -v expected="$expected" '
      toupper($0) ~ /(^|[^[:alnum:]_])(FAIL(ED|URE|URES)?|TRACEBACK)([^[:alnum:]_]|$)/ { bad=1 }
      {
        if (passed) bad=1
        if (expected != "" && $0 == (expected " PASS")) passed=1
        else if ($0 !~ /^WARN /) bad=1
      }
      /(^|[^[:alnum:]_])PASS([^[:alnum:]_]|$)/ { positives++ }
      END { exit (bad || !passed || positives != 1) }
    ' "$tmp/out"; then
      echo "::error::$(basename "$r") requires exactly one final registered PASS and no FAIL (expected: ${expected:-UNREGISTERED})"; status=1
    fi
  done
  [ "$ran" -gt 0 ] || echo "SKIP: tools/checks/rules/ on $BASE has no rule_*.py yet"
fi

entry=$(git ls-tree "$BASE" -- tools/checks/check_pr_body.py)
if [ -n "$entry" ]; then
  git show "$BASE:tools/checks/check_pr_body.py" > "$tmp/check_pr_body.py"
  rc=0
  PR_BODY="${PR_BODY-}" python3 "$tmp/check_pr_body.py" > "$tmp/body.out" 2> "$tmp/body.err" || rc=$?
  cat "$tmp/body.out"
  cat "$tmp/body.err" >&2
  # R17 has a single-line protocol. A silent checker or a message about success
  # cannot waive the author requirement, even when its process exits zero.
  printf '%s\n' 'R17 author-line PASS' > "$tmp/body.ok"
  if [ "$rc" -ne 0 ] || [ -s "$tmp/body.err" ] || ! cmp -s "$tmp/body.ok" "$tmp/body.out"; then
    echo "::error::R17 author-line requires exit 0 and the exact success record (exit $rc)"
    status=1
  fi
else
  echo "SKIP: no tools/checks/check_pr_body.py on $BASE yet; PR body not checked"
fi
exit "$status"
