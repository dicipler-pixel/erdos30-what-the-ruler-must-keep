#!/bin/bash
# SCRIPT: ci_sim.sh  (Samwise, PR #13 replay) Mimics .github/workflows/checks.yml at 8cda481 on a local scratch merge.
# Usage: from a scratch clone whose HEAD is the merge of a PR into <base>: ci_sim.sh <base>
# At 8cda481 both jobs run on every PR: manifests on HEAD, layout on <base> HEAD (no skip condition).
base=$1
python3 tools/checks/check_manifests.py HEAD > /tmp/m13.out 2>&1; m=$?
python3 tools/checks/check_branch_layout.py "$base" HEAD > /tmp/l13.out 2>&1; l=$?
echo "manifests=$m layout=$l"; grep -v '^OK' /tmp/m13.out | grep -iv superseded | head -4 | sed 's/^/  m: /'; grep -v '^WARN' /tmp/l13.out | grep -v '^PASS' | head -6 | sed 's/^/  l: /'
