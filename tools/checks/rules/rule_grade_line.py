# SCRIPT: rule_grade_line.py
"""R15 one-grade-vocabulary (REVIEW.md W18, W41, W68): a submission README must carry a grade, in the labels of
.github/pull_request_template.md (its `Grade:` line is the single source: proved / exhaustively replayed / measured /
open; submissions/README.md and CONTRIBUTING.md rule 5 after #22 list the same four). The older R4 only looks for the
substring 'open' or 'proved' anywhere, which 'improved' or 'open problems' satisfies.

Registered packets delegate to atlas_gate.packet_grade from the trusted runner.
Missing parser, unreadable records and missing fields fail closed. No legacy
fallback when the record is changed, added or removed.

Where the grade may sit in a legacy folder (both forms occur in the merged READMEs):
  1. a block: a line that opens with 'Grade', 'Scope and grade', 'Scope / grade' or 'Kind of claim' (bold or not),
     and the lines directly under it up to the next blank line or heading ('**Grade:** ...', '**Scope and grade:** ...',
     '**Scope / grade.**' with a bullet list, '**Grade.** *Proved* ...'); or
  2. labelled paragraphs that open with a bold label and a colon, '**Proved:**', '**Exhaustively replayed:**',
     '**Measured:**', '**Open:**' (the form of dot-labelled-overlap-sieve).
The block (or the labelled paragraphs) must use at least one label. Accepted spellings of a label: proved;
exhaustively replayed, exhaustive replay, exhaustive finite replay; measured; open (but not 'open problems', 'open list': the W18 trap). 'computed exhaustively' (the old
CONTRIBUTING.md wording, still in merged READMEs next to 'proved') is allowed in a README but does not count as a label
on its own, so a README whose only grade is 'computed exhaustively' fails: that was the stale claim of 9eac104/5e736f9."""
import argparse
from html import unescape
import json
import re
import sys

from _lib import Ctx, run

SPELLING = {
    "proved": r"proved",
    "exhaustively replayed": r"exhaustive(?:ly)?(?:\s+finite)?\s+replay(?:ed)?",
    "measured": r"measured",
    "open": r"open(?!\s+(?:problems?|questions?|lists?|source))",
}
OPENER = re.compile(r"\W*(?:scope\s*(?:and|/|&)\s*grade|grade|kind of claim)\b", re.I)

def vocabulary(c):
    t = c.text(".github/pull_request_template.md", c.base) or ""
    m = re.search(r"Grade:\s*(.+)", t)
    labels = [w.strip().lower() for w in m.group(1).split("/")] if m else list(SPELLING)
    return labels or list(SPELLING)

def block(lines, labelled):
    # A populated field must stand on its own. Only an empty heading can
    # introduce a list of claims. Do not scan arbitrary prose for a rescue.
    for i, line in enumerate(lines):
        if opener := OPENER.match(line):
            value = line[opener.end():].lstrip(" .:*_\t")
            if value:
                return [value]
            claims = []
            for following in lines[i + 1:]:
                if not following.strip() or following.lstrip().startswith("#"):
                    break
                if bullet := re.match(r"\s*[-+*]\s+(.+)", following):
                    item = bullet[1]
                    claims.append(item)
                    # The legacy Scope / grade list also has Claim: **proved**.
                    if label := re.search(r":\s+(\*\*.+)", item):
                        claims.append(label[1])
                elif not claims:
                    claims.append(following)
            return claims
    return [line for line in lines if labelled.match(line)]


# Scan the whole legacy grade field independently of candidate extraction.
# A valid first claim cannot rescue a negated continuation or a second claim.
# Rule 52, narrowed by rule 57: fail a negation of the grade itself (a status
# word such as "not verified", "unconfirmed", "pending", "retracted"), anywhere
# in the field. Do not fail negative mathematics: "no ruler exists", "none of
# the 945 vectors", "cannot be 62", "failed exact completion" and "false for
# k < 9/4" are results that a proof or replay can establish.
STATUS = (r"(?:proved|proven|verified|checked|confirmed|measured|replayed|"
          r"validated|tested|reviewed|established|reproduced|replicated|certified)")
HEDGE = r"(?:\s+(?:yet|been|be|fully|formally|independently|actually|really))*"
NEGATION = re.compile(
    r"\b(?:not|never|no\s+longer|yet\s+to\s+be|to\s+be|awaiting|without\s+being)"
    + HEDGE + r"\s+" + STATUS + r"\b"
    r"|n['’]t" + HEDGE + r"\s+" + STATUS + r"\b"
    r"|\bun(?:proved|proven|verified|confirmed|measured|checked|tested|validated|"
    r"replayed|replicated|reproduced|reviewed|established|supported|certified)\b"
    r"|\b(?:pending|tbd|tba|withdrawn|retracted|doubtful|disputed)\b"
    r"|\bno\s+(?:supporting\s+|independent\s+)?evidence\b"
    r"|\bno\s+longer\s+(?:claimed|asserted|valid|stands?)\b"
    r"|¬", re.I)


