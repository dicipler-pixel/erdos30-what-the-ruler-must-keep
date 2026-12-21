# SCRIPT: rule_through_l.py
"""R12 claim-matches-receipt (REVIEW.md W8, W22, W67): a 'through L = N' sentence is compared with the receipt it is
about, never with some other folder's receipt. The number is derived from receipt.jsonl instead of typed twice.

Receipt reach of a folder = the largest L in rows of submissions/<folder>/receipt.jsonl that carry 'min'.
Which receipt a claim is about (first match wins):
  1. OPEN_PROBLEMS.md is the living statement of the frontier, so a claim there ('exact through L = N') is compared
     with the largest reach over all submissions.
  2. A claim inside submissions/<folder>/ is compared with that folder's own receipt.
  3. Any other tracked .md (outside archive/, samwise/): compared with the receipt of the folder the same clause
     cites as submissions/<folder>.
  If no receipt is found by 1-3 the claim is not checked (nothing is guessed from an unrelated folder).
Historical clauses are skipped. The clause is the text around the claim between '(' ')' ';' ':' or '. ' and it is
historical if it holds a marker phrase (at the time, as of, at that point, back then, earlier, previously, formerly,
superseded, no longer, used to) or a past-tense verb bound to that claim (was, were, had been, stopped, settled,
ended). A contrast or a later present-tense marker (is, are, now, currently, remains, stands, has been) binds the
claim to the present instead: 'The old record was 18, but the staircase is now exact through L = 22' is checked.
Only the clause is looked at, so '(earlier record: ..., through L = 26)' elsewhere in the sentence does not hide a
current claim. A dated or PR-cited note is written the same way: 'in PR #3 the staircase was exact through L = 22'.
Also: a folder README may not grade a higher L ('for every step through L = M') than its own receipt reaches."""
import json, re
from _lib import run

CLAIM = re.compile(r"exact through L = (\d+)", re.I)
GRADE = re.compile(r"every step through L = (\d+)", re.I)
CITE = re.compile(r"submissions/([A-Za-z0-9._-]+)")
MARK = re.compile(r"\b(at the time|as of|at that point|back then|earlier|previously|formerly|superseded|no longer|used to)\b", re.I)
PAST = re.compile(r"\b(was|were|had been|stopped|settled|ended)\b", re.I)
PRESENT = re.compile(r"\b(is|are|now|currently|remains?|stands?|has been|have been)\b", re.I)
CONTRAST = re.compile(r"\b(but|however|whereas|yet)\b", re.I)
SPLIT = re.compile(r"[();:]|\.(?:\s|$)")

def clause(line, start, end):
    a = max([m.end() for m in SPLIT.finditer(line, 0, start)] or [0])
    m = SPLIT.search(line, end)
    return line[a:(m.start() if m else len(line))]

def historical(text):
    if MARK.search(text):
        return True
    claim = CLAIM.search(text) or GRADE.search(text)
    prefix = text[:claim.start()] if claim else text
    # A past verb in an earlier contrast does not date the claim after it.
    prefix = CONTRAST.split(prefix)[-1]
    past = list(PAST.finditer(prefix))
    if not past:
        return False
    present = list(PRESENT.finditer(prefix))
    # The nearest tense marker owns this claim; an old record's "was" does
    # not suppress a later "is now exact" assertion.
    return not present or past[-1].start() > present[-1].start()

def reaches(c):
    reach = {}
    issues = []
    for p in c.tree("submissions"):
        if p.endswith("/receipt.jsonl"):
            ls = []
            for number, line in enumerate((c.text(p) or "").splitlines(), 1):
                if not line.strip():
                    continue
                try:
                    d = json.loads(line)
                except ValueError:
                    issues.append(f"{p}:{number}: invalid JSON; fix the receipt row.")
                    continue
                if not isinstance(d, dict) or not {"L", "min"}.intersection(d):
                    continue
                if any(type(d.get(key)) is not int or d[key] < 0 for key in ("L", "min")):
                    issues.append(f"{p}:{number}: expected nonnegative integer L and min; fix the staircase receipt row.")
                    continue
                ls.append(d["L"])
            if ls:
                reach[p.rsplit("/", 1)[0]] = max(ls)
    return reach, issues

def rule(c):
    reach, issues = reaches(c)
    for issue in issues:
        yield "FAIL", issue
    if not reach:
        return
    top = max(reach.values())
    for p in c.tree():
        if not p.endswith(".md") or p.startswith(("archive/", "samwise/")):
            continue
        folder = "/".join(p.split("/")[:2]) if p.startswith("submissions/") and p.count("/") >= 2 else ""
        t = c.text(p) or ""
        for n, line in enumerate(t.splitlines(), 1):
            for m in CLAIM.finditer(line):
                cl = clause(line, m.start(), m.end())
                if historical(cl):
                    continue
                if p == "OPEN_PROBLEMS.md":
                    want, whose = top, "the largest receipt"
                elif folder in reach:
                    want, whose = reach[folder], f"{folder}/receipt.jsonl"
                else:
                    cited = [f"submissions/{x}" for x in CITE.findall(cl) if f"submissions/{x}" in reach]
                    if len(cited) != 1:
                        continue
                    want, whose = reach[cited[0]], f"{cited[0]}/receipt.jsonl"
                if int(m.group(1)) != want:
                    yield "FAIL", (f"{p}:{n} says exact through L = {m.group(1)} but {whose} reaches L = {want}. "
                                   f"Fix: write L = {want}, or mark the sentence as history ('at the time', 'as of <date>').")
        if p.endswith("/README.md") and folder in reach:
            for n, line in enumerate(t.splitlines(), 1):
                for m in GRADE.finditer(line):
                    if int(m.group(1)) > reach[folder] and not historical(clause(line, m.start(), m.end())):
                        yield "FAIL", (f"{p}:{n} grades every step through L = {m.group(1)} but {folder}/receipt.jsonl "
                                       f"reaches L = {reach[folder]}. Fix: commit the receipt row, or grade only what it shows.")

run("R12 claim-matches-receipt", rule)
