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

EVIDENCE = {"lean/T.lean", "receipt.out", "replay/run.py", "proof.txt"}


def exists(v):
    return True if v in EVIDENCE else f"Evidence '{v}' does not exist"


P = "- Grade: proved\n- Status: current\n- Evidence: lean/T.lean\n"
OP = "- Grade: open\n- Status: current\n"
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
    P + "- Note: No Sidon set satisfies these conditions.\n",
    P + "- Note: not proved\n",
    P + "- Note: This is not verified, never measured, pending, TBD, retracted.\n",
    P + "- Note: Grade: open\n",
    OP + "- Note: unproved\n",
    OP,
    "- Grade: open\n- Status: under-review\n- Evidence: receipt.out\n- Note: none of the 945 vectors completes\n",
    "- Grade: measured\n- Status: retracted\n- Evidence: receipt.out\n- Note: The table was wrong; see the erratum.\n",
    "- Grade: exhaustively-replayed\n- Status: superseded\n- Evidence: replay/run.py\n",
    "- Grade: computed-exhaustively\n- Status: current\n- Evidence: replay/run.py\n- Note: L(13) cannot be 62.\n",
    "# Title\n\nSome prose.\n\n" + P + "\nMore prose. Status: anything here is prose.\n",
    "# Title\n" + P,
    P + "- Note: \u00ac (\u2203 s, Sidon s) \x60no_sidon_7\x60 <b>holds</b>\n",
):
    case(text, "OK")

# Design C: multi-line historical wording kept verbatim outside the block, in a fence when it holds a grade line.
for text in (
    P + "\n## Original grade (verbatim)\n\n\x60\x60\x60text\n**Grade:** proved, though not\nverified\n\x60\x60\x60\n",
    P + "\n\x60\x60\x60\nGrade: measured, but not yet\nmeasured\n- Grade: open\n\x60\x60\x60\n",
    P + "\n~~~text\nScope and grade: exact proof of the exclusion rule.\nGrade: exhaustively replayed\n~~~\n",
    P + "\nThe original paragraph said the bounds were\nchecked by two methods, over several lines.\n",
    OP + "\n\x60\x60\x60\x60md\n\x60\x60\x60\n- Grade: proved\n\x60\x60\x60\n\x60\x60\x60\x60\n",
):
    case(text, "OK")
# ...but a historical grade line left visible next to a block is a second grade (G3).
case(P + "\nGrade: proved, though not\nverified\n", "FAIL", "G3", 5)

# NO-STRUCTURED-GRADE: free-text grades (the 13 dry-run files' shapes) and documentation examples.
for text in (
    "", "No grade here.\n", "**Grade:** proved for the bounds in this inventory.\n",
    "Grade. Proved for the reconstruction.\n", "Scope and grade: exact proof of the exclusion rule.\n",
    "# Window ledger\n\nGrade: open\n\n13 December 2026.\n",
    "of one Sidon set.\n\nGrade: proved\n\n**Scope.** Finite Sidon sets.\n",
    "Carry / Check.\n\nGrade: measured\n\nThis checks schema only.\n",
    "Pairs.\n\nGrade: exhaustively replayed\n\nFor this fixed separator.\n",
    "**Author:** Open Math.\nScope: integer arithmetic.\nGrade: exhaustively replayed\nThe check is exhaustive.\n",
    "# Zero Hour\n\nGrade: exhaustively replayed\n\nJeromie Beasley\n",
    "Grade: proved, though not\nverified\n", "Grade: measured, but not yet\nmeasured\n",
    "**Grade:** proved\n", "  Grade: proved\n", "\x60Grade: proved\x60\n", "<b>Grade:</b> proved\n",
    "\x60\x60\x60\n- Grade: proved\n- Status: current\n\x60\x60\x60\n", "~~~md\n- Grade: open\n~~~\n",
    "    - Grade: proved\n", "- Grade proposals are discussed below.\n",
    "Grade: open\n<!--\nunclosed comment in a legacy file\n",
    "\ufeffGrade: open\n",
):
    case(text, "NONE")

