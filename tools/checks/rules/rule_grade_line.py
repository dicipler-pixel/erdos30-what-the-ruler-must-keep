# SCRIPT: rule_grade_line.py
"""R15 one-grade-vocabulary (REVIEW.md W18, W41): a submission README has a block (the line that opens with 'Grade', plus the lines directly under it) (or 'Kind of
claim', 'Scope and grade') and uses the labels listed on the `Grade:` line of .github/pull_request_template.md, and none
of the retired CONTRIBUTING.md rule-5 words. The template is the single source of the vocabulary. The older R4 only looks
for the substring 'open' or 'proved' anywhere, which 'improved' or 'open problems' satisfies."""
import re
from _lib import run

RETIRED = ("computed exhaustively", "recorded from another run", "conjectured")

def vocabulary(c):
    t = c.text(".github/pull_request_template.md", c.base) or ""
    m = re.search(r"Grade:\s*(.+)", t)
    return [w.strip().lower() for w in m.group(1).split("/")] if m else ["proved", "exhaustively replayed", "measured", "open"]

def rule(c):
    vocab = vocabulary(c)
    for p in c.touched():
        if not re.fullmatch(r"submissions/[^/]+/README\.md", p):
            continue
        lines = (c.text(p) or "").splitlines()
        g = []
        for i, l in enumerate(lines):
            if re.match(r"\W*(scope\s*(and|/|&)\s*grade|grade|kind of claim)\b", l, re.I):
                g.append(l)
                for l2 in lines[i + 1:]:
                    if not l2.strip() or l2.startswith("#"):
                        break
                    g.append(l2)
        if not g:
            yield "FAIL", f"{p} has no line opening with 'Grade' ('Scope and grade' or 'Kind of claim' also count). Fix: add `**Grade:** {' / '.join(vocab)}` with one label per claim."
            continue
        text = " ".join(g).lower()
        if not any(re.search(r"\b" + re.escape(w) + r"\b", text) for w in vocab):
            yield "FAIL", f"{p}: grade line uses none of: {', '.join(vocab)}. Fix: use those words."
        for w in RETIRED:
            if w in text:
                yield "FAIL", f"{p}: grade line says '{w}', not a label of the template. Fix: write 'exhaustively replayed' (or another label from the list)."

run("R15 one-grade-vocabulary", rule)
