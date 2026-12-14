# SCRIPT: test_grade_format.py
"""Controls for grade_format.py. Run: python3 -B tools/checks/test_grade_format.py (assertions must be on)."""
from pathlib import Path
import os
import subprocess
import sys
from tempfile import TemporaryDirectory

if not __debug__:
    raise SystemExit("tests require enabled assertions")
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.dont_write_bytecode = True
import grade_format as g  # noqa: E402

EVIDENCE = {"lean/T.lean", "receipt.out", "replay/run.py"}


def exists(v):
    return True if v in EVIDENCE else f"Evidence '{v}' does not exist"


P = "Grade: proved\nStatus: current\nEvidence: lean/T.lean\n"
count = {"OK": 0, "NONE": 0, "FAIL": 0}


def case(text, want, rule=None, line=None):
    verdict, fails = g.check_text(text, exists)
    assert verdict == want, (text, verdict, fails)
    if rule:
        assert any(f[1].startswith(rule) for f in fails), (text, rule, fails)
    if line:
        assert any(f[0] == line for f in fails), (text, line, fails)
    for n, r, reason in fails:
        assert isinstance(n, int) and n >= 1 and r[0] == "G" and reason, fails
    count[want] += 1


# OK: one job per field; the Note is never read for meaning (rule 57 positive controls).
for text in (
    P,
    P + "Note: No Sidon set satisfies these conditions.\n",
    P + "Note: not proved\n",
    P + "Note: This is not verified, never measured, pending, TBD, retracted.\n",
    P + "Note: Grade: open\n",
    "Grade: open\nStatus: current\nNote: unproved\n",
    "Grade: open\nStatus: current\n",
    "Grade: open\nStatus: under-review\nEvidence: receipt.out\nNote: none of the 945 vectors completes\n",
    "Grade: measured\nStatus: retracted\nEvidence: receipt.out\nNote: The table was wrong; see the erratum.\n",
    "Grade: exhaustively-replayed\nStatus: superseded\nEvidence: replay/run.py\n",
    "Grade: computed-exhaustively\nStatus: current\nEvidence: replay/run.py\nNote: L(13) cannot be 62.\n",
    "# Title\n\nSome prose.\n\n" + P + "\nMore prose. Status: anything here is prose.\n",
    "Grade: proved\nStatus: current\nEvidence: lean/T.lean\nNote: \u00ac (\u2203 s, Sidon s) \x60no_sidon_7\x60 <b>holds</b>\n",
):
    case(text, "OK")

# NO-STRUCTURED-GRADE: free text and documentation examples are not a block.
for text in (
    "", "No grade here.\n", "**Grade:** proved for the bounds in this inventory.\n",
    "Grade. Proved for the reconstruction.\n", "Scope and grade: exact proof of the exclusion rule.\n",
    "\x60\x60\x60\nGrade: proved\nStatus: current\n\x60\x60\x60\n", "~~~md\nGrade: open\n~~~\n",
    "    Grade: proved\n", "- Grade: proved / exhaustively replayed / measured / open\n",
):
    case(text, "NONE")

# GPT's split-line cases and the old free-text forms: never OK (FAIL here).
for text, rule in (
    ("Grade: proved, though not\nverified\n", "G6"),
    ("Grade: measured, but not yet\nmeasured\n", "G6"),
    ("Grade: proved\nverified\n", "G5"),
    ("Grade: proved, though not\nverified\nStatus: current\nEvidence: lean/T.lean\n", "G6"),
    ("Grade: proved but unverified\n", "G6"),
    ("Grade: exhaustively replayed\nStatus: current\nEvidence: receipt.out\n", "G6"),
    ("Grade: proved / measured\nStatus: current\nEvidence: receipt.out\n", "G6"),
    ("**Grade:** proved\n", "G2"),
    ("Grade: proved\n", "G4"),
):
    case(text, "FAIL", rule)
# The split must be reported on the continuation line itself.
case("Grade: proved\nStatus: current, though not\nverified\nEvidence: lean/T.lean\n", "FAIL", "G5", 3)
case("Grade: proved\nStatus: current\nEvidence: lean/T.lean\nNote: fine\nbut not verified\n", "FAIL", "G5", 5)

# Missing field.
for text, rule in (
    ("Grade: proved\nEvidence: lean/T.lean\n", "G4"),
    ("Grade: open\n", "G4"),
    ("Grade: open\nNote: unproved\n", "G4"),
    ("Grade: proved\nStatus: current\n", "G10"),
    ("Grade: measured\nStatus: current\nNote: see the receipt\n", "G10"),
    ("Grade: exhaustively-replayed\nStatus: current\n", "G10"),
    ("Grade: computed-exhaustively\nStatus: superseded\n", "G10"),
    ("Grade: proved\n\nStatus: current\nEvidence: lean/T.lean\n", "G4"),
):
    case(text, "FAIL", rule)

