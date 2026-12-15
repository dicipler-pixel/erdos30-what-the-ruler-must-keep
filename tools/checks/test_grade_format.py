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

# Defect 1 (class): a second grade in any disguise fails G3. Renderer grammar decides what is visible, so every
# disguise the renderer undoes is undone here: entities (repeated, named, decimal, hex), escapes, markers, links.
DISGUISES = (
    "# Grade: proved", "## **Grade:** proved", "- ### Grade: proved", "- > Grade: proved", "- Grade&colon; proved",
    "- Grade&#58; proved", "- Grade\\: proved", "- [Grade](proof.txt): proved", "- - Grade: proved", "- [x] Grade: proved",
    "- Grade&amp;colon; proved", "- Grade&amp;amp;colon; proved", "- Grade&#x3a; proved", "- Grade&#X3A; proved",
    "- Gr&#97;de: proved", "Grade\uff1a proved", "\uff27rade: proved", "> > - Grade: open",
    "> 1. Grade: open", "1) Grade: open", "+ Grade: open", "* * Grade: open", "- [ ] Grade: open", "- [X] **Grade**: open",
    "<b>Grade</b>: proved", "- <i>Grade</i>: proved", "<span>Gr</span>ade: proved", "Gra\u200bde: proved",
    "\u2060Grade: proved", "Grade\u00a0: proved", "Grade\u2003: proved", "\u00a0\u00a0Grade: proved",
    "[Grade]: proved", "[Grade][ref]: proved", "![Grade](x.png): proved", "- _Grade_: proved", "- ~~Grade~~: proved",
    "- *Grade*: proved", "- \x60Grade\x60: proved", "- ** Grade ** : proved", "| Grade: proved |", "GRADE: proved",
    "grade : proved", "Grade. Proved for the reconstruction.", "- <!-- c --> Grade: proved", "> # Grade: proved",
    "- - - Grade: proved", "-\tGrade: proved", "\u00a0- Grade: proved", "Grade:\u200b proved",
)
for d in DISGUISES:
    case(OP + "\n" + d + "\n", "FAIL", "G3", 4)          # on its own paragraph (GPT's reproduction)
    case("# T\n\n" + d + "\n\n" + OP, "FAIL", "G3", 3)   # before the block
    case(OP + d + "\n", "FAIL")                            # glued to the block: still a failure
for d in DISGUISES[:10]:
    case(OP + d + "\n", "FAIL", "G3", 3)                   # glued lines are called a second grade too
# Setext heading text, and a quote or list item with a lazy continuation, are visible lines.
case(OP + "\nGrade: proved\n-----\n", "FAIL", "G3", 4)
case(OP + "\nGrade: proved\n=====\n", "FAIL", "G3", 4)
case(OP + "\n> Quote\nGrade: proved\n", "FAIL", "G3", 5)
case(OP + "\n- Item\nGrade: proved\n", "FAIL", "G3", 5)
# A disguised grade with no block at all: a list-shaped attempt is G2, a heading or plain line is legacy text.
for d in ("- ### Grade: proved", "- > Grade: proved", "- Grade&colon; proved", "- [x] Grade: proved", "- - Grade: proved",
          "- [Grade](proof.txt): proved"):
    case(d + "\n", "FAIL", "G2", 1)
for d in ("# Grade: proved", "## **Grade:** proved", "Grade&colon; proved", "Grade\\: proved", "[Grade](proof.txt): proved"):
    case(d + "\n", "NONE")

# Defect 3 (class): indented code is literal, not visible markdown. Both sides of every boundary.
for text in (
    "    Grade: proved\n\n" + OP,
    "    - Grade: proved\n\n" + OP,
    "\tGrade: proved\n\n" + OP,
    "  \t- Grade: proved\n\n" + OP,
    "    Grade: proved, though not\n    verified\n\n" + OP,
    "    Grade: proved\n\n    Status: retracted\n\n" + OP,                  # code across a blank line
    "# Original grade\n\n    **Grade:** proved\n\n" + OP,
    "# Original grade\n    **Grade:** proved\n\n" + OP,                       # a heading is not a paragraph
    "Title\n=====\n    Grade: proved\n\n" + OP,                               # nor is a setext heading
    "Intro\n\n    Grade: proved\n\n" + OP,                                    # blank line first: code
    "---\n    Grade: proved\n\n" + OP,                                        # nor a thematic break
    "- Intro\n\n      Grade: proved\n\n" + OP,                                # 4 beyond the item's content column
    "1. Intro\n\n       Grade: proved\n\n" + OP,
    "> x\n\n>     Grade: proved\n\n" + OP,                                    # code inside a quote
    "\x60\x60\x60\nGrade: proved\n\x60\x60\x60\n    Grade: open\n\n" + OP,
    OP + "\n        Grade: proved\n",                                         # after the block: 8 spaces, code in the item
    OP + "\n\x60\x60\x60text\nGrade: proved\n\x60\x60\x60\n",
):
    case(text, "OK")
