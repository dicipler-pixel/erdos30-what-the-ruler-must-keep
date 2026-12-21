# SCRIPT: rule_control_section.py
"""R16: a negative-control statement identifies the case and its expected rejection.

The rule checks the documentation. It does not establish that the control ran.
A control heading alone, generic prose, or an explicit denial is insufficient.
"""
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


NO_TEST = re.compile(
    r"\bno\s+(?:(?:negative|failing)\s+)?(?:fixtures?|tests?|test\s+cases?)\b"
    r"|\b(?:fixtures?|tests?)\b.{0,35}\b(?:not run|not performed|not present)\b",
    re.I)
CASE = re.compile(
    r"\b(?:plant(?:ed)?|wrong|false|mutat\w*|shift\w*|occup\w*|"
    r"duplicat\w*|repeat\w*|corrupt\w*|collision\w*|boundar\w*|damaged|"
    r"known exclusions?|no-hit|no \d+-mark|counterexample\w*|"
    r"span|degree|starts?|witness\w*|threshold|out.of.range|infeasible)\b"
    r"|\b(?:mod-\d+|\d+[-–](?:label|mark))\b|(?:\d\s*[:=→≤<>])|(?:[:=→≤<>]\s*`?\d)",
    re.I)
REJECTION = re.compile(
    r"\b(?:fail\w*|reject\w*|refus\w*|exclud\w*|exclusion\w*|"
    r"violat\w*|refut\w*|mismatch\w*|detect\w*|"
    r"found none|no-hit|no \d+-mark|none of .*passes|nonzero|exit [1-9]\d*)\b|→",
    re.I)

# A rejected *outcome* is not evidence that the planted case is rejected.
# Mask only those non-outcomes so a separate, affirmative control in the same
# section can still count. This covers, for example, "did not reject",
# "was not rejected", "failed to detect", and "no mismatch".
OUTCOME_WORD = r"(?:fail\w*|reject\w*|refus\w*|exclud\w*|violat\w*|refut\w*|mismatch\w*|detect\w*)"
NEGATED_REJECTION = re.compile(
    rf"\b(?:"
    rf"(?:do|does|did|will|would|shall|should|can|could|must|may|might)\s+not\s+{OUTCOME_WORD}"
    rf"|\w+n['’]t\s+{OUTCOME_WORD}"
    rf"|cannot\s+{OUTCOME_WORD}"
    rf"|never\s+{OUTCOME_WORD}"
    rf"|no\s+longer\s+{OUTCOME_WORD}"
    rf"|not\s+(?:a\s+)?{OUTCOME_WORD}"
    rf"|without\s+{OUTCOME_WORD}"
    rf"|(?:fail\w*|failure)\s+to\s+{OUTCOME_WORD}"
    rf"|no\s+(?:failure|rejection|refusal|exclusion|violation|refutation|mismatch|detection)"
    rf")",
    re.I)


def describes_rejection(text):
    affirmative = NEGATED_REJECTION.sub(" ", text)
    return bool(CASE.search(affirmative) and REJECTION.search(affirmative))


def denied(text):
    """True if `text` (one line or several) is a control denial, not an innocent 'none'."""
    for line in text.splitlines() or [text]:
        if DENY_LINE.match(line) or DENY_NO.search(line) or DENY_AFTER.search(line) or NO_TEST.search(line):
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
            if not any(denied(b) for b in body) and describes_rejection(" ".join(body)):
                return True
        elif (not l.startswith("#") and (NAMES.search(l) or re.search(r"\bplant(?:ed)?\b.*\bcontrol\b", l, re.I))
              and not denied(l) and describes_rejection(l)):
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