# Free-text list items that only start with '- Grade:' (the PR template's line, legacy notes): legacy, not
# attempts, so NO-STRUCTURED-GRADE; never OK. Each gains Status/Evidence/Note companions => strict FAIL below.
for text in (
    "## Scope and grade\n- Scope: linear rulers / cyclic planar sets (which orders) / other:\n"
    "- Grade: proved / exhaustively replayed / measured / open\n",
    "- Grade: proved, though not\nverified\n",
    "- Grade: measured, but not yet\nmeasured\n",
    "- Grade: proved for k up to 9\n",
    "- Grade: open problem; see below\n",
    "Notes:\n\n- Grade: computed exhaustively at q=25\n- Scope: finite\n",
):
    case(text, "NONE")
for text in (
    P + "\n- Grade: proved / exhaustively replayed / measured / open\n",
    OP + "\n- Grade: proved for k up to 9\n",
):
    case(text, "FAIL", "G3")
for text in (
    "- Grade: proved, though not\n- Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved for k up to 9\n- Evidence: lean/T.lean\n",
    "- Grade: open problem\n- Note: see below\n",
):
    case(text, "FAIL", "G6")

# GPT's split-line cases in the new form: never OK.
for text, rule, line in (
    ("- Grade: proved, though not\nverified\n- Status: current\n- Evidence: lean/T.lean\n", "G6", 1),
    ("- Grade: measured, but not yet\nmeasured\n- Status: current\n- Evidence: receipt.out\n", "G6", 1),
    ("- Grade: proved\nverified\n- Status: current\n- Evidence: lean/T.lean\n", "G5", 2),
    ("- Grade: proved\n  verified\n- Status: current\n- Evidence: lean/T.lean\n", "G5", 2),
    ("- Grade: proved\n- Status: current, though not\nverified\n- Evidence: lean/T.lean\n", "G7", 2),
    (P + "- Note: fine\nbut not verified\n", "G5", 5),
    (P + "- Note: fine\n  but not verified\n", "G5", 5),
):
    case(text, "FAIL", rule, line)

# Missing field.
for text, rule in (
    ("- Grade: proved\n- Evidence: lean/T.lean\n", "G4"),
    ("- Grade: open\n", "G4"),
    ("- Grade: open\n- Note: unproved\n", "G4"),
    ("- Grade: proved\n- Status: current\n", "G10"),
    ("- Grade: measured\n- Status: current\n- Note: see the receipt\n", "G10"),
    ("- Grade: exhaustively-replayed\n- Status: current\n", "G10"),
    ("- Grade: computed-exhaustively\n- Status: superseded\n", "G10"),
    ("- Grade: proved\n\n- Status: current\n- Evidence: lean/T.lean\n", "G4"),
):
    case(text, "FAIL", rule)

# Duplicate field or block: any second grade, decorated or not (defect 3).
for text, rule in (
    (P + "- Status: current\n", "G4"),
    ("- Grade: proved\n- Status: current\n- Status: retracted\n- Evidence: lean/T.lean\n", "G4"),
    (P + "- Evidence: receipt.out\n", "G4"),
    (P + "- Note: a\n- Note: b\n", "G4"),
    ("- Grade: proved\n- Grade: open\n- Status: current\n- Evidence: lean/T.lean\n", "G4"),
    (P + "\n" + OP, "G3"),
    (OP + "\nText.\n\n" + P, "G3"),
    (P + "\n**Grade:** open pending\n", "G3"),
    (P + "\n- **Grade:** open\n", "G3"),
    (P + "\n* Grade: open\n", "G3"),
    (P + "\n  - Grade: open\n", "G3"),
    (P + "\n1. Grade: open\n", "G3"),
    (P + "\n> Grade: open\n", "G3"),
    (P + "\n> - Grade: open\n", "G3"),
    (P + "\nGrade: open\n", "G3"),
    (P + "\nGrade. Proved for the reconstruction.\n", "G3"),
    (P + "\n<b>Grade:</b> open\n", "G3"),
    (P + "\n\x60Grade: open\x60\n", "G3"),
    (P + "\n  **grade** : open, with extra words after it\n", "G3"),
    ("**Grade:** measured\n\n" + P, "G3"),
    (P + "\n-\u00a0Grade: open\n", "G3"),
):
    case(text, "FAIL", rule)

