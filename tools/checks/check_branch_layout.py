# SCRIPT: check_branch_layout.py
# Written by Samwise (samwise/checks/check_branch_layout.py, samwise branch at aa1f4aa). Two additions
# by Claude, marked "Claude:" below: process files in a process pull request (R1/R2 WARN), R10, and
# folder rules R4/R5/R6/R10 judged on the whole folder at <head>, not only on added files.
"""Enforce CONTRIBUTING.md mechanically on a contributor branch.

Usage: python3 check_branch_layout.py <base-ref> <head-ref>      e.g. origin/main origin/claude

Rules (each failure is printed as FAIL <rule>: <detail>; exit 1 if any):
  R1 no-overwrite     : no file that exists at <base> is modified or deleted
                        (except OPEN_PROBLEMS.md, which is a WARN; see REVIEW.md W16).
  R2 folder-scope     : every added file is under submissions/<name>-<topic>/ (one folder per branch).
  R3 script-header    : every .py .js .cpp .sh .lean added has 'SCRIPT:' within its first 5 lines
                        (not applied to .lean; Lean files are exempt, see REVIEW.md).
  R4 readme-grade     : each submission folder has README.md naming one of
                        proved / exhaustively replayed / measured / open, and a 'Not checked' section.
  R5 receipt          : each submission folder has at least one receipt (*.out, *.jsonl, *.json, *.txt).
  R6 sha256sums       : if the folder has SHA256SUMS, every listed file exists and matches.
  R7 no-binaries      : no added file larger than 1 MiB, and no .zip/.tar/.gz/.pdf/.olean/__pycache__/*.pyc.
                        Any path tracked at <head> matching (^|/)__pycache__/ or *.pyc is also a FAIL (W85).
  R8 manifest-hash    : every added or modified file that is listed in a SHA256SUMS in its own or a
                        parent folder (at <head>) still matches that line (REVIEW.md W25).
  R9 manifest-resolves: every added or modified SHA256SUMS lists only paths that exist relative to
                        its own folder at <head> and match their hash (REVIEW.md W26). A modified
                        SHA256SUMS is then a WARN under R1, not a FAIL (a manifest fix, PR #9).
                        A manifest is any file named SHA256SUMS or SHA256SUMS.<suffix> (W27, PR #10:
                        a sidecar SHA256SUMS.relative beside an archived original that must not be
                        overwritten). An added manifest outside submissions/ is a WARN under R2 when
                        R9 passes for it, not a FAIL.
  R10 negative-control: each submission folder's README names a control ("negative control",
                        "failing control", or a heading containing "control").  [Claude]
  Process pull requests (nothing added under submissions/) may also edit or add CONTRIBUTING.md,
README.md, TEAM_NOTE.md, .gitignore, .github/pull_request_template.md, and files under tools/checks/ or .github/workflows/; each is a WARN.
  In a result pull request those stay R1/R2 failures.  [Claude]
  Whole-repo sweep of every manifest at one ref: check_manifests.py <ref>.
"""
import hashlib, os, re, subprocess, sys

base, head = sys.argv[1], sys.argv[2]

def is_manifest(path):
    b = path.split("/")[-1]
    return b == "SHA256SUMS" or b.startswith("SHA256SUMS.")

def git(*a, text=True):
    return subprocess.run(["git", *a], check=True, capture_output=True, text=text).stdout

fails = []
def fail(rule, detail):
    fails.append((rule, detail)); print(f"FAIL {rule}: {detail}")

changes = [l.split("\t") for l in git("diff", "--name-status", "--no-renames", f"{base}...{head}").splitlines()]
added = [p for s, p in changes if s == "A"]
# Living files that a result PR may edit (owner's brief, 6 Dec 2026: update the
# OPEN_PROBLEMS.md L numbers in the same PR as the result). Printed as WARN so a
# person checks that only the item for the PR's front changed. See REVIEW.md W16.
LIVING = {"OPEN_PROBLEMS.md"}
# Claude: process files, allowed (as WARN) only in a pull request that adds nothing under submissions/.
RESULT_PR = any(p.startswith("submissions/") for p in added)
def is_process_file(p):
    return (p in {"CONTRIBUTING.md", "README.md", "TEAM_NOTE.md", ".gitignore", ".github/pull_request_template.md"}
            or p.startswith("tools/checks/") or p.startswith(".github/workflows/"))
for s, p in changes:
    if not RESULT_PR and s in ("A", "M") and is_process_file(p):
        print(f"WARN R1/R2 process-file: {s} {p} (process pull request; allowed)")
        continue
    if s == "M" and p in LIVING:
        print(f"WARN R1 living-file: {s} {p} (allowed; check only the matching item changed)")
    elif s == "M" and is_manifest(p):
        print(f"WARN R1 manifest-update: {s} {p} (allowed when R9 passes for it)")
    elif s != "A":
        fail("R1 no-overwrite", f"{s} {p}")
folders = set()
for p in added:
    m = re.match(r"submissions/([^/]+)/", p)
    if not m and not RESULT_PR and is_process_file(p):
        continue
    if not m and is_manifest(p):
        print(f"WARN R2 manifest-addition: A {p} (allowed when R9 passes for it; W27)")
    elif not m:
        fail("R2 folder-scope", p)
    else:
        folders.add(m.group(1))