for text, line in (
    ("Intro\n    Grade: proved\n\n" + OP, 2),                                 # cannot interrupt a paragraph
    ("Intro\n\tGrade: proved\n\n" + OP, 2),
    ("Intro\n    - Grade: proved\n\n" + OP, 2),
    ("- Intro\n\n    Grade: proved\n\n" + OP, 3),                             # continues the list item
    ("- Intro\n\n\tGrade: proved\n\n" + OP, 3),
    ("- Intro\n    Grade: proved\n\n" + OP, 2),
    ("1. Intro\n\n    Grade: proved\n\n" + OP, 3),
    ("- A\n  - B\n\n      Grade: proved\n\n" + OP, 4),                         # continues the nested item (content col 4)
    ("> Quote\n    Grade: proved\n\n" + OP, 2),                               # lazy continuation of a quote
    ("   Grade: proved\n\n" + OP, 1),                                         # 3 spaces is not code
    (OP + "\n    Grade: proved\n", 4),                                        # after the block: continues the last item
    (OP + "\n  Grade: proved\n", 4),
):
    case(text, "FAIL", "G3", line)
case("- Intro\n\n    Status: retracted\n\n" + OP, "FAIL", "G11", 3)
# After a fence closes, the list is over and 4 spaces is code again.
case("- Intro\n\x60\x60\x60\nx\n\x60\x60\x60\n    Grade: proved\n\n" + OP, "OK")

# Defect 4: a field outside the one block, or repeated in it, fails (G11 outside, G4 inside; Grade is G3).
for text, rule, line in (
    (OP + "\n- Status: retracted\n", "G11", 4),
    (OP + "\n- Status: current\n", "G11", 4),
    (OP + "\n- Evidence: proof.txt\n", "G11", 4),
    (OP + "\n- Note: second note\n", "G11", 4),
    ("- Status: retracted\n\n" + OP, "G11", 1),
    (OP + "\n\n\n- Status: retracted\n", "G11", 6),
    (OP + "\nText.\n\nStatus: retracted\n", "G11", 6),
    (OP + "\n**Status:** retracted\n", "G11", 4),
    (OP + "\n> Status: retracted\n", "G11", 4),
    (OP + "\n# Status: retracted\n", "G11", 4),
    (OP + "\n- Status&colon; retracted\n", "G11", 4),
    (OP + "\n- [Status](x): retracted\n", "G11", 4),
    (OP + "\n1. status : retracted\n", "G11", 4),
    (OP + "\n\uff33tatus\uff1a retracted\n", "G11", 4),
    (OP + "\n<b>Status</b>: retracted\n", "G11", 4),
    (OP + "\n- Evidence\u200b: proof.txt\n", "G11", 4),
    (OP + "\n- Status: retracted\n- Note: x\n", "G11", 4),
    (P + "\n- Note: after the block\n", "G11", 5),
    ("- Grade: open\n- Status: current\n- **Status:** retracted\n", "G5", 3),
    ("- Grade: open\n- Status: current\n- Status: retracted\n", "G4", 3),
    ("- Grade: open\n- Status: current\n- Note: a\n- Note: b\n", "G4", 4),
    ("- Grade: open\n- Status: current\n- Evidence: proof.txt\n- Evidence: proof.txt\n", "G4", 4),
):
    case(text, "FAIL", rule, line)
# Fields mentioned where they are literal, hidden or mid-sentence stay fine.
for text in (
    OP + "\n\x60\x60\x60\n- Status: retracted\n\x60\x60\x60\n",
    OP + "\n~~~md\n- Grade: proved\n- Status: retracted\n~~~\n",
    OP + "\n    - Status: retracted\n".replace("    ", "        ", 1),
    OP + "\nThe Status: field is documented below, and a Note: may follow.\n",
    OP + "\nStatus of the proof: see above. Notes: none. Evidence is in the folder.\n",
    OP + "\nGrades are explained in CONTRIBUTING; the grade of this packet is above.\n",
    OP + "- Note: Grade: proved\n",
    OP + "- Note: the old Grade: proved line and Status: retracted are history\n",
    OP + "- Note: -5 < x and -x > -5 so -(-5) = 5; not proved: unproved\n",
    OP + "- Note: - Grade: proved\n",
    OP + "\nAs a check, -1 + 2 = 1 and -x < 0 for x > 0.\n- 1 + 2 is three\n",
    "# Status\n\n" + OP,                                                    # heading words alone, no colon
    "Status report\n\n" + OP,
    "Note that this is prose.\n\n" + OP,
):
    case(text, "OK")