# Attempts at the structured form written wrongly, with no valid block: FAIL, not ignored.
for text in (
    "* Grade: proved\n", "+ Grade: proved\n", "1. Grade: proved\n", "-  Grade: proved\n", "-\tGrade: proved\n",
    "  - Grade: proved\n", "- **Grade:** proved\n", "- \x60Grade: proved\x60\n", "> - Grade: proved\n",
    "- grade: proved\n", "- GRADE: open\n",
):
    case(text, "FAIL", "G2")
case("- Grade:proved\n- Status: current\n- Evidence: lean/T.lean\n", "FAIL", "G5", 1)

# Placement of the block itself.
for text in (
    "Intro line\n" + P,
    "- Scope: linear rulers\n" + P,
    "Some text:\n" + OP,
    "> quoted\n" + OP,
    "| a | b |\n" + OP,
):
    case(text, "FAIL", "G2")

# Wrong order.
for text in (
    "- Grade: proved\n- Evidence: lean/T.lean\n- Status: current\n",
    "- Grade: proved\n- Status: current\n- Note: x\n- Evidence: lean/T.lean\n",
    "- Grade: open\n- Note: x\n- Status: current\n",
    "- Grade: proved\n- Note: x\n- Evidence: lean/T.lean\n- Status: current\n",
    "- Grade: measured\n- Evidence: receipt.out\n- Note: x\n- Status: current\n",
):
    case(text, "FAIL", "G4")

# Unknown or decorated label.
for v in ("proofed", "Proved", "PROVED", "proven", "verified", "conjectured", "replayed", "open-ish", "proved-",
          "exhaustively replayed"):
    case(f"- Grade: {v}\n- Status: current\n- Evidence: lean/T.lean\n", "FAIL", "G6", 1)

# Unknown status.
for v in ("active", "Current", "draft", "under review", "retracted.", "current, pending", "published"):
    case(f"- Grade: proved\n- Status: {v}\n- Evidence: lean/T.lean\n", "FAIL", "G7", 2)

# Anything after the label on the Grade line.
for v in ("proved.", "proved (Lean)", "proved, not", "proved # 1", "proved;", "proved and measured", "open, with no evidence"):
    case(f"- Grade: {v}\n- Status: current\n- Evidence: lean/T.lean\n", "FAIL", "G6", 1)

# Field syntax inside the block: exact list item, name, one ASCII space, no invisible characters.
for text in (
    "- Grade: proved\n* Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n-  Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n- status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n- Status:current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n- Status : current\n- Evidence: lean/T.lean\n",
    "- Grade:  proved\n- Status: current\n- Evidence: lean/T.lean\n",
    "- Grade:\tproved\n- Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved \n- Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n  - Status: current\n- Evidence: lean/T.lean\n",
    P + "- Note:\n",
    P + "- Note: \n",
    P + "- Note: \u00a0text\n",
    P + "- Note: text\u00a0\n",
    P + "- Note:\u00a0text\n",
    P + "- Note: te\u200bxt\n",
    P + "- Note: \u2003text\n",
    P + "- Note: text\u202e\n",
    "- Grade: proved\n- Status: \u00a0current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n- Status: current\n- Evidence: lean/T.lean\u200b\n",
):
    case(text, "FAIL", "G5")

# Extra items or text continuing the block.
for text, line in (
    ("- Grade: proved\n- Status: current\nretracted\n- Evidence: lean/T.lean\n", 3),
    ("- Grade: proved\n- Status: current\n- Evidence: lean/\nT.lean\n", 4),
    (P + "- Note: first line\nsecond line\n", 5),
    (P + "- Note: first line\n- a list item\n", 5),
    (P + "- Scope: linear rulers\n", 4),
    (P + "* another item\n", 4),
):
    case(text, "FAIL", "G5", line)

# Defect 1: mid-line HTML in prose hides nothing; the block after it is valid.
for text in (
    "Example \x60<!--\x60 in prose.\n\n" + OP,
    "Example \x60x\x60<!--\x60y\x60 in prose.\n\n" + OP,
    "Example <!-- in prose.\n\n" + OP,
    "Example <pre> in prose.\n\n" + OP,
    "Text with <textarea> mid-line.\n\n" + OP,
    "See <script> and <style> inline.\n\n" + OP,
    "a <!-- b --> c\n\n" + P,
    "Paragraph ending <pre>\nmore prose </code>\n\n" + OP,
    "Inline <code>x</code> and <!--\n\n" + P,
    "<!-- a closed comment -->\n\n" + OP,
    "<pre>\ncode\n</pre>\n\n" + OP,
    "\x60\x60\x60\n<!--\n\x60\x60\x60\n\n" + OP,
    "<details>\n<summary>More</summary>\n\n" + OP + "\n</details>\n",
):
    case(text, "OK")

