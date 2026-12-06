# SCRIPT: rule_through_l.py
"""R12 claim-matches-receipt (REVIEW.md W8, W22): every 'exact through L = N' sentence in a tracked .md outside
archive/ and samwise/ must equal the largest L in a submissions/*/receipt.jsonl that carries 'min' rows, and no
folder README may grade a higher L ('for every step through L = M') than its own receipt reaches.
The number is derived from the receipt instead of being typed twice."""
import json, re
from _lib import run

CLAIM = re.compile(r"exact through L = (\d+)", re.I)
GRADE = re.compile(r"every step through L = (\d+)", re.I)

def rule(c):
    reach = {}
    for p in c.tree("submissions"):
        if p.endswith("/receipt.jsonl"):
            ls = []
            for line in (c.text(p) or "").splitlines():
                try:
                    d = json.loads(line)
                except ValueError:
                    continue
                if "L" in d and "min" in d:
                    ls.append(d["L"])
            if ls:
                reach[p.rsplit("/", 1)[0]] = max(ls)
    if not reach:
        return
    top = max(reach.values())
    for p in c.tree():
        if not p.endswith(".md") or p.startswith(("archive/", "samwise/")):
            continue
        t = c.text(p) or ""
        for n, line in enumerate(t.splitlines(), 1):
            for m in CLAIM.finditer(line):
                if int(m.group(1)) != top:
                    yield "FAIL", (f"{p}:{n} says exact through L = {m.group(1)} but the receipts reach L = {top}. "
                                   f"Fix: write L = {top}, or lower the receipt claim until a receipt backs it.")
        folder = p.rsplit("/", 1)[0]
        if p.endswith("/README.md") and folder in reach:
            for n, line in enumerate(t.splitlines(), 1):
                for m in GRADE.finditer(line):
                    if int(m.group(1)) > reach[folder]:
                        yield "FAIL", (f"{p}:{n} grades every step through L = {m.group(1)} but {folder}/receipt.jsonl "
                                       f"reaches L = {reach[folder]}. Fix: commit the receipt row, or grade only what it shows.")

run("R12 claim-matches-receipt", rule)
