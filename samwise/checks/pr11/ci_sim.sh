#!/bin/bash
# SCRIPT: ci_sim.sh  (Samwise, PR #11 replay) Mimics .github/workflows/checks.yml at 8b6edb8 on a local scratch merge.
# Usage: from a scratch clone whose HEAD is the merge of a PR into <base>: ci_sim.sh <base>
# mimic .github/workflows/checks.yml at 8b6edb8: $1 = base ref, HEAD = merge commit
base=$1
python3 tools/checks/check_manifests.py HEAD > /tmp/m.out; m=$?
if git diff --name-only --diff-filter=A "$base"...HEAD | grep -q '^submissions/'; then
  python3 tools/checks/check_branch_layout.py "$base" HEAD > /tmp/l.out; l=$?
else l=skip; fi
echo "manifests=$m layout=$l"; grep -v '^OK' /tmp/m.out | head -5; [ "$l" != skip ] && grep -v '^WARN' /tmp/l.out | head -8
