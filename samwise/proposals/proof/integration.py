# SCRIPT: integration.py
"""Integration test of the whole rule stack (REVIEW.md W69: a rule must ship with a fresh good control from current
main, and the stack must be tested as a stack). Usage: python3 integration.py <git-repo> <patched-ref> <main-ref>
<patched-ref> is a commit = main + the twelve patches applied in order (built by apply_stack.sh). Nothing is pushed.
Group A: every folder (and ERRATUM.md) on main, added back onto main-minus-it, through the REAL runner
         (run_rules.sh read from the base) plus the layout and manifest checkers of the patched base. All must PASS.
Prints one row per case; a row marked '<-- UNEXPECTED' is a surprise."""
import os, subprocess, sys, tempfile
repo, patched, main = os.path.abspath(sys.argv[1]), sys.argv[2], sys.argv[3]
def git(*a, env=None, inp=None):
    return subprocess.run(["git", "-C", repo, *a], capture_output=True, text=True, env=env, input=inp)
sha = lambda r: git("rev-parse", r).stdout.strip()
patched, main = sha(patched), sha(main)
def without(paths):
    idx = tempfile.mktemp()
    env = dict(os.environ, GIT_INDEX_FILE=idx, GIT_AUTHOR_NAME="s", GIT_AUTHOR_EMAIL="s@x", GIT_COMMITTER_NAME="s", GIT_COMMITTER_EMAIL="s@x")
    git("read-tree", patched, env=env)
    for p in paths:
        git("rm", "-r", "--cached", "-q", p, env=env)
    t = git("write-tree", env=env).stdout.strip()
    os.remove(idx)
    return git("commit-tree", t, "-p", patched, "-m", "base without " + ",".join(paths), env=env).stdout.strip()
tmp = tempfile.mkdtemp()
def checks(base, head):
    out = {}
    for name, f in (("layout", "check_branch_layout.py"), ("manifests", "check_manifests.py")):
        src = git("show", f"{base}:tools/checks/{f}").stdout
        open(f"{tmp}/{f}", "w").write(src)
        args = [base, head] if name == "layout" else [head]
        p = subprocess.run(["python3", f"{tmp}/{f}", *args], cwd=repo, capture_output=True, text=True)
        out[name] = "PASS" if p.returncode == 0 else "FAIL"
    rr = f"{tmp}/run_rules.sh"
    open(rr, "w").write(git("show", f"{base}:tools/checks/run_rules.sh").stdout)
    p = subprocess.run(["bash", rr, base, head], cwd=repo, capture_output=True, text=True,
                       env=dict(os.environ, RUNNER_TEMP=tmp + "/rt", PR_BODY="Author: samwise\n\nbody"))
    out["rules"] = "PASS" if p.returncode == 0 else "FAIL"
    fails = [l for l in (p.stdout + p.stderr).splitlines() if l.startswith("FAIL") or l.startswith("::error")]
    return out, fails
folders = sorted({"/".join(l.split("/")[:2]) for l in git("ls-tree", "-r", "--name-only", main, "submissions").stdout.splitlines() if l.count("/") >= 2})
cases = [(f, [f]) for f in folders] + [("ERRATUM.md of openmath-order-invariant", ["submissions/openmath-order-invariant/ERRATUM.md"])]
bad = 0
for label, paths in cases:
    out, fails = checks(without(paths), patched)
    ok = all(v == "PASS" for v in out.values())
    bad += not ok
    print(f"A  {label:62s} " + " ".join(f"{k}={v}" for k, v in out.items()) + ("" if ok else "   <-- UNEXPECTED"))
    for f in fails[:4]:
        print("     ", f[:230])
print("group A unexpected:", bad)
# Group D: R17 on fresh bodies (merged #14, #15, #33 read live with gh when available) and synthetic bad ones.
body_rule = f"{tmp}/check_pr_body.py"
open(body_rule, "w").write(git("show", f"{patched}:tools/checks/check_pr_body.py").stdout)
def r17(body): return subprocess.run(["python3", body_rule], env=dict(os.environ, PR_BODY=body), capture_output=True, text=True).returncode == 0
live = {}
for n in (14, 15, 33):
    p = subprocess.run(["gh", "pr", "view", str(n), "--json", "body", "--jq", ".body"], cwd=repo, capture_output=True, text=True)
    if p.returncode == 0 and p.stdout.strip():
        live[f"live body of merged #{n}"] = (p.stdout.rstrip("\n"), True)
dcases = {**live, "synthetic good 'Author: Dot'": ("Author: Dot\n\nbody", True), "synthetic good 'author: samwise'": ("author: samwise\n\nx", True),
          "synthetic bad '## Result' first": ("## Result\nAuthor: Dot", False), "synthetic bad 'Authored by Dot'": ("Authored by Dot", False), "synthetic bad empty body": ("", False)}
badd = 0
for label, (b, want) in dcases.items():
    got = r17(b); badd += got != want
    print(f"D  {label:62s} R17={'PASS' if got else 'FAIL'}" + ("" if got == want else "   <-- UNEXPECTED"))
print("group D unexpected:", badd)
