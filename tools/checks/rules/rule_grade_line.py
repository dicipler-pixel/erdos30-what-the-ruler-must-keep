# SCRIPT: rule_grade_line.py
"""R15 one-grade-vocabulary (REVIEW.md W18, W41, W68): a submission README must carry a grade, in the labels of
.github/pull_request_template.md (its `Grade:` line is the single source: proved / exhaustively replayed / measured /
open; submissions/README.md and CONTRIBUTING.md rule 5 after #22 list the same four). The older R4 only looks for the
substring 'open' or 'proved' anywhere, which 'improved' or 'open problems' satisfies.

Where the grade may sit (both forms occur in the merged READMEs):
  1. a block: a line that opens with 'Grade', 'Scope and grade', 'Scope / grade' or 'Kind of claim' (bold or not),
     and the lines directly under it up to the next blank line or heading ('**Grade:** ...', '**Scope and grade:** ...',
     '**Scope / grade.**' with a bullet list, '**Grade.** *Proved* ...'); or
  2. labelled paragraphs that open with a bold label and a colon, '**Proved:**', '**Exhaustively replayed:**',
     '**Measured:**', '**Open:**' (the form of dot-labelled-overlap-sieve).
The block (or the labelled paragraphs) must use at least one label. Accepted spellings of a label: proved, proof;
exhaustively replayed, exhaustive replay, exhaustive finite replay; measured; open (but not 'open problems', 'open list': the W18 trap). 'computed exhaustively' (the old
CONTRIBUTING.md wording, still in merged READMEs next to 'proved') is allowed in a README but does not count as a label
on its own, so a README whose only grade is 'computed exhaustively' fails: that was the stale claim of 9eac104/5e736f9."""
import re
from _lib import run

SPELLING = {
    "proved": r"prove[ds]?|proof",
    "exhaustively replayed": r"exhaustive(?:ly)?(?:\s+finite)?\s+replay(?:ed)?",
    "measured": r"measured?",
    "open": r"open(?!\s+(?:problems?|questions?|lists?|source))",
}
OPENER = re.compile(r"\W*(?:scope\s*(?:and|/|&)\s*grade|grade|kind of claim)\b", re.I)

def vocabulary(c):
    t = c.text(".github/pull_request_template.md", c.base) or ""
    m = re.search(r"Grade:\s*(.+)", t)
    labels = [w.strip().lower() for w in m.group(1).split("/")] if m else list(SPELLING)
    return labels or list(SPELLING)

def block(lines, vocab):
    g = []
    for i, l in enumerate(lines):
        if opener := OPENER.match(l):
            g.append(l[opener.end():])
            for l2 in lines[i + 1:]:
                if not l2.strip() or l2.startswith("#"):
                    break
                g.append(l2)
    labelled = [l for l in lines if re.match(r"\s*\*\*\s*(?:" + "|".join(re.escape(v) for v in vocab) + r")\s*:\s*\*\*", l, re.I)]
    return g + labelled

def rule(c):
    vocab = vocabulary(c)
    pats = [SPELLING.get(w, re.escape(w)) for w in vocab]
    for p in c.touched():
        if not re.fullmatch(r"submissions/[^/]+/README\.md", p):
            continue
        g = block((c.text(p) or "").splitlines(), vocab)
        if not g:
            yield "FAIL", (f"{p} has no grade. Fix: add a line `**Grade:** {' / '.join(vocab)}` (one label per claim), "
                           f"or bold labelled paragraphs such as `**{vocab[0].capitalize()}:** ...`.")
            continue
        candidates = [re.sub(r"^\s*(?:[-+*]\s+)?[.:\s*_]*", "", line) for line in g]
        if not any(re.match(r"(?:" + pat + r")\b", value, re.I)
                   for value in candidates for pat in pats):
            yield "FAIL", (f"{p}: the grade uses none of: {', '.join(vocab)}. Fix: use those words "
                           f"('computed exhaustively' alone is the old wording; write 'exhaustively replayed').")

run("R15 one-grade-vocabulary", rule)