# Duplicate field or block.
for text, rule in (
    (P + "Status: current\n", "G4"),
    ("Grade: proved\nStatus: current\nStatus: retracted\nEvidence: lean/T.lean\n", "G4"),
    (P + "Evidence: receipt.out\n", "G4"),
    (P + "Note: a\nNote: b\n", "G4"),
    ("Grade: proved\nGrade: open\nStatus: current\nEvidence: lean/T.lean\n", "G3"),
    (P + "\nGrade: open\nStatus: current\n", "G3"),
    ("Grade: open\nStatus: current\n\nText.\n\n" + P, "G3"),
):
    case(text, "FAIL", rule)

# Wrong order.
for text in (
    "Grade: proved\nEvidence: lean/T.lean\nStatus: current\n",
    "Grade: proved\nStatus: current\nNote: x\nEvidence: lean/T.lean\n",
    "Grade: open\nNote: x\nStatus: current\n",
    "Grade: proved\nNote: x\nEvidence: lean/T.lean\nStatus: current\n",
    "Grade: measured\nEvidence: receipt.out\nNote: x\nStatus: current\n",
):
    case(text, "FAIL", "G4")

# Unknown or decorated label.
for v in ("proofed", "Proved", "PROVED", "proven", "verified", "conjectured", "replayed", "open-ish", "proved-"):
    case(f"Grade: {v}\nStatus: current\nEvidence: lean/T.lean\n", "FAIL", "G6", 1)

# Unknown status.
for v in ("active", "Current", "draft", "under review", "retracted.", "current, pending", "published"):
    case(f"Grade: proved\nStatus: {v}\nEvidence: lean/T.lean\n", "FAIL", "G7", 2)

# Anything after the label on the Grade line.
for v in ("proved.", "proved (Lean)", "proved, not", "proved # 1", "proved;", "proved and measured", "open, with no evidence"):
    case(f"Grade: {v}\nStatus: current\nEvidence: lean/T.lean\n", "FAIL", "G6", 1)

# Field syntax: exact name, one space, no trailing whitespace, nothing empty.
for text in (
    "Grade:proved\nStatus: current\nEvidence: lean/T.lean\n",
    "Grade : proved\nStatus: current\nEvidence: lean/T.lean\n",
    "grade: proved\nStatus: current\nEvidence: lean/T.lean\n",
    "GRADE: proved\nStatus: current\nEvidence: lean/T.lean\n",
    "Grade:  proved\nStatus: current\nEvidence: lean/T.lean\n",
    "Grade:\tproved\nStatus: current\nEvidence: lean/T.lean\n",
    "Grade: proved \nStatus: current\nEvidence: lean/T.lean\n",
    "Grade: proved\nstatus: current\nEvidence: lean/T.lean\n",
    P + "Note:\n",
    P + "Note: \n",
):
    case(text, "FAIL", "G5")

# Value continued onto the next line, in every field.
for text, line in (
    ("Grade: proved\n  verified\nStatus: current\nEvidence: lean/T.lean\n", 2),
    ("Grade: proved\nStatus: current\nretracted\nEvidence: lean/T.lean\n", 3),
    ("Grade: proved\nStatus: current\nEvidence: lean/\nT.lean\n", 4),
    (P + "Note: first line\nsecond line\n", 5),
    (P + "Note: first line\n- a list item\n", 5),
    (P + "Scope: linear rulers\n", 4),
):
    case(text, "FAIL", "G5", line)

# Label inside a code span, HTML, a comment, a pre block, or decorated.
for text, rule in (
    ("Grade: \x60proved\x60\nStatus: current\nEvidence: lean/T.lean\n", "G6"),
    ("Grade: <b>proved</b>\nStatus: current\nEvidence: lean/T.lean\n", "G6"),
    ("Grade: **proved**\nStatus: current\nEvidence: lean/T.lean\n", "G6"),
    ("Grade: _proved_\nStatus: current\nEvidence: lean/T.lean\n", "G6"),
    ("\x60Grade: proved\x60\n", "G2"),
    ("<code>Grade: proved</code>\n", "G2"),
    ("**Grade: proved**\n", "G2"),
    ("- Grade: proved\n", "G2"),
    ("> Grade: proved\n", "G2"),
    ("  Grade: proved\n", "G2"),
    ("<!--\n" + P + "-->\n", "G2"),
    ("<pre>\n" + P + "</pre>\n", "G2"),
    ("<!-- hidden\nGrade: open\nStatus: current\n-->\n" + P, "G2"),
):
    case(text, "FAIL", rule)

# Evidence path form and existence.
for v, rule in (
    ("missing.lean", "G9"), ("lean/Missing.lean", "G9"), ("/etc/passwd", "G8"), ("/lean/T.lean", "G8"),
    ("../lean/T.lean", "G8"), ("lean/../lean/T.lean", "G8"), ("lean/..", "G8"), ("https://example.com/T.lean", "G8"),
    ("file:lean/T.lean", "G8"), ("C:\\lean\\T.lean", "G8"), ("C:/lean/T.lean", "G8"), ("lean\\T.lean", "G8"),
    ("./lean/T.lean", "G8"), ("lean//T.lean", "G8"), ("lean/", "G8"), ("lean/T .lean", "G8"),
    ("\x60lean/T.lean\x60", "G8"), ("[T](lean/T.lean)", "G8"), ("//host/share", "G8"),
):
    case(f"Grade: proved\nStatus: current\nEvidence: {v}\n", "FAIL", rule, 3)
