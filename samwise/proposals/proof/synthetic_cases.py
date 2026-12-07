# SCRIPT: synthetic_cases.py
"""Build throwaway pull-request branches on top of `main` in a scratch clone and run the existing layout checker and
the new rules on each. Usage: python3 synthetic_cases.py <path-to-git-repo> [main-ref]. Nothing is pushed; the clone
lives in a temp directory and is deleted."""
import glob, os, re, shutil, subprocess, sys, tempfile
here = os.path.dirname(os.path.abspath(__file__))
rules_dir = os.path.abspath(os.environ.get("RULES_DIR") or os.path.join(here, "..", "tools", "checks", "rules"))
repo = os.path.abspath(sys.argv[1]); main = subprocess.run(["git","-C",repo,"rev-parse",sys.argv[2] if len(sys.argv)>2 else "origin/main"],capture_output=True,text=True).stdout.strip()
tmp = tempfile.mkdtemp(prefix="synth-")
def sh(*a, cwd=None, **k):
    return subprocess.run(a, cwd=cwd or tmp, capture_output=True, text=True, **k)
sh("git", "init", "-q", tmp + "/w", cwd="/"); sh("git", "-C", tmp + "/w", "fetch", "-q", repo, main)
W = tmp + "/w"
sh("git", "-C", W, "checkout", "-q", "--detach", "FETCH_HEAD")
sh("git", "-C", W, "config", "user.email", "s@x"); sh("git", "-C", W, "config", "user.name", "s")
base = sh("git", "-C", W, "rev-parse", "HEAD").stdout.strip()
SRC = "submissions/dot-ranked-gap-halving"

def case(name, edit, expect):
    sh("git", "-C", W, "checkout", "-q", "--detach", base)
    sh("git", "-C", W, "clean", "-fdq")
    edit()
    sh("git", "-C", W, "add", "-A"); sh("git", "-C", W, "commit", "-qm", name)
    head = sh("git", "-C", W, "rev-parse", "HEAD").stdout.strip()
    layout = sh("python3", os.environ.get("LAYOUT") or os.path.join(rules_dir, "..", "check_branch_layout.py"), base, head, cwd=W)
    out = {"layout": "PASS" if layout.returncode == 0 else "FAIL " + next((l for l in layout.stdout.splitlines() if l.startswith("FAIL")), "")[5:60]}
    for r in sorted(glob.glob(rules_dir + "/rule_*.py")):
        p = sh("python3", r, base, head, cwd=W, env=dict(os.environ, PYTHONPATH=rules_dir))
        out[os.path.basename(r)[5:-3]] = "PASS" if p.returncode == 0 else "FAIL"
    flag = "" if all(out.get(k, "").startswith(v) for k, v in expect.items()) else "   <-- UNEXPECTED"
    print(f"{name:34s} " + " ".join(f"{k}={v}" for k, v in out.items()) + flag)

def w(path, text, mode="w"):
    os.makedirs(os.path.dirname(os.path.join(W, path)), exist_ok=True)
    open(os.path.join(W, path), mode).write(text)
def rd(path): return open(os.path.join(W, path)).read()
def newfolder(name="x-clean", readme=lambda t: t):
    d = f"submissions/{name}"
    shutil.copytree(f"{W}/{SRC}", f"{W}/{d}")
    w(d + "/README.md", readme(rd(d + "/README.md")))
    # re-hash the manifest so R6 passes
    lines = [f"{subprocess.run(['sha256sum', f'{W}/{d}/{n}'], capture_output=True, text=True).stdout.split()[0]}  {n}" for n in ("README.md", "replay.py", "receipt.out")]
    w(d + "/SHA256SUMS", "\n".join(lines) + "\n")
    return d

