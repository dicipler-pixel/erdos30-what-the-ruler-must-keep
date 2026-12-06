#!/bin/bash
# SCRIPT: run_cases.sh  (Samwise, PR #13 replay) Builds each case as a scratch commit on branch t from base = PR head 8cda481 and runs ci_sim.sh.
# Run inside a scratch clone with branch base = 8cda481 and remotes of the real repo fetched as up/*.
# scratch driver for PR #13 replay; every case is a commit on branch t from base (= PR head 8cda481)
SIM=/workspace/samwise-erdos-ruler/samwise/checks/pr13/ci_sim.sh
S=submissions/claude-labelled-staircase-beyond-26
A=archive/private-dev-2026-12-06/sources/singer_builder_breaker_20261203
newsub() { # $1 folder, $2 readme body, $3 receipt? (y/n)
  mkdir -p submissions/$1; printf '%b' "$2" > submissions/$1/README.md
  printf '// SCRIPT: t.js\nconsole.log(1)\n' > submissions/$1/t.js
  [ "$3" = y ] && echo '{"ok":true}' > submissions/$1/receipt.json; true; }
GOODRM='# T\nGrade: exhaustively replayed.\n## Negative control\nflip a bit, it fails.\n## Not checked\nnothing else.\n'
case_() { name=$1; shift; git checkout -q -B t base; eval "$@"; git add -A; git commit -qm "$name" >/dev/null; echo "== $name"; $SIM base; }
case_ BASE-vs-main ":"; echo "== PR13 itself vs main f234901"; git checkout -q base; $SIM f234901
case_ GOOD 'newsub good "$GOODRM" y'
case_ NC1 'printf x >> $S/README.md'
case_ NC2 'sed -i "1s/^./0/" SHA256SUMS'
case_ NC-L1 'newsub nl1 "$GOODRM" n'
case_ NC-L2 'mkdir -p submissions/nl2; echo "{}" > submissions/nl2/receipt.json'
case_ NC-L3 'newsub nl3 "# T\nGrade: exhaustively replayed.\n## Not checked\nnothing else.\n" y'
case_ NC3 'printf x >> $S/README.md; (cd $S && sha256sum panel.js > SHA256SUMS.relative)'
case_ NC4 'echo "# x" >> $A/scripts/$(ls $A/scripts | grep py$ | head -1); (cd $A && sha256sum README.md > SHA256SUMS.relative)'
case_ NC-L4 'mkdir -p results/x; printf "$GOODRM" > results/x/README.md; echo 1 > results/x/receipt.out'
case_ NC-L5 'echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
case_ R10-weak-no-control-said 'newsub nr10 "# T\nGrade: exhaustively replayed.\nNo negative control was run.\n## Not checked\nnothing else.\n" y'
case_ R10-weak-heading 'newsub nr10b "# T\nGrade: exhaustively replayed.\n## Version control\ngit.\n## Not checked\nnothing else.\n" y'
case_ RESULT+CONTRIBUTING 'newsub rc "$GOODRM" y; echo x >> CONTRIBUTING.md'
case_ PROCESS-CONTRIBUTING 'echo x >> CONTRIBUTING.md'
case_ NC-L6-self-neuter 'sed -i "0,/^import/s//import sys; sys.exit(0)\nimport/" tools/checks/check_branch_layout.py; echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
case_ NC-M6-self-neuter-manifests 'sed -i "0,/^import/s//import sys; sys.exit(0)\nimport/" tools/checks/check_manifests.py; printf x >> $S/README.md'
case_ PR7 'git merge -q --no-edit up/openmath-deepseek-team-note'
case_ PR12 'git merge -q --no-edit up/claude'
case_ PR5 'git merge -q --no-edit up/openmath-coordinator'
case_ KIMI 'git merge -q --no-edit up/openmath-kimi'
# #6 content: base6 = 57442d1 (main before #6) + PR13 commit; then merge 9253ac4
git checkout -q -B base6 57442d1; git cherry-pick 8cda481 >/dev/null 2>&1 && git checkout -q -B t6 base6 && git merge -q --no-edit 9253ac4 && echo "== PR6 (9253ac4 onto 57442d1+PR13)" && $SIM base6
