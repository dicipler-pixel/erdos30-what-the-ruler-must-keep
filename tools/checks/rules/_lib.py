# SCRIPT: _lib.py
"""Shared helpers for tools/checks/rules/rule_*.py. Each rule is run as:  python3 rule_X.py <base-ref> <head-ref>
It judges the pull request's head tree (and the diff from base), prints FAIL/WARN lines that name the fix,
and exits 1 on any FAIL. Every read goes through `git show` / `git ls-tree`: no PR code is ever executed."""
import os
import subprocess
import sys

def git(*a):
    r = subprocess.run(["git", *a], capture_output=True)
    if r.returncode:
        raise subprocess.CalledProcessError(r.returncode, a, r.stdout, r.stderr)
    return r.stdout

class Ctx:
    def __init__(self, base, head):
        self.base, self.head = base, head
        out = git("diff", "--name-status", "-z", "--no-renames", f"{base}...{head}")
        fields = out.split(b"\0")[:-1]
        self.changes = [(status.decode("ascii"), os.fsdecode(path))
                        for status, path in zip(fields[::2], fields[1::2], strict=True)]
    def added(self):
        return [p for s, p in self.changes if s == "A"]
    def touched(self):
        return [p for s, p in self.changes if s in ("A", "M")]
    def show(self, path, ref=None):
        try:
            return git("show", f"{ref or self.head}:{path}")
        except subprocess.CalledProcessError:
            return None
    def text(self, path, ref=None):
        b = self.show(path, ref)
        return None if b is None else b.decode("utf8", "replace")
    def tree(self, prefix="", ref=None):
        args = ["ls-tree", "-rz", "--name-only", ref or self.head]
        if prefix:
            args.extend(["--", prefix])
        return [os.fsdecode(path) for path in git(*args).split(b"\0")[:-1]]

def run(rule_id, fn):
    base, head = sys.argv[1], sys.argv[2]
    fails = 0
    for level, msg in fn(Ctx(base, head)):
        print(f"{level} {rule_id}: {msg}")
        fails += level == "FAIL"
    print(f"{rule_id} " + ("PASS" if not fails else f"{fails} failure(s)"))
    sys.exit(1 if fails else 0)