R = dict
case("S0 clean copy of #19", lambda: newfolder(), R(**{"layout": "PASS", "no_review_status": "PASS", "through_l": "PASS", "folder_manifest": "PASS", "script_header": "PASS", "grade_line": "PASS", "control_section": "PASS"}))
# W38: denial instead of a control, and a heading that is not a control
def s1():
    newfolder(readme=lambda t: re.sub(r"## Replay and negative controls", "## Replay\n\nNo negative control was run.", re.sub(r"Each witness is rejected under the previous cap[^\n]*", "", t)))
case("S1 'No negative control was run.'", s1, R(**{"control_section": "FAIL"}))
def s2():
    newfolder(readme=lambda t: re.sub(r"## Replay and negative controls", "## Version control", re.sub(r"Each witness is rejected under the previous cap[^\n]*", "", t)))
case("S2 '## Version control' only", s2, R(**{"control_section": "FAIL"}))
# W44 / W9: manifest does not list a file; folder without manifest
def s3():
    d = newfolder(); w(d + "/extra_notes.txt", "x\n")
case("S3 unlisted file in new folder", s3, R(**{"folder_manifest": "FAIL"}))
def s4():
    d = newfolder(); os.remove(f"{W}/{d}/SHA256SUMS")
case("S4 new folder, no SHA256SUMS", s4, R(**{"folder_manifest": "FAIL"}))
def s5():
    w("submissions/claude-labelled-staircase-beyond-26/ERRATUM.md", "# Erratum\n\nA note.\n")
case("S5 erratum beside manifest, unlisted", s5, R(**{"folder_manifest": "FAIL"}))
def s6():
    h = "submissions/claude-labelled-staircase-beyond-26/"
    t = "# Erratum\n\nA note.\n"; w(h + "ERRATUM.md", t)
    s = subprocess.run(["sha256sum", f"{W}/{h}ERRATUM.md"], capture_output=True, text=True).stdout.split()[0]
    w(h + "SHA256SUMS", rd(h + "SHA256SUMS") + f"{s}  ERRATUM.md\n")
case("S6 erratum listed in manifest", s6, R(**{"folder_manifest": "PASS"}))
# W39: header names a different file; .c without header
def s7():
    d = newfolder(); w(d + "/replay_two.py", "# SCRIPT: replay.py\nprint(1)\n")
case("S7 SCRIPT names another file", s7, R(**{"script_header": "FAIL"}))
def s8():
    d = newfolder(); w(d + "/helper.c", "int main(){return 0;}\n")
case("S8 .c file with no header", s8, R(**{"layout": "FAIL", "script_header": "FAIL"}) if False else R(**{"script_header": "FAIL"}))
def s8b():
    d = newfolder(); w(d + "/helper.rs", "fn main(){}\n")
case("S8b .rs file with no header", s8b, R(**{"script_header": "FAIL"}))
# W18/W41: 'improved' / 'open problems' satisfies R4
def s9():
    newfolder(readme=lambda t: re.sub(r"\*\*Grade:\*\*[^\n]*", "**Grade:** computed exhaustively; improved on the open problems list.", t))
case("S9 off-vocabulary grade", s9, R(**{"layout": "PASS", "grade_line": "FAIL"}))
# W47: review status in README
def s10():
    newfolder(readme=lambda t: t.replace("## Not checked", "## Not checked\n\nThis result is awaiting independent review.\n"))
case("S10 'awaiting independent review'", s10, R(**{"no_review_status": "FAIL"}))
# W8 / W72: OPEN_PROBLEMS live claim is one above the receipt frontier (do not hardcode L; main moved 48 -> 61)
def _retarget_exact_through(t, new_n):
    t2, n = re.subn(r"exact through L = \d+", f"exact through L = {new_n}", t, count=1)
    if n != 1:
        raise SystemExit(f"S11/S19: expected one live 'exact through L =' clause, found {n}")
    return t2
def s11():
    t = rd("OPEN_PROBLEMS.md")
    m = re.search(r"exact through L = (\d+)", t)
    w("OPEN_PROBLEMS.md", _retarget_exact_through(t, int(m.group(1)) + 1))