case("Grade: open\nStatus: current\nEvidence: ../x\n", "FAIL", "G8", 3)

# CRLF and encoding: LF only, explicitly.
for text in (
    P.replace("\n", "\r\n"),
    "Grade: proved\r\nStatus: current\nEvidence: lean/T.lean\n",
    "Grade: proved\nStatus: current\r\nEvidence: lean/T.lean\n",
    "Grade: open\nStatus: current\r\n",
    "Title\r\n\r\n" + P.replace("\n", "\r\n"),
):
    case(text, "FAIL", "G1")
case("Title\r\n\r\n" + P, "OK")  # CRLF elsewhere in the file is not the block's business
case("\ufeff" + P, "FAIL", "G1")

# Command line: working tree and --rev, folder-relative evidence, dry-run totals and exit codes.
with TemporaryDirectory() as d:
    root = Path(d)

    def git(*a):
        subprocess.run(["git", *a], cwd=d, check=True, capture_output=True)

    def run(*a, cwd=d):
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        return subprocess.run([sys.executable, "-B", str(HERE / "grade_format.py"), *a], cwd=cwd, env=env,
                              capture_output=True, text=True)

    git("init", "-q")
    (root / "sub/a/lean").mkdir(parents=True)
    (root / "sub/a/lean/T.lean").write_text("theorem t : True := trivial\n")
    (root / "sub/a/README.md").write_text("# A\n\nGrade: proved\nStatus: current\nEvidence: lean/T.lean\nNote: No Sidon set satisfies these conditions.\n")
    (root / "sub/b").mkdir()
    (root / "sub/b/README.md").write_text("Grade: proved\nStatus: current\nEvidence: lean/T.lean\n")
    (root / "sub/c.md").write_text("**Grade:** proved, though not\nverified\n")
    (root / "sub/d.md").write_text("Grade: proved\nStatus: current\nEvidence: a\n")
    (root / "sub/e.md").write_bytes(b"Grade: open\nStatus: current\nNote: caf\xe9\n")
    os.symlink("a/lean/T.lean", root / "sub/link.lean")
    (root / "sub/f.md").write_text("Grade: proved\nStatus: current\nEvidence: link.lean\n")
    git("add", "-A")
    git("-c", "user.name=F", "-c", "user.email=f@example.invalid", "commit", "-qm", "c1")
    files = ["sub/a/README.md", "sub/b/README.md", "sub/c.md", "sub/d.md", "sub/e.md", "sub/f.md"]
    for extra in ([], ["--rev", "HEAD"]):
        r = run("--dry-run", *extra, *files)
        assert r.returncode == 0, r
        out = r.stdout
        assert "OK sub/a/README.md" in out, out
        assert "FAIL sub/b/README.md:3: G9 evidence-exists" in out, out
        assert "NO-STRUCTURED-GRADE sub/c.md" in out, out
        assert "FAIL sub/d.md:3: G9 evidence-exists" in out and "folder" in out, out
        assert "FAIL sub/e.md:1: G1 encoding: not UTF-8" in out, out
        assert "FAIL sub/f.md:3: G9 evidence-exists" in out and "symlink" in out, out
        assert "6 files: 1 OK, 4 FAIL, 1 NO-STRUCTURED-GRADE (dry run; exit 0)" in out, out
        r = run(*extra, *files)
        assert r.returncode == 1 and "(dry run" not in r.stdout, r
        r = run(*extra, "sub/a/README.md", "sub/c.md")
        assert r.returncode == 0, r
        r = run("--require", *extra, "sub/a/README.md", "sub/c.md")
        assert r.returncode == 1, r
    # Paths are taken relative to the current folder inside the repository, in both modes.
    for extra in ([], ["--rev", "HEAD"]):
        r = run(*extra, "README.md", cwd=str(root / "sub/a"))
        assert r.returncode == 0 and "OK README.md" in r.stdout, r
    # --rev reads the committed tree, not the working tree.
    (root / "sub/a/lean/T.lean").unlink()
    r = run("sub/a/README.md")
    assert r.returncode == 1 and "does not exist in the working tree" in r.stdout, r
    r = run("--rev", "HEAD", "sub/a/README.md")
    assert r.returncode == 0, r
    r = run("--rev", "nope", "sub/a/README.md")
    assert r.returncode != 0 and "not a commit" in (r.stdout + r.stderr), r
    r = run("--dry-run", "--rev", "HEAD", "sub/missing.md")
    assert r.returncode == 0 and "FAIL sub/missing.md:1:" in r.stdout, r
    assert "Traceback" not in r.stderr, r

total = sum(count.values())
print(f"PASS test_grade_format.py: {total} text cases ({count['OK']} OK, {count['NONE']} NO-STRUCTURED-GRADE, {count['FAIL']} FAIL) + command-line controls")