# GPT review of 22654abd, defect 1: delimiters are only delimiters outside quotes.
QUOTED = (
    '- <span title="a>b">Grade</span>: proved',
    '- [Grade](proof.txt "a)b"): proved',
    "- <span title='a>b'>Grade</span>: proved",
    "- [Grade](proof.txt 'a)b'): proved",
    '- [Grade](<proof.txt> "a)b"): proved',
    '- [Grade](proof.txt "a\\"b"): proved',
    "- [Grade](proof.txt 'a\\'b'): proved",
    '- [Grade](proof.txt (a\\)b)): proved',
    '- ![Grade](x "a)b"): proved',
    "- ![Grade](x 'a)b'): proved",
    '- [Grade][ref]: proved',
    '- [Grade][]: proved',
    '- [Grade](proof.txt "a)b"): proved',
    '- <span title="a>b" data-x=\'c>d\' hidden>Grade</span>: proved',
    '- <a href="x>y">Grade</a>: proved',
    "- <a href='x>y' title=\"p>q\" id=z>Grade</a>: proved",
    '- <span title="a>b"/>Grade: proved',
    '- <SPAN TITLE="a>b">Grade</SPAN>: proved',
    '- [Grade](proof.txt  "a)b"  ): proved',
    '- [Grade](proof.txt (title)): proved',
    '- [Grade](pr\\)oof.txt "a)b"): proved',
    '- **[Grade](proof.txt "a)b")**: proved',
    '> [Grade](proof.txt "a)b"): proved',
)
for d in QUOTED:
    case(OP + "\n" + d + "\n", "FAIL", "G3", 4)
    case("# T\n\n" + d + "\n\n" + OP, "FAIL", "G3", 3)
for d in ('- [Status](proof.txt "a)b"): retracted', '- <span title="a>b">Status</span>: retracted',
          '- [Note](<x> \'t)t\'): hi', '- [Evidence](x "a)b"): proof.txt'):
    case(OP + "\n" + d + "\n", "FAIL", "G11", 4)
# Not links or tags, so the text stays as written and is not a grade: an unquoted attribute ends at '>',
# a parenthesised title may not contain '(' , and an unclosed quote is not a tag.
for d in ('- <span title=a>b>Grade</span>: proved',):
    case(OP + "\n" + d + "\n", "OK")

# Defect 2: invisible regions are skipped by one rule everywhere, never decoded, never G12.
DEEP = "- Grade&" + "amp;" * 1001 + "colon; proved"
BT = "\x60\x60\x60"
for fence in (BT, "~~~", BT + "text"):
    close = fence[:3]
    for text in (
        fence + "\n" + DEEP + "\n" + close + "\n\n" + OP,
        OP + "\n" + fence + "\n" + DEEP + "\n" + close + "\n",
        OP + "\n" + fence + "\n" + DEEP + "\n" + close + "\n\n" + "Text.\n",
        "# T\n\n" + fence + "\n" + DEEP + "\n" + close + "\n\n" + OP + "\n" + fence + "\n" + DEEP + "\n" + close + "\n",
    ):
        case(text, "OK")
for text in (
    "    " + DEEP + "\n\n" + OP,
    OP + "\n        " + DEEP + "\n",
    "<!--\n" + DEEP + "\n-->\n\n" + OP,
    OP + "\n<!--\n" + DEEP + "\n-->\n",
    "<pre>\n" + DEEP + "\n</pre>\n\n" + OP,
    OP + "\n<pre>\n" + DEEP + "\n</pre>\n",
):
    case(text, "OK")
# Outside invisible regions the same line is still unreadable and fails G12, wherever the block sits.
for text in (DEEP + "\n\n" + OP, OP + "\n" + DEEP + "\n"):
    case(text, "FAIL", "G12")
# A visible unreadable line after the block is still caught (the 'or' short-circuit used to skip it).
case(OP + "\n" + DEEP + "\n", "FAIL", "G12", 4)