case("S11 OPEN_PROBLEMS L is one above the receipt frontier", s11, R(**{"through_l": "FAIL"}))
# W36: template edit in a process PR
def s12():
    t = rd(".github/pull_request_template.md"); w(".github/pull_request_template.md", "Author: <name>\n\n" + t)
case("S12 process PR edits PR template", s12, R(**{"layout": os.environ.get("S12_LAYOUT", "FAIL")}))
# W42 / NC-L7 on main
def s13():
    w("submissions/openmath-order-invariant/ERRATUM.md", "# Erratum\n\nA note.\n")
case("S13 edit of ERRATUM.md already on main", s13, R(**{"layout": "FAIL"}))
# malformed manifest line: crash vs message
def s14():
    d = newfolder(); w(d + "/SHA256SUMS", "garbage\n")
case("S14 malformed SHA256SUMS", s14, R())
# --- W67-W69 (Dot's review): fresh good controls from current main, one good and one bad per rule ---------------------
ALL_OK = R(**{"layout": "PASS", "no_review_status": "PASS", "through_l": "PASS", "folder_manifest": "PASS", "script_header": "PASS", "grade_line": "PASS", "control_section": "PASS"})
def add_receipt(d, top):
    w(d + "/receipt.jsonl", "".join('{"L": %d, "min": 9}\n' % l for l in range(20, top + 1)))
    names = [n for n in ("README.md", "replay.py", "receipt.out", "receipt.jsonl")]
    lines = [f"{subprocess.run(['sha256sum', f'{W}/{d}/{n}'], capture_output=True, text=True).stdout.split()[0]}  {n}" for n in names]
    w(d + "/SHA256SUMS", "\n".join(lines) + "\n")
def s15():
    newfolder(readme=lambda t: t.replace("## Not checked", "## Not checked\n\nAn earlier note was exact through L = 22 at the time (PR #3).\n"))
case("S15 R12 good: dated historical note", s15, ALL_OK)
def s16():
    w("OPEN_PROBLEMS.md", rd("OPEN_PROBLEMS.md") + "\nHistory: the staircase was exact through L = 22 (`submissions/claude-labelled-staircase-beyond-26`), as of 6 Dec 2026.\n")
case("S16 R12 good: history line in OPEN_PROBLEMS", s16, R(**{"through_l": "PASS", "layout": "PASS"}))
def s17():
    d = newfolder(readme=lambda t: t.replace("## Not checked", "## Not checked\n\nThe staircase of this folder is exact through L = 22.\n")); add_receipt(d, 22)
case("S17 R12 good: own receipt reaches 22", s17, ALL_OK)
def s18():
    d = newfolder(readme=lambda t: t.replace("## Not checked", "## Not checked\n\nThe staircase of this folder is exact through L = 48.\n")); add_receipt(d, 22)
case("S18 R12 bad: own receipt reaches 22, says 48", s18, R(**{"through_l": "FAIL"}))
def s19():
    w("OPEN_PROBLEMS.md", _retarget_exact_through(rd("OPEN_PROBLEMS.md"), 22))
case("S19 R12 bad: OPEN_PROBLEMS stale 22", s19, R(**{"through_l": "FAIL"}))
def s20():
    newfolder(readme=lambda t: re.sub(r"\*\*Grade:\*\*[^\n]*", "**Proved:** the exclusion rule.\n\n**Computed exhaustively:** the census.\n\n**Measured:** the sample.", t))
case("S20 R15 good: bold paragraphs, no Grade line", s20, ALL_OK)
def s21():
    newfolder(readme=lambda t: re.sub(r"\*\*Grade:\*\*[^\n]*", "**Kind of claim:** computed exhaustively, by two enumerators.", t))
case("S21 R15 bad: only 'computed exhaustively'", s21, R(**{"grade_line": "FAIL"}))
def s22():
    newfolder(readme=lambda t: t.replace("## Not checked", "## Not checked\n\nThe receipt is recorded, not replayed here.\n"))
case("S22 R11 good: 'recorded, not replayed'", s22, ALL_OK)
shutil.rmtree(tmp)
