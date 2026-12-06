# SCRIPT: rule_no_review_status.py
"""R11 no-review-status (REVIEW.md W47): a submission's markdown may not state who has or has not reviewed it.
Review status lives in the pull request record (`Verdict: READY at <sha>`). A README is never overwritten
after merge (CONTRIBUTING rule 1), so a sentence such as "not accepted until someone else has replayed it"
stays on main for ever, contradicting the merge. Judged on every .md added or modified under submissions/."""
import re
from _lib import run

STATUS = re.compile(
    r"not accepted until|has not (yet )?been (independently )?(replayed|reviewed|accepted)|"
    r"awaiting (an? )?(independent )?(replay|review)|pending (an? )?(independent )?(replay|review)|"
    r"until someone (who|else|other)|will be (replayed|reviewed) by", re.I)

def rule(c):
    for p in c.touched():
        if not (p.startswith("submissions/") and p.endswith(".md")):
            continue
        for n, line in enumerate((c.text(p) or "").splitlines(), 1):
            m = STATUS.search(line)
            if m:
                yield "FAIL", (f"{p}:{n} states review status ('{m.group(0)}'). Fix: delete the sentence; the reviewer's "
                               "`Verdict:` comment on the pull request is the only record of review. List what was not "
                               "checked, not who has not checked it.")

run("R11 no-review-status", rule)