# Defect 3: long numeric references decode by value; leading zeros do not matter.
for zeros in (0, 1, 10, 4290, 4300, 5000, 100000):
    case(OP + "\n- Grade&#" + "0" * zeros + "58; proved\n", "FAIL", "G3", 4)
    case(OP + "\n- Grade&#x" + "0" * zeros + "3a; proved\n", "FAIL", "G3", 4)
    case(OP + "\n- Status&#" + "0" * zeros + "58; retracted\n", "FAIL", "G11", 4)
for big in ("&#" + "9" * 5000 + ";", "&#x" + "f" * 5000 + ";", "&#1114112;", "&#xD800;", "&#0;"):
    case(OP + "\n- Grade" + big + " proved\n", "OK")  # becomes U+FFFD, not a colon
case(OP + "\n- Grade&#0000058 proved\n", "FAIL", "G3", 4)
import html as _html
import random as _random
_random.seed(11)
_names = ["amp", "colon", "copy", "not", "notin", "AMP", "lt", "nbsp", "zzzz", "Semi"]
for _ in range(3000):
    parts = []
    for _k in range(_random.randint(0, 6)):
        r = _random.random()
        if r < 0.3:
            parts.append("&" + _random.choice(_names) + _random.choice([";", ""]))
        elif r < 0.6:
            parts.append("&#" + "0" * _random.randint(0, 3) + _random.choice(["58", "0", "128", "1", "x3a", "xD800", "1114112", "13", "X3A", "9", "32"]) + _random.choice([";", ""]))
        else:
            parts.append(_random.choice("abc :;&#"))
    s = "".join(parts)
    assert g.unescape(s) == _html.unescape(s), s
    count["OK"] += 0

# Length caps (GPT review of 7df96ee4): the checker never stops reading early. visible() used to read only
# line[:400], so a second grade with 393 spaces before its colon passed; _clean() stopped after 8 passes.
def nest_colon(depth):
    x = "&colon;"
    for _ in range(depth):
        x = "&amp;" + x[1:]
    return x

