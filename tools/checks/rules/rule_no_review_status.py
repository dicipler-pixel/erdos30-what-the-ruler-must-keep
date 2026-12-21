# SCRIPT: rule_no_review_status.py
"""R11 no-review-status (REVIEW.md W47, W78): a submission's markdown may not state who has or
has not reviewed it. Review status lives in the pull request record (`Verdict: READY at <sha>`).
A README is never overwritten after merge (CONTRIBUTING rule 1), so a sentence such as
"not accepted until someone else has replayed it" or "Independent repository review remains
pending" stays on main for ever, contradicting the merge.

The status words may appear in either order (W78): "pending review", "review is pending",
"review remains pending". Markdown labels/emphasis and soft-wrapped paragraphs are normalized
before matching. Historical clauses are skipped (W68): a past-tense or dated note such as
"at the time this was awaiting review" is not a live status claim.

Judged on every .md added or modified under submissions/.
"""
import re

# Live phrases that do not depend on word order around pending/review.
FIXED = re.compile(
    r"not accepted until|"
    r"has not (yet )?been (independently )?(replayed|reviewed|accepted)|"
    r"will be (replayed|reviewed) by",
    re.I)

# This construction is a status claim only when its own predicate talks about
# review/replay. "until someone else improves the bound" is ordinary prose.
UNTIL = re.compile(r"until someone (?:who|else|other)\b[^.!?;]*", re.I)
REVIEW_CONTEXT = re.compile(r"\b(?:reviews?|reviewed|reviewing|replays?|replayed|replaying)\b", re.I)

# pending/awaiting + review/replay, either order, at most six words between (W78).
# "reviewed" / "replayed" are deliberately not in the noun list: they are grade words
# ("exhaustively replayed") and completed-work words ("Claude's independent replay").
PAIR = re.compile(
    r"(?:(?:pending|awaiting)(?:\s+[\w'-]+){0,6}\s+(?:reviews?|replays?))|"
    r"(?:(?:reviews?|replays?)(?:\s+[\w'-]+){0,6}\s+(?:pending|awaiting))",
    re.I)

# A label's colon must not sever "Review" from its status. Other colons still
# delimit clauses for the historical-context check below.
LABEL = re.compile(
    r"\b(reviews?(?:\s+status)?|replays?(?:\s+status)?)\s*:\s*(?=(?:pending|awaiting)\b)",
    re.I)
MARKDOWN = re.compile(r"[*_~`]+")

# W68 historical markers, applied to the clause that holds the match.
MARK = re.compile(
    r"\b(at the time|as of|at that point|back then|earlier|previously|formerly|"
    r"superseded|no longer|used to)\b",
    re.I)
PAST = re.compile(r"\b(was|were|had been|stopped|settled|ended)\b", re.I)
# Commas split as well, so "After review, pending shards are redone" is two clauses.
SPLIT = re.compile(r"[,();:]|\.(?:\s|$)")


def historical(text):
    return bool(MARK.search(text) or PAST.search(text))


def clauses(line):
    parts, start = [], 0
    for m in SPLIT.finditer(line):
        end = m.end() if m.group().startswith(".") else m.start()
        parts.append(line[start:end])
        start = m.end()
    parts.append(line[start:])
    return [p for p in parts if p.strip()]


def normalize(text):
    """Normalize inline Markdown and soft line breaks without joining paragraphs."""
    text = " ".join(text.splitlines())
    text = MARKDOWN.sub("", text)
    return LABEL.sub(r"\1 is ", text)


def paragraphs(text):
    """Yield (first physical line, paragraph) for Markdown blank-line blocks."""
    block, start = [], 1
    for n, line in enumerate(text.splitlines(), 1):
        if line.strip():
            if not block:
                start = n
            block.append(line)
        elif block:
            yield start, " ".join(block)
            block = []
    if block:
        yield start, " ".join(block)


def status_hit(line):
    """Return the matched phrase if `line` makes a live review-status claim, else None."""
    for clause in clauses(normalize(line)):
        if historical(clause):
            continue
        for rx in (FIXED, PAIR):
            m = rx.search(clause)
            if m:
                return m.group(0)
        m = UNTIL.search(clause)
        if m and REVIEW_CONTEXT.search(m.group(0)):
            return m.group(0).strip()
    return None


def rule(c):
    for p in c.touched():
        if not (p.startswith("submissions/") and p.endswith(".md")):
            continue
        for n, paragraph in paragraphs(c.text(p) or ""):
            hit = status_hit(paragraph)
            if hit:
                yield "FAIL", (f"{p}:{n} states review status ('{hit}'). Fix: delete the sentence; the reviewer's "
                               "`Verdict:` comment on the pull request is the only record of review. List what was not "
                               "checked, not who has not checked it.")


if __name__ == "__main__":
    from _lib import run
    run("R11 no-review-status", rule)