# Defect 4: hidden regions, mismatched or unclosed delimiters next to a grade: FAIL, never guessed.
for text in (
    "<pre>\n</code>\n" + OP + "</pre>\n",
    "<pre>\n</code>\n" + OP + "\n</pre>\n",
    "<pre>\n" + OP + "</textarea>\n",
    "<textarea>\n</pre>\n" + OP + "</textarea>\n",
    "<!--\n" + OP,
    "<!--\n" + OP + "-->\n",
    "<pre>\n" + OP,
    "\x60\x60\x60foo\x60bar\n" + OP + "\n\x60\x60\x60\n" + P,
    "\x60\x60\x60\n" + P,
    "<details>\n" + OP + "</details>\n",
    "<div>\n" + P,
    "<?php\n" + OP + "?>\n",
    "<![CDATA[\n" + OP + "]]>\n",
    "<!DOCTYPE x\n" + OP + ">\n",
    P + "\n<!--\n" + OP + "-->\n",
    P + "\n<pre>\n**Grade:** open\n</pre>\n",
):
    case(text, "FAIL", "G2")

# Evidence path form and existence (root-relative).
for v, rule in (
    ("missing.lean", "G9"), ("lean/Missing.lean", "G9"), ("/etc/passwd", "G8"), ("/lean/T.lean", "G8"),
    ("../lean/T.lean", "G8"), ("lean/../lean/T.lean", "G8"), ("lean/..", "G8"), ("https://example.com/T.lean", "G8"),
    ("file:lean/T.lean", "G8"), ("C:\\lean\\T.lean", "G8"), ("C:/lean/T.lean", "G8"), ("lean\\T.lean", "G8"),
    ("./lean/T.lean", "G8"), ("lean//T.lean", "G8"), ("lean/", "G8"), ("lean/T .lean", "G8"),
    ("\x60lean/T.lean\x60", "G8"), ("[T](lean/T.lean)", "G8"), ("//host/share", "G8"),
):
    case(f"- Grade: proved\n- Status: current\n- Evidence: {v}\n", "FAIL", rule, 3)
case("- Grade: open\n- Status: current\n- Evidence: ../x\n", "FAIL", "G8", 3)

# CRLF and encoding: LF only, by rejection.
for text in (
    P.replace("\n", "\r\n"),
    "- Grade: proved\r\n- Status: current\n- Evidence: lean/T.lean\n",
    "- Grade: proved\n- Status: current\r\n- Evidence: lean/T.lean\n",
    "- Grade: open\n- Status: current\r\n",
    "Title\r\n\r\n" + P.replace("\n", "\r\n"),
):
    case(text, "FAIL", "G1")
case("Title\r\n\r\n" + P, "OK")  # CRLF outside the block is not this checker's business
case("\ufeff" + P, "FAIL", "G1")