PADS = {
    "spaces": lambda n: " " * n,
    "tabs": lambda n: "\t" * n,
    "nbsp": lambda n: "\u00a0" * n,
    "zero-width": lambda n: "\u200b" * n,
    "mixed": lambda n: (" \t\u00a0\u200b") * (n // 4) + " " * (n % 4),
    "entity-space": lambda n: "&#32;" * n,
    "entity-nbsp": lambda n: "&nbsp;" * n,
    "entity-nested": lambda n: "&amp;nbsp;" * n,
}
for pad, make in PADS.items():
    for n in (392, 393, 400, 401, 1000, 100000):
        case(OP + "\n- Grade" + make(n) + ": proved\n", "FAIL", "G3", 4)
        case(OP + "\n- Grade" + make(n) + ". proved\n", "FAIL", "G3", 4)
        for f in ("Status", "Evidence", "Note"):
            case(OP + "\n- " + f + make(n) + ": x\n", "FAIL", "G11", 4)
            case("- " + f + make(n) + ": x\n\n" + OP, "FAIL", "G11", 1)
# Long comments, tags and links before the field name are read whole too.
for n in (10, 393, 400, 401, 5000):
    case(OP + "\n- <!--" + "x" * n + "--> Status: retracted\n", "FAIL", "G11", 4)
    case(OP + "\n- <span title='" + "x" * n + "'>Grade</span>: proved\n", "FAIL", "G3", 4)
    case(OP + "\n- [Grade](" + "x" * n + "): proved\n", "FAIL", "G3", 4)
    case(OP + "\n" + "> " * n + "Grade: proved\n", "FAIL", "G3", 4)
    case(OP + "\n" + "- " * n + "Status: retracted\n", "FAIL", "G11", 4)
# Deep entity nesting: 8 passes used to be the silent limit.
for depth in (6, 7, 8, 9, 20, 200):
    case(OP + "\n- Grade" + nest_colon(depth) + " proved\n", "FAIL", "G3", 4)
    case(OP + "\n- Status" + nest_colon(depth) + " retracted\n", "FAIL", "G11", 4)
# Very long lines: a second grade or field at the far end, and long lines that are not fields.
case(OP + "\n- Grade" + " " * 100000 + ": proved\n", "FAIL", "G3", 4)
case(OP + "\n" + "x" * 100000 + "\n", "OK")
case(OP + "\n" + "[" * 100000 + "\n", "OK")
case(OP + "\n" + "<a " * 30000 + "\n", "OK")
case(OP + "\n" + "&" * 100000 + "\n", "OK")
# Long legitimate Notes stay OK, inside the block, including one that mentions Grade: mid-sentence.
case(OP + "- Note: " + "word " * 20000 + "end\n", "OK")
case(OP + "- Note: the old Grade: proved line" + " and more words" * 10000 + "\n", "OK")
case(P + "- Note: " + "\u00ac (\u2203 s) " * 5000 + "x\n", "OK")
# A line that cannot settle within the pass limit fails loudly (G12), never skipped.
case(OP + "\n- Grade" + nest_colon(g.MAX_ROUNDS + 5) + " proved\n", "FAIL", "G12", 4)
case("- Grade" + nest_colon(g.MAX_ROUNDS + 5) + " proved\n", "FAIL", "G12", 1)

# GPT review of db2e4029: markup delimiters must be recognised on the RAW text, before entities are
# decoded, and backslash escapes inside <destinations> are content. Positive: the renderer shows a field.
BS = chr(92)
RAW_POSITIVE = [
    '- <span title="a&quot;b">Grade</span>: proved',
    '- [Grade](x "a&quot;b"): proved',
    '- [Grade](<' + 'x' + BS + '<y>): proved',
]
for d in RAW_POSITIVE:
    case(OP + "\n" + d + "\n", "FAIL", "G3", 4)
case(OP + "\n" + '- [Status](x "a&#34;b"): retracted' + "\n", "FAIL", "G11", 4)

DQE = ["&quot;", "&#34;", "&#x22;", "&#0034;"]
SQE = ["&apos;", "&#39;", "&#x27;"]
for f, v, rule in (("Grade", "proved", "G3"), ("Status", "retracted", "G11"), ("Evidence", "proof.txt", "G11"), ("Note", "hi", "G11")):
    for e in DQE:
        for d in ('- <span title="a' + e + 'b">' + f + '</span>: ' + v,
                  "- <span title='a" + e + "b'>" + f + "</span>: " + v,
                  '- <span id=z title="a' + e + 'b" hidden>' + f + '</span>: ' + v,
                  '- [' + f + '](x "a' + e + 'b"): ' + v,
                  "- [" + f + "](x 'a" + e + "b'): " + v,
                  '- [' + f + '](<x> "a' + e + 'b"): ' + v,
                  '- [' + f + '](x&quot;y): ' + v):
            case(OP + "\n" + d + "\n", "FAIL", rule, 4)
            case("# T\n\n" + d + "\n\n" + OP, "FAIL", rule, 3)
    for e in SQE:
        for d in ("- <span title='a" + e + "b'>" + f + "</span>: " + v,
                  '- <span title="a' + e + 'b">' + f + '</span>: ' + v,
                  "- [" + f + "](x 'a" + e + "b'): " + v,
                  '- [' + f + '](x "a' + e + 'b"): ' + v):
            case(OP + "\n" + d + "\n", "FAIL", rule, 4)
    for e in ("&lt;", "&#60;", "&#x3c;", BS + "<", "&gt;", "&#62;", "&#x3e;", BS + ">", BS + BS):
        case(OP + "\n- [" + f + "](<x" + e + "y>): " + v + "\n", "FAIL", rule, 4)
    for e in ("&lt;", "&gt;", "&quot;", "&#40;", "&#41;", BS + "(", BS + ")"):
        case(OP + "\n- [" + f + "](x" + e + "y): " + v + "\n", "FAIL", rule, 4)
    for e in ("&rpar;", "&#41;", BS + ")"):
        case(OP + "\n- [" + f + "](x (a" + e + "b)): " + v + "\n", "FAIL", rule, 4)
# Negative: the renderer shows literal text that does not start with a field name, so these stay OK.
for d in ('- <span title="a"b">Grade</span>: proved',
          "- <span title='a'b'>Grade</span>: proved",
          '- [Grade](x "a"b"): proved',
          "- [Grade](x 'a'b'): proved",
          '- [Grade](<x<y>): proved',
          '- [Grade](<a>b> "t)t"): proved',
          '- [Grade](x (a)b)): proved'):
    case(OP + "\n" + d + "\n", "OK")
# Fenced and indented copies of the entity forms stay invisible.
for d in RAW_POSITIVE:
    case(OP + "\n\x60\x60\x60\n" + d + "\n\x60\x60\x60\n", "OK")
    case("\x60\x60\x60\n" + d + "\n\x60\x60\x60\n\n" + OP, "OK")
    case("    " + d + "\n\n" + OP, "OK")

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

# Defect 2: evidence outside git cannot be shown to be tracked, so it fails in every mode (GPT's reproduction).
with TemporaryDirectory() as d:
    root = Path(d)
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1", "GIT_CEILING_DIRECTORIES": str(root.parent)}

    def run_here(*a, cwd=d):
        return subprocess.run([sys.executable, "-B", str(HERE / "grade_format.py"), *a], cwd=cwd, env=env,
                              capture_output=True, text=True)

    assert subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=d, env=env, capture_output=True).returncode != 0
    (root / "proof.txt").write_text("p\n")
    (root / "a.md").write_text("- Grade: proved\n- Status: current\n- Evidence: proof.txt\n")
    (root / "open.md").write_text("- Grade: open\n- Status: current\n")
    (root / "none.md").write_text("Grade: proved\n")
    for extra in ([], ["--require"]):
        r = run_here(*extra, "a.md")
        assert r.returncode == 1 and not r.stderr, r
        assert "FAIL a.md:3: G9 evidence-exists" in r.stdout and "not inside a git repository" in r.stdout, r
    r = run_here("--dry-run", "a.md", "open.md", "none.md")
    assert r.returncode == 0 and "FAIL a.md:3: G9" in r.stdout and "OK open.md" in r.stdout, r
    assert "1 OK, 1 FAIL, 1 NO-STRUCTURED-GRADE (dry run; exit 0)" in r.stdout, r
    r = run_here("--rev", "HEAD", "a.md")
    assert r.returncode != 0 and "needs a git repository" in (r.stdout + r.stderr), r
    # git init without tracking anything: the existing "not tracked" failure; with tracking: OK. The same in both modes.
    subprocess.run(["git", "init", "-q"], cwd=d, check=True, capture_output=True, env=env)
    r = run_here("a.md")
    assert r.returncode == 1 and "G9 evidence-exists" in r.stdout and "not tracked by git" in r.stdout, r
    subprocess.run(["git", "add", "-A"], cwd=d, check=True, capture_output=True, env=env)
    r = run_here("a.md")
    assert r.returncode == 0 and "OK a.md" in r.stdout, r
    subprocess.run(["git", "-c", "user.name=F", "-c", "user.email=f@example.invalid", "commit", "-qm", "c"], cwd=d,
                   check=True, capture_output=True, env=env)
    r = run_here("--rev", "HEAD", "a.md")
    assert r.returncode == 0 and "OK a.md" in r.stdout, r

