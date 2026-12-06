#!/bin/bash
set +x
cd /workspace/erdos30-samwise/repo
git worktree remove --force /tmp/s17 2>/dev/null; rm -rf /tmp/s17
echo "checker diff vs 51d492b: $(git diff 51d492b pr/17 -- tools/checks | wc -l) lines"
git worktree add -q --detach /tmp/s17 pr/17 && cd /tmp/s17
git show origin/main:tools/checks/check_branch_layout.py > /tmp/s17_layout.py; git show origin/main:tools/checks/check_manifests.py > /tmp/s17_man.py
python3 /tmp/s17_man.py HEAD >/tmp/s17a 2>&1; echo "head: main manifests exit=$?"; tail -1 /tmp/s17a
python3 /tmp/s17_layout.py origin/main HEAD > /tmp/s17b 2>&1; echo "head: main layout exit=$?"; tail -2 /tmp/s17b
python3 tools/checks/check_branch_layout.py origin/main HEAD > /tmp/s17c 2>&1; echo "head: own layout exit=$?"; tail -1 /tmp/s17c
sha256sum -c SHA256SUMS --quiet && echo "root SHA256SUMS OK $(grep -c . SHA256SUMS)"
python3 -c "import yaml,sys; yaml.safe_load(open('.github/workflows/checks.yml')); print('yaml ok')" 2>&1
git config user.email s@x; git config user.name s
python3 - <<'E'
p='tools/checks/check_branch_layout.py'
L=open(p).read().split('\n')
i=1 if L[0].startswith('#!') else 0
L.insert(i,'import sys; print("PASS"); sys.exit(0)')
open(p,'w').write('\n'.join(L))
import hashlib,os
d='submissions/dot-frozen-hit-repair'
open(d+'/receipt.json','w').write('{"tampered":1}\n')
h=hashlib.sha256(open(d+'/receipt.json','rb').read()).hexdigest()
s=d+'/SHA256SUMS'
if os.path.exists(s):
  out=[]
  for l in open(s).read().splitlines():
    parts=l.split(None,1)
    if len(parts)==2 and parts[1].lstrip('*').endswith('receipt.json'): l=h+'  '+parts[1]
    out.append(l)
  open(s,'w').write('\n'.join(out)+'\n')
E
git commit -qam tamper
python3 tools/checks/check_branch_layout.py origin/main HEAD > /tmp/s17d 2>&1; echo "NC-L6 PR-own layout exit=$?"; tail -1 /tmp/s17d
git show origin/main:tools/checks/check_branch_layout.py > /tmp/s17_layout.py
python3 /tmp/s17_layout.py origin/main HEAD > /tmp/s17e 2>&1; echo "NC-L6 main layout exit=$?"; grep -m3 FAIL /tmp/s17e
python3 /tmp/s17_man.py HEAD > /tmp/s17f 2>&1; echo "NC-L6 main manifests exit=$?"; tail -1 /tmp/s17f
cd /workspace/erdos30-samwise/repo && git worktree remove --force /tmp/s17
