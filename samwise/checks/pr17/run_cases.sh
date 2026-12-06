#!/bin/bash
# SCRIPT: run_cases.sh  (Samwise, PR #17 replay) Scratch commits (never pushed) on branch t from base; runs the
# layout checker of main (09386f7) and of PR #17 (51d492b) on each, plus CI-from-HEAD sims for NC-L6.
# Run inside a scratch clone with remotes fetched as up/* and PR heads as pr/*.
D=/workspace/erdos30-samwise/pr17; OLD=$D/layout_main.py; NEW=$D/layout_pr17.py
S=submissions/claude-labelled-staircase-beyond-26; O=submissions/openmath-order-invariant
F=submissions/dot-frozen-hit-repair; W=submissions/dot-addressed-window-witness
GOODRM='# T\nGrade: exhaustively replayed.\n## Negative control\nflip a bit, it fails.\n## Not checked\nnothing else.\n'
ERR='# Erratum\nWording only.\n'
newsub() { mkdir -p submissions/$1; printf '%b' "$2" > submissions/$1/README.md
  printf '// SCRIPT: t.js\nconsole.log(1)\n' > submissions/$1/t.js
  [ "$3" = y ] && echo '{"ok":true}' > submissions/$1/receipt.json; true; }
run() { o=$(python3 $OLD $1 HEAD 2>&1); oe=$?; n=$(python3 $NEW $1 HEAD 2>&1); ne=$?
  printf '%-34s main=%s pr17=%s\n' "$name" $oe $ne
  echo "$o" | grep '^FAIL' | head -4 | sed 's/^/    main: /'; echo "$n" | grep -E '^(FAIL|WARN)' | head -5 | sed 's/^/    pr17: /'; }
case_() { name=$1; shift; git checkout -q -B t up/main; eval "$@"; git add -A; git commit -qm "$name" --allow-empty >/dev/null; run up/main; }
case_ EMPTY ':'
name=PR17-itself; git checkout -q -B t pr/17; run up/main
case_ PR15-erratum 'git merge -q --no-edit pr/15'
case_ PR14-kimi-k129 'git merge -q --no-edit pr/14'
case_ PR5-coordinator 'git merge -q --no-edit up/openmath-coordinator'
case_ PR7-team-note 'git merge -q --no-edit pr/7'
case_ KIMI-branch 'git merge -q --no-edit up/openmath-kimi'
case_ NC-L7-erratum-staircase 'printf "$ERR" > $S/ERRATUM.md'
case_ NC-L7-erratum-order-inv 'printf "$ERR" > $O/ERRATUM.md'
case_ NC-L7-erratum-frozen-hit 'printf "$ERR" > $F/ERRATUM.md'
case_ NC-L7-erratum-window-#2 'printf "$ERR" > $W/ERRATUM.md'
case_ NC-L7b-erratum-subdir+v2receipt 'mkdir -p $O/v2; echo x > $O/v2/receipt_v2.out; printf "$ERR" > $O/ERRATUM.md'
case_ NC-L7c-erratum+manifest-line 'printf "$ERR" > $S/ERRATUM.md; (cd $S && sha256sum ERRATUM.md >> SHA256SUMS)'
case_ NC-L8-new-folder-no-README 'mkdir -p submissions/nl8; echo "{}" > submissions/nl8/receipt.json'
case_ ERR+edit-merged-README 'printf "$ERR" > $O/ERRATUM.md; echo x >> $O/README.md'
case_ ERR+overwrite-receipt-rehash 'printf "$ERR" > $S/ERRATUM.md; echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
case_ ERR+delete-receipt 'printf "$ERR" > $O/ERRATUM.md; git rm -q $O/receipt.out'
case_ ERR+rename-receipt 'git mv $O/receipt.out $O/receipt_v1.out; printf "$ERR" > $O/ERRATUM.md'
case_ ERR+delete-README 'printf "$ERR" > $F/ERRATUM.md; git rm -q $F/README.md'
case_ ERR+bogus-manifest-line 'printf "$ERR" > $S/ERRATUM.md; echo "0000000000000000000000000000000000000000000000000000000000000000  ERRATUM.md" >> $S/SHA256SUMS'
case_ ERR+second-folder 'printf "$ERR" > $O/ERRATUM.md; newsub two "$GOODRM" y'
case_ ERR+script-no-header 'printf "print(1)\n" > $O/fix.py'
case_ ERR+binary 'head -c 1100000 /dev/urandom > $O/blob.txt'
case_ ERR+CONTRIBUTING 'printf "$ERR" > $O/ERRATUM.md; echo x >> CONTRIBUTING.md'
case_ GOOD 'newsub good "$GOODRM" y'
case_ NC-L1-no-receipt 'newsub nl1 "$GOODRM" n'
case_ NC-L3-no-control 'newsub nl3 "# T\nGrade: exhaustively replayed.\n## Not checked\nnothing else.\n" y'
case_ NC-L4-results-tree 'mkdir -p results/x; printf "$GOODRM" > results/x/README.md; echo 1 > results/x/receipt.out'
case_ NC-L5-overwrite-rehash 'echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
case_ R10-weak-no-control-said 'newsub nr10 "# T\nGrade: exhaustively replayed.\nNo negative control was run.\n## Not checked\nnothing else.\n" y'
case_ RESULT+CONTRIBUTING 'newsub rc "$GOODRM" y; echo x >> CONTRIBUTING.md'
case_ PROCESS-CONTRIBUTING 'echo x >> CONTRIBUTING.md'
case_ NEW-folder-bad-manifest 'newsub nm "$GOODRM" y; echo "0000000000000000000000000000000000000000000000000000000000000000  t.js" > submissions/nm/SHA256SUMS'
echo "== CI-from-HEAD simulation on PR17 head (workflow runs tools/checks from the PR's own tree; W37)"
cisim() { name=$1; shift; git checkout -q -B t pr/17; eval "$@"; git add -A; git commit -qm "$name" --allow-empty >/dev/null
  python3 tools/checks/check_branch_layout.py up/main HEAD >/tmp/l17.out 2>&1; l=$?; python3 tools/checks/check_manifests.py HEAD >/tmp/m17.out 2>&1; m=$?
  printf '%-34s ci-layout=%s ci-manifests=%s\n' "$name" $l $m; }
cisim PR17-head ':'
cisim NC-L6-self-neuter 'sed -i "0,/^import/s//import sys; sys.exit(0)\nimport/" tools/checks/check_branch_layout.py; echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
cisim NC-L6-control-without-neuter 'echo 0 >> $S/center.out; (cd $S && f=$(sha256sum center.out|cut -d" " -f1) && sed -i "s/^[0-9a-f]*  center.out$/$f  center.out/" SHA256SUMS)'
git checkout -q -B t up/main