# Defect 3 (continued): a long numeric reference no longer crashes, and one bad file never stops the run (G13).
import time as _time
with TemporaryDirectory() as d:
    root = Path(d)
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}

    def run_cli(*a):
        return subprocess.run([sys.executable, "-B", str(HERE / "grade_format.py"), *a], cwd=d, env=env,
                              capture_output=True, text=True)

    subprocess.run(["git", "init", "-q"], cwd=d, check=True, capture_output=True)
    (root / "proof.txt").write_text("p\n")
    big = "- Grade&#" + "0" * 5000 + "58; proved"
    (root / "a.md").write_text("- Grade: open\n- Status: current\n\n" + big + "\n")
    (root / "b.md").write_text("- Grade: open\n- Status: current\n")
    (root / "c.md").write_text("- Grade: proved\n- Status: current\n- Evidence: proof.txt\n")
    subprocess.run(["git", "add", "-A"], cwd=d, check=True, capture_output=True)
    for mode in ([], ["--require"], ["--dry-run"]):
        r = run_cli(*mode, "a.md", "b.md", "c.md")
        assert "Traceback" not in r.stderr, r
        assert "FAIL a.md:4: G3 one-block" in r.stdout, (mode, r)
        assert "OK b.md\n" in r.stdout and "OK c.md\n" in r.stdout, (mode, r)
        assert "3 files: 2 OK, 1 FAIL" in r.stdout, (mode, r)
        assert r.returncode == (0 if mode == ["--dry-run"] else 1), (mode, r)
    # An unexpected exception inside one file is reported as G13 for that file and the run goes on.
    saved = g.check_text

    def boom(text, exists):
        if "BOOM" in text:
            raise RuntimeError("synthetic failure")
        return saved(text, exists)

    g.check_text = boom
    (root / "boom.md").write_text("BOOM\n")
    import io
    import contextlib
    for mode, want in (([], 1), (["--require"], 1), (["--dry-run"], 0)):
        buf = io.StringIO()
        old_cwd = os.getcwd()
        os.chdir(d)
        try:
            with contextlib.redirect_stdout(buf):
                rc = g.main([*mode, "b.md", "boom.md", "c.md"])
        finally:
            os.chdir(old_cwd)
        out = buf.getvalue()
        assert rc == want, (mode, rc, out)
        assert "FAIL boom.md:1: G13 checker-error: unexpected RuntimeError" in out, (mode, out)
        assert "OK b.md\n" in out and "OK c.md\n" in out and "3 files: 2 OK, 1 FAIL" in out, (mode, out)
    g.check_text = saved

