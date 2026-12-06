# SCRIPT: rule_control_section.py
"""R16 control-is-stated (REVIEW.md W38): a submission README states a negative control in a sentence or section
that does not deny it. R10 accepts the phrase 'negative control' anywhere, so 'No negative control was run.' and
'## Version control' both pass it. Accepted: a heading naming a control followed by two or more non-blank lines
with no denial, or a sentence of 60+ characters that names a negative/failing control and does not deny it."""
import re
from _lib import run

HEAD = re.compile(r"^#{1,6}\s+(.*\bcontrols?\b.*)$", re.I)
NAMES = re.compile(r"negative controls?|failing controls?|planted claims?", re.I)
NEG = re.compile(r"\bno (negative |failing )?controls?\b|\bwithout (a )?(negative |failing )?control|controls? (was|were|is|are) not (run|included|available)|\bnone\b|not run", re.I)
NOT_A_CONTROL = re.compile(r"version control|control flow|control plane|remote control|quality control", re.I)

def stated(lines):
    for i, l in enumerate(lines):
        m = HEAD.match(l)
        if m and not NOT_A_CONTROL.search(m.group(1)):
            body = []
            for l2 in lines[i + 1:]:
                if re.match(r"^#{1,6}\s", l2):
                    break
                if l2.strip():
                    body.append(l2)
            if len(body) >= 2 and not any(NEG.search(b) for b in body):
                return True
        elif not l.startswith("#") and len(l) >= 60 and NAMES.search(l) and not NEG.search(l):
            return True
    return False

def rule(c):
    for p in c.touched():
        if re.fullmatch(r"submissions/[^/]+/README\.md", p) and not stated((c.text(p) or "").splitlines()):
            yield "FAIL", (f"{p} states no negative control. Fix: add a '## Negative control' section naming the wrong claim that was "
                           "planted and what the replay prints when it refuses it; a line saying none was run does not count.")

run("R16 control-is-stated", rule)
