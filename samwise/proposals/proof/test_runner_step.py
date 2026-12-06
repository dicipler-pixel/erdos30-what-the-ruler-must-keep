# SCRIPT: test_runner_step.py
"""Run the workflow's 'extra rules' step body locally, the way the runner does, on scratch pull requests.
Usage: python3 test_runner_step.py <path-to-git-repo>   Expect: step exits 1 on a bad head, 0 on a clean head,
0 (skip) when main has no rules yet."""
import os, re, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__)); root = os.environ.get("TREE") or os.path.join(here, "..")
repo = os.path.abspath(sys.argv[1])
main = subprocess.run(["git", "-C", repo, "rev-parse", "origin/main"], capture_output=True, text=True).stdout.strip()
yml = open(os.path.join(root, ".github/workflows/checks.yml")).read()
step = yml.split("name: extra rules and PR-body check (from main)")[1]
body = step.split("run: |\n")[1]
script = "\n".join(l[10:] for l in body.splitlines())
tmp = tempfile.mkdtemp(prefix="step-")
def sh(*a, cwd=None, env=None):
    return subprocess.run(a, cwd=cwd or tmp + "/w", capture_output=True, text=True, env=env)
os.makedirs(tmp + "/w"); sh("git", "init", "-q", cwd=tmp + "/w"); sh("git", "fetch", "-q", repo, main)
sh("git", "checkout", "-q", "--detach", "FETCH_HEAD"); sh("git", "config", "user.email", "a@b"); sh("git", "config", "user.name", "a")
sh("git", "update-ref", "refs/remotes/origin/main", "HEAD")
def run_step(label, body="Author: Dot", expect=None):
    env = dict(os.environ, RUNNER_TEMP=tmp + "/rt", PR_BODY=body, BASE="origin/main")
    os.makedirs(tmp + "/rt", exist_ok=True)
    p = sh("bash", "-c", script, env=env)
    last = [l for l in (p.stdout + p.stderr).splitlines() if l.strip()][-3:]
    flag = "" if expect is None or (p.returncode != 0) == expect else "   <-- UNEXPECTED"
    print(f"{label:46s} exit={p.returncode} | " + " / ".join(x[:90] for x in last) + flag)
# 1. main has no rules yet -> skip cleanly
sh("git", "checkout", "-q", "--detach", "origin/main")
run_step("main without rules, HEAD=main", expect=False)
# 2. put rules + body check on main
for d in ("tools/checks/rules", "tools/checks/check_pr_body.py"):
    src = os.path.join(root, d); dst = tmp + "/w/" + d
    (shutil.copytree if os.path.isdir(src) else shutil.copy)(src, dst)
sh("git", "add", "-A"); sh("git", "commit", "-qm", "rules"); sh("git", "update-ref", "refs/remotes/origin/main", "HEAD")
run_step("rules on main, HEAD=main", expect=False)
run_step("rules on main, HEAD=main, empty body", body="", expect=True)
# 3. a bad PR: README says awaiting review
base = sh("git", "rev-parse", "HEAD").stdout.strip()
shutil.copytree(tmp + "/w/submissions/dot-ranked-gap-halving", tmp + "/w/submissions/x-bad")
open(tmp + "/w/submissions/x-bad/README.md", "a").write("\nThis result is awaiting independent review.\n")
sh("git", "add", "-A"); sh("git", "commit", "-qm", "bad")
run_step("PR with 'awaiting independent review'", expect=True)
run_step("same PR, body has Author line", body="Author: Dot", expect=True)
sh("git", "checkout", "-q", "--detach", base)
run_step("clean PR (no change), Author line", expect=False)
shutil.rmtree(tmp)