# Defect 4: every scan is linear. Pathological lines of 100,000 repetitions finish well under 2 seconds each.
OPB = "- Grade: open\n- Status: current\n\n"
for name, unit in (("[a](", "[a]("), ("[", "["), ("<a ", "<a "), ('<span title="', '<span title="'), ("](", "]("),
                   ("&#", "&#"), ("emphasis", "*a"), ("[a](<", "[a](<"), ('[a](b "', '[a](b "'), ("[a][", "[a]["),
                   ("- ", "- "), ("> ", "> "), ("[a](<b>", "[a](<b>"), ("&#0", "&#0")):
    text = OPB + unit * 100000 + "\n"
    t0 = _time.perf_counter()
    g.check_text(text, lambda v: True)
    dt = _time.perf_counter() - t0
    assert dt < 2.0, (name, dt)

# Entities and escapes inside titles, destinations and attributes: still linear, under 1 s each at 100,000.
TIMINGS = {}
for name, unit in (("[a](", "[a]("), ("[", "["), ("<a ", "<a "), ('<span title="', '<span title="'), ("](", "]("),
                   ("&#", "&#"), ("emphasis", "*a"), ("[a](<", "[a](<"), ('[a](b "', '[a](b "'), ("[a][", "[a]["),
                   ("- ", "- "), ("> ", "> "), ("[a](<b>", "[a](<b>"), ("&#0", "&#0"),
                   ("title entity", '[a](x "a&quot;'), ("title numeric", "[a](x 'a&#39;"),
                   ("dest escape", "[a](<x" + chr(92) + "<"), ("dest entity", "[a](<x&lt;"),
                   ("attr entity", '<span title="a&quot;'), ("attr escape", '<span title="a' + chr(92)),
                   ("bare <", "[a](b<"), ("backslash", chr(92)), ("entity amp", "&amp;"),
                   ("link title open", '[Grade](x "'), ("angle open", "[a](<")):
    text = OPB + unit * 100000 + "\n"
    t0 = _time.perf_counter()
    g.check_text(text, lambda v: True)
    dt = _time.perf_counter() - t0
    TIMINGS[name] = round(dt, 3)
    assert dt < 1.0, (name, dt)