def plain(line):
    """Field text as a reader sees it: entities decoded, Markdown links reduced
    to their text, and emphasis, code and strike marks removed."""
    text = unescape(line)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"[*_`~]+", " ", text)
    return re.sub(r"\s+", " ", text)


def negated_field(lines, labelled):
    active = False
    field = []
    # A soft-wrapped grade field is one rendered paragraph. Match the whole
    # field so a line break cannot hide "not verified" or "not yet measured".
    # The sentinel also checks a field that reaches end-of-file.
    for line in [*lines, ""]:
        if OPENER.match(line) or labelled.match(line):
            active = True
        elif not line.strip() or re.match(r"\s*#{1,6}(?:\s|$)", line):
            if active and NEGATION.search(plain("\n".join(field))):
                return True
            active = False
            field = []
        if active:
            field.append(line)
    return False


# A comma, dash or Markdown decoration must not hide an immediate
# contradiction. Keep ordinary explanatory text and multi-claim lists.
BAD_SUFFIX = re.compile(
    r"[\s*_,.:;!?()\[\]~—–-]*(?:/|`|<(?:code|pre|textarea)\b|"
    r"(?:pending|never|not)\b|(?:is|are|was|were)\s+not\b)", re.I)


def valid_label(value, pats):
    for pat in pats:
        label = re.match(r"(?:" + pat + r")\b", value, re.I)
        if label and not BAD_SUFFIX.match(value[label.end():]):
            return True
    return False


def rule(c):
    vocab = vocabulary(c)
    pats = [SPELLING.get(w, re.escape(w)) for w in vocab]
    labelled = re.compile(r"\s*(?:[-+*]\s+)?\*\*\s*(?:" +
                          "|".join(re.escape(v) for v in vocab) + r")\s*:\s*\*\*", re.I)
    changed = {path for _, path in c.changes}
    roots = sorted({m[1] for path in changed
                    if (m := re.fullmatch(r"(submissions/[^/]+)/(?:README\.md|atlas\.json)", path))})
    if not roots:
        return
    files = set(c.tree("submissions/"))
    for root in roots:
        p = root + "/README.md"
        record = root + "/atlas.json"
        if record in files or record in changed:
            try:
                # #21 copies the parser next to this rule from the trusted base.
                from atlas_gate import packet_grade, _object
                data = json.loads(c.show(record) or b"", object_pairs_hook=_object)
                if not isinstance(data, dict):
                    raise ValueError("atlas.json must be an object")
                packet_grade((c.show(p) or b"").decode("utf-8"), data.get("grade"))
            except ImportError:
                yield "FAIL", f"{p}: install the trusted Atlas grade parser and updated runner"
            except (ValueError, RecursionError) as error:
                yield "FAIL", f"{p}: invalid packet grade or record: {error}"
            continue

        lines = (c.text(p) or "").splitlines()
        if sum(bool(OPENER.match(line)) for line in lines) > 1:
            yield "FAIL", f"{p}: use one grade block or separate bold claim labels"
            continue
        g = block(lines, labelled)
        if not g:
            yield "FAIL", (f"{p} has no grade. Fix: add a line `**Grade:** {' / '.join(vocab)}` (one label per claim), "
                           f"or bold labelled paragraphs such as `**{vocab[0].capitalize()}:** ...`.")
            continue
        candidates = [re.sub(r"^\s*(?:[-+*]\s+)?[.:\s*_]*", "", line) for line in g]
        if not any(valid_label(value, pats) for value in candidates):
            yield "FAIL", (f"{p}: the grade uses none of: {', '.join(vocab)}. Fix: use those words "
                           f"('computed exhaustively' alone is the old wording; write 'exhaustively replayed').")
        elif negated_field(lines, labelled):
            yield "FAIL", f"{p}: negation in grade field; state limitations in a separate paragraph"

def main():
    parser = argparse.ArgumentParser(
        description="Check R15 for changed packets at one or more local Git refs.",
        epilog="Set PYTHONPATH to the trusted _lib.py and atlas_gate.py directories.")
    parser.add_argument("base", help="base ref, e.g. origin/main")
    parser.add_argument("heads", nargs="+", help="one or more candidate refs")
    args = parser.parse_args()
    name = "R15 one-grade-vocabulary"
    if len(args.heads) == 1:
        run(name, rule)  # Retain the runner's exact single-head protocol.
    failures = 0
    for head in args.heads:
        issues = list(rule(Ctx(args.base, head)))
        for level, message in issues:
            print(f"{level} {name} {head}: {message}")
        if any(level == "FAIL" for level, _ in issues):
            failures += 1
        else:
            print(f"{name} {head} PASS")
    print(f"R15 sweep: {failures} failed of {len(args.heads)}")
    return int(failures != 0)


if __name__ == "__main__":
    sys.exit(main())