if len(folders) > 1:
    fail("R2 folder-scope", f"more than one submission folder: {sorted(folders)}")

def blob(path):
    return subprocess.run(["git", "show", f"{head}:{path}"], check=True, capture_output=True).stdout

bad_lines = set()
def manifest_entries(man, content):
    """(hash, name) pairs of one manifest; a line that is not '<sha256>  <name>' is a FAIL naming the fix, not a traceback."""
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError as exc:
        fail("R6/R8/R9 manifest-line",
             f"{man}: invalid UTF-8 at byte {exc.start}. Fix: regenerate the manifest with sha256sum.")
        return []
    out = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split(None, 1)
        if len(parts) < 2:
            if (man, line) in bad_lines:
                continue
            bad_lines.add((man, line))
            fail("R6/R8/R9 manifest-line", f"{man}: {line.strip()[:40]!r} is not '<sha256>  <name>'. Fix: regenerate the manifest with sha256sum.")
            continue
        out.append((parts[0], parts[1].strip().lstrip("*").removeprefix("./")))
    return out

for p in added:
    size = int(git("cat-file", "-s", f"{head}:{p}"))
    if size > 1 << 20 or re.search(r"\.(zip|tar|gz|pdf|olean|pyc)$|(^|/)__pycache__/", p):
        fail("R7 no-binaries", f"{p} ({size} bytes)")
    if re.search(r"\.(py|js|cpp|sh)$", p):
        first = blob(p).decode("utf8", "replace").splitlines()[:5]
        if not any("SCRIPT:" in l for l in first):
            fail("R3 script-header", p)

# W85: bytecode already tracked at <head> (not only files added in this PR) is a FAIL.
for path in git("ls-tree", "-rz", "--name-only", head, text=False).split(b"\0")[:-1]:
    p = os.fsdecode(path)
    if re.search(r"(^|/)__pycache__/|\.pyc$", p):
        fail("R7 no-binaries", f"tracked bytecode {p}")

for f in sorted(folders):
    root = f"submissions/{f}/"
    files = [p for p in added if p.startswith(root)]
    # Claude: judge README, receipt and control on the whole folder as it stands at <head>, so an
    # erratum or other file added beside a merged folder is checked against that folder's own README
    # and receipt (the never-overwrite pattern, e.g. ERRATUM.md in PR #15).
    rel = {p[len(root):] for p in git("ls-tree", "-r", "--name-only", head, "--", root).splitlines()}
    if "README.md" not in rel:
        fail("R4 readme-grade", f"{root}README.md missing")
    else:
        t = blob(root + "README.md").decode("utf8", "replace").lower()
        if not re.search(r"proved|exhaustively replayed|computed exhaustively|measured|open", t):
            fail("R4 readme-grade", "no grade word")
        if "not checked" not in t and "was not checked" not in t:
            fail("R4 readme-grade", "no 'Not checked' section")
    # Claude: R10 negative-control.
    if "README.md" in rel:
        t10 = blob(root + "README.md").decode("utf8", "replace")
        if not re.search(r"negative control|failing control|^#+ .*control", t10, re.I | re.M):
            fail("R10 negative-control", f"{root}README.md names no control")
    if not any(re.search(r"\.(out|jsonl|json|txt)$", r) and r != "SHA256SUMS" for r in rel):
        fail("R5 receipt", f"{root} has no receipt file")
    if "SHA256SUMS" in rel:
        for h, name in manifest_entries(root + "SHA256SUMS", blob(root + "SHA256SUMS")):
            try:
                if hashlib.sha256(blob(root + name)).hexdigest() != h:
                    fail("R6 sha256sums", f"{name} hash differs")
            except subprocess.CalledProcessError:
                fail("R6 sha256sums", f"{name} listed but missing")

# R8: a changed file that a manifest lists must still match it (W25, PR #8).
for s_, p in changes:
    if s_ == "D":
        continue
    parts = p.split("/")
    for i in range(len(parts) - 1, -1, -1):
        d = "/".join(parts[:i])
        man = (d + "/" if d else "") + "SHA256SUMS"
        try:
            content = blob(man)
        except subprocess.CalledProcessError:
            continue
        rel = "/".join(parts[i:])
        for h, name in manifest_entries(man, content):
            if name == rel and hashlib.sha256(blob(p)).hexdigest() != h:
                fail("R8 manifest-hash", f"{p} differs from its line in {man}")

# R9: a changed manifest must resolve from its own folder and match (W26, PR #9).
for s_, p in changes:
    if s_ == "D" or not is_manifest(p):
        continue
    d = p[: len(p) - len(p.split("/")[-1])]
    for h, name in manifest_entries(p, blob(p)):
        try:
            if hashlib.sha256(blob(d + name)).hexdigest() != h:
                fail("R9 manifest-resolves", f"{p}: {name} hash differs")
        except subprocess.CalledProcessError:
            fail("R9 manifest-resolves", f"{p}: {name} not found relative to {d or './'}")

print("PASS" if not fails else f"{len(fails)} failure(s)")
sys.exit(1 if fails else 0)
