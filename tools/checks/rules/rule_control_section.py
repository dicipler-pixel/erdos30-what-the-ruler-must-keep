# SCRIPT: rule_control_section.py
"""R16 control-is-stated (REVIEW.md W38, W60, W62): a submission README states a negative control in a sentence or
section that does not deny it. R10 accepts the phrase 'negative control' anywhere, so 'No negative control was
run.' and '## Version control' both pass it. Accepted: a heading naming a control followed by two or more
non-blank lines with no denial, or a sentence of 60+ characters that names a negative/failing control and does
not deny it.

A denial is only: a whole line that is just 'none' or 'n/a'; 'none' / 'not run' / 'not included' as the control's own
predicate (at most three plain words after 'control', no ; or . between, and never 'none of'); or an explicit 'no/without (negative|failing) control' form
(the denial sits *before* the word, e.g. 'No negative control was run.'). A bare 'none' elsewhere in a real
control section ('none of the 37 starts passes it') is not a denial (W60)."""
import re

HEAD = re.compile(r"^#{1,6}\s+(.*\bcontrols?\b.*)$", re.I)
NAMES = re.compile(r"negative controls?|failing controls?|planted claims?", re.I)
NOT_A_CONTROL = re.compile(r"version control|control flow|control plane|remote control|quality control", re.I)
# Whole line is only a denial word (a section whose body is just "None.").
DENY_LINE = re.compile(r"^\s*(none|n/a)\.?\s*$", re.I)
# "none" / "not run" count only when they are the control's own predicate: "control: none", "controls were not run",
# "the control is not included", "negative control, none". Up to three plain words may sit between; a ';' or '.' ends
# the window, so "Both controls refused; none of the 37 starts passes them." is not a denial (W62), and 'none of' never is.
DENY_AFTER = re.compile(
    r"controls?(?:\s+[\w'-]+){0,3}\s*[:,\u2014\u2013-]?\s*(none(?!\s+of\b)|not[\s-]+run|not[\s-]+included|not[\s-]+available)\b",
    re.I)
# Denial before the word: "No negative control was run.", "without a failing control".
DENY_NO = re.compile(
    r"\bno (negative |failing )?controls?\b|\bwithout (a )?(negative |failing )?control", re.I)


def denied(text):
    """True if `text` (one line or several) is a control denial, not an innocent 'none'."""
    for line in text.splitlines() or [text]:
        if DENY_LINE.match(line) or DENY_NO.search(line) or DENY_AFTER.search(line):
            return True
    return False


def stated(lines):
    """True if `lines` (a README, already split) states a negative control that is not denied."""
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if m and not NOT_A_CONTROL.search(m.group(1)):
            body = []
            for l2 in lines[i + 1:]:
                if re.match(r"^#{1,6}\s", l2):
                    break
                if l2.strip():
                    body.append(l2)
            if len(body) >= 2 and not any(denied(b) for b in body):
                return True
        elif not l.startswith("#") and len(l) >= 60 and NAMES.search(l) and not denied(l):
            return True
    return False


def rule(c):
    for p in c.touched():
        if re.fullmatch(r"submissions/[^/]+/README.md", p) and not stated((c.text(p) or "").splitlines()):
            yield "FAIL", (f"{p} states no negative control. Fix: add a '## Negative control' section naming the wrong claim that was "
                           "planted and what the replay prints when it refuses it; a line saying none was run does not count.")


if __name__ == "__main__":
    from _lib import run
    run("R16 control-is-stated", rule)