# GPT review of 8f9c0a90: inline constructs spanning line breaks, and comment markers inside quoted
# attributes or other non-comment contexts. Each file is the OK block, a blank line, then the case.
NL = chr(10)
BQ = chr(96)
ML_POSITIVE = [
    # GPT's examples
    ("[Grade](x" + NL + "): proved", "G3"),
    ('<span title="<!--">Grade</span>: proved <!-- end -->', "G3"),
    # (a) constructs split across lines
    ('[Grade](x "t' + NL + 't"): proved', "G3"),
    ('[Grade](x' + NL + '"t"): proved', "G3"),
    ("[Grade](" + NL + "x): proved", "G3"),
    ("<span" + NL + 'title="x">Grade</span>: proved', "G3"),
    ('<span title="x' + NL + 'y">Grade</span>: proved', "G3"),
    ("<span" + NL + "title='x'" + NL + ">Grade</span>: proved", None),
    (BQ + "Grade" + NL + BQ + ": proved", "G3"),
    ("**Grade**" + NL + ": proved", "G3"),
    ("__Grade__" + NL + ": proved", "G3"),
    ("~~Grade~~" + NL + ": proved", "G3"),
    ("*Grade*" + NL + ": proved", "G3"),
    ("- [Grade](x" + NL + "  ): proved", "G3"),
    ("> [Grade](x" + NL + "> ): proved", "G3"),
    ("> [Grade](x" + NL + "): proved", "G3"),
    ("- - [Grade](x" + NL + "    ): proved", "G3"),
    ("1. [Grade](x" + NL + "   ): proved", "G3"),
    ("[Grade](x" + NL + "): proved" + NL + "===", "G3"),
    ("[Grade][r" + NL + "]: proved" + NL + NL + "[r]: /x", "G3"),
    ("[Status](x" + NL + "): retracted", "G11"),
    ("[Evidence](x" + NL + "): proof.txt", "G11"),
    ("[Note](x" + NL + "): hi", "G11"),
    ("[Grade](" + NL + "<x>): proved", "G3"),
    ("[Grade](" + NL + "<x y>): proved", "G3"),
    ("<b title='<'>Grade" + NL + " </b> : proved", "G3"),
    ("<b title='>" + NL + "   '>Evidence</b>:" + NL + "    proof.txt extra", "G11"),
    ("</b>Grade" + NL + ": proved", None),
    # (b) comment markers inside quoted attributes, titles and code spans
    ("<span title='<!--'>Grade</span>: proved <!-- end -->", "G3"),
    ('[Grade](x "<!--"): proved <!-- end -->', "G3"),
    ("[Grade](x '<!--'): proved <!-- end -->", "G3"),
    ('<span title="<!-->">Grade</span>: proved <!-- x -->', "G3"),
    ('<span' + NL + 'title="<!--">Grade</span>: proved <!-- end -->', "G3"),
    ('<b title="-->">Grade</b>: proved', "G3"),
    # text after the end marker of an HTML block on the same line
    ("<!-- a" + NL + "b --> Grade: proved", "G3"),
    ("<!-- a --> Grade: proved", "G3"),
    ("<!-- a" + NL + "b --> Status: retracted", "G11"),
    ("<? a" + NL + "b ?> Grade: proved", "G3"),
    ("<![CDATA[ a" + NL + "b ]]> Grade: proved", "G3"),
    ("<!DOCTYPE a" + NL + "b > Grade: proved", "G3"),
    ("<pre>" + NL + "</pre> Grade: proved", "G3"),
    ("<pre>x</pre> Status: retracted", "G11"),
    # fields a reader sees inside HTML blocks and table cells
    ("<div>" + NL + "Status: retracted" + NL + "</div>", "G11"),
    ("<div>Status: retracted</div>", "G11"),
    ("<details>" + NL + "Note: hi" + NL + "</details>", "G11"),
    ("<textarea>" + NL + "Status: retracted" + NL + "</textarea>", "G11"),
    ("a | b" + NL + "---|---" + NL + "x | Grade: proved", "G3"),
    ("| a | b |" + NL + "|---|---|" + NL + "| x | Status: retracted |", "G11"),
    # referenced footnote definitions are shown at the end of the document
    ("see[^1]" + NL + NL + "[^1]: Grade: proved", "G3"),
    ("see[^1]" + NL + NL + "[^1]: [Grade](x" + NL + "    ): proved", "G3"),
]
for body, rule in ML_POSITIVE:
    for text in (OPB + body + NL, body + NL + NL + OP):
        verdict, fails = g.check_text(text, exists)
        assert verdict == "FAIL", (text, verdict, fails)
        if rule:
            assert any(f[1].startswith(rule) for f in fails), (text, rule, fails)
        count["FAIL"] += 1

ML_NEGATIVE = [
    "[Gra" + NL + "de](x" + NL + "): proved",  # renders as "Gra de: proved"
    # the renderer shows these literally or hides them, so the OK block stays OK
    "[Grade](<x" + NL + "y>): proved",
    "[Grade](x" + NL + NL + "): proved",
    "[Grade](x" + NL + "- ): proved",
    "[Grade](x" + NL + "> ): proved",
    "[Grade]" + NL + "(x): proved",
    BQ*3 + NL + "[Grade](x" + NL + "): proved" + NL + BQ*3,
    BQ + "<!--" + BQ + " x",
    "> [Grade](x" + NL + ">> ): proved",
    "Grade" + chr(92) + NL + ": proved",
    "Grade  " + NL + ": proved",
    "x" + NL + NL + "plain text" + NL + "continued",
]
for body in ML_NEGATIVE:
    case(OPB + body + NL, "OK")

# Multiline pathological inputs stay linear: under 1 s each at 100,000 characters or lines.
for name, unit in (("ml bracket", "[" + NL), ("ml lines", "ab" + NL), ("ml quote", "> a" + NL),
                   ("ml list", "- a" + NL), ("ml link open", "[a](x" + NL), ("ml tag attr", '<span title="a' + NL),
                   ("ml comment in attr", '<i x="<!--">' + NL), ("ml comment open", "<!--" + NL),
                   ("ml backtick", BQ + "a" + NL), ("repeated attr comment", '<span title="<!--">x</span> '),
                   ("footnote defs", "[^1]: a" + NL), ("hard breaks", "a  " + NL)):
    text = OPB + unit * 50000
    t0 = _time.perf_counter()
    g.check_text(text, lambda v: True)
    dt = _time.perf_counter() - t0
    TIMINGS[name] = round(dt, 3)
    assert dt < 1.0, (name, dt)


total = sum(count.values())
print(f"PASS test_grade_format.py: {total} text cases ({count['OK']} OK, {count['NONE']} NO-STRUCTURED-GRADE, "
      f"{count['FAIL']} FAIL) + command-line controls")