# Command line: both modes, one evidence policy (defect 2), root-relative evidence, totals and exit codes.
with TemporaryDirectory() as d:
    root = Path(d)

    def git(*a):
        subprocess.run(["git", *a], cwd=d, check=True, capture_output=True)

    def run(*a, cwd=d):
        env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
        return subprocess.run([sys.executable, "-B", str(HERE / "grade_format.py"), *a], cwd=cwd, env=env,
                              capture_output=True, text=True)

    def block(ev):
        return f"- Grade: proved\n- Status: current\n- Evidence: {ev}\n"

    git("init", "-q")
    (root / "sub/a/lean").mkdir(parents=True)
    (root / "proof.txt").write_text("p\n")
    (root / "sub/a/lean/T.lean").write_text("theorem t : True := trivial\n")
    (root / "tool.sh").write_text("#!/bin/sh\n")
    (root / "tool.sh").chmod(0o755)
    os.symlink("../", root / "sub/updir")                 # symlinked directory (GPT's fixture)
    os.symlink("a", root / "sub/alias")                    # symlinked directory inside the repo
    os.symlink("proof.txt", root / "plink.txt")            # symlinked file
    cases = {
        "sub/a/README.md": ("# A\n\n" + block("sub/a/lean/T.lean") + "- Note: No Sidon set satisfies these conditions.\n", "OK"),
        "sub/b.md": (block("sub/updir/proof.txt"), "symlink"),
        "sub/c.md": (block("sub/alias/lean/T.lean"), "symlink"),
        "sub/d.md": (block("plink.txt"), "symlink"),
        "sub/e.md": (block("sub/a"), "regular file"),
        "sub/f.md": (block("lean/T.lean"), "does not exist"),       # folder-relative no longer resolves
        "sub/g.md": (block("tool.sh"), "OK"),
        "sub/h.md": ("**Grade:** proved, though not\nverified\n", "NONE"),
    }
    for name, (text, _) in cases.items():
        (root / name).write_text(text)
    (root / "sub/z.md").write_bytes(b"- Grade: open\n- Status: current\n- Note: caf\xe9\n")
    git("add", "-A")
    git("-c", "user.name=F", "-c", "user.email=f@example.invalid", "commit", "-qm", "c1")
    (root / "untracked.txt").write_text("u\n")
    (root / "sub/u.md").write_text(block("untracked.txt"))
    names = list(cases) + ["sub/z.md"]
    for extra in ([], ["--rev", "HEAD"]):
        r = run("--dry-run", *extra, *names)
        assert r.returncode == 0 and not r.stderr, r
        out = r.stdout
        for name, (_, want) in cases.items():
            if want == "OK":
                assert f"OK {name}\n" in out, (extra, name, out)
            elif want == "NONE":
                assert f"NO-STRUCTURED-GRADE {name}\n" in out, (extra, name, out)
            else:
                lines = [l for l in out.splitlines() if l.startswith(f"FAIL {name}:3: G9 evidence-exists")]
                assert lines and want in lines[0], (extra, name, out)
        assert "FAIL sub/z.md:1: G1 encoding: not UTF-8" in out, out
        assert "9 files: 2 OK, 6 FAIL, 1 NO-STRUCTURED-GRADE (dry run; exit 0)" in out, (extra, out)
        r = run(*extra, *names)
        assert r.returncode == 1 and "(dry run" not in r.stdout, r
        r = run(*extra, "sub/a/README.md", "sub/h.md")
        assert r.returncode == 0, r
        r = run("--require", *extra, "sub/a/README.md", "sub/h.md")
        assert r.returncode == 1, r
        r = run(*extra, "README.md", cwd=str(root / "sub/a"))
        assert r.returncode == 0 and "OK README.md" in r.stdout, (extra, r)
    # Untracked evidence: FAIL in the working tree (not in git) and absent at HEAD; the modes agree.
    r = run("sub/u.md")
    assert r.returncode == 1 and "not tracked by git" in r.stdout, r
    git("add", "sub/u.md")
    git("-c", "user.name=F", "-c", "user.email=f@example.invalid", "commit", "-qm", "c2")
    r = run("--rev", "HEAD", "sub/u.md")
    assert r.returncode == 1 and "does not exist at HEAD" in r.stdout, r
    # A file deleted from the working tree but still committed: the working tree is checked as it is.
    (root / "sub/a/lean/T.lean").unlink()
    r = run("sub/a/README.md")
    assert r.returncode == 1 and "not a regular file in the working tree" in r.stdout, r
    r = run("--rev", "HEAD", "sub/a/README.md")
    assert r.returncode == 0, r
    r = run("--rev", "nope", "sub/a/README.md")
    assert r.returncode != 0 and "not a commit" in (r.stdout + r.stderr), r
    r = run("--dry-run", "--rev", "HEAD", "--", "sub/missing.md")
    assert r.returncode == 0 and "FAIL sub/missing.md:1:" in r.stdout and "Traceback" not in r.stderr, r

total = sum(count.values())
print(f"PASS test_grade_format.py: {total} text cases ({count['OK']} OK, {count['NONE']} NO-STRUCTURED-GRADE, "
      f"{count['FAIL']} FAIL) + command-line controls")
