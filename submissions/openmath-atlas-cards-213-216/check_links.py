#!/usr/bin/env python3
# SCRIPT: CHECK_LINKS_213_216
"""Verify every card reference in the Links line of B213-B216 against the corpus.

The Links line is split on its connectors (contrasts / same form as / builds on /
pairs with / Linked from), and each chunk is parsed as "Bn <quoted title>".
Each quoted title is compared with the referenced card's title, taken from the v6
ledger ("**Bn | Title.**", B1-B212), and with its v5 body.

Verdicts: TITLE (matches the title), BODY-ONLY (phrase is in the prose, not the
title: acceptable only if labelled), MISSING (neither: a wrong reference).
Exit status is 1 if any reference is MISSING.
Run: python3 open_math_2/results/atlas_reading/check_links.py
"""
import json, os, re, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
V5 = json.load(open(os.path.join(HERE, "corpus_v5.json")))
ADD = json.load(open(os.path.join(HERE, "atlas_cards_v5_additions_2026-12-08.json")))
V6_MD = ("/workspace/nucleus/work/projects/p-34ccad7b313f4b519c7038835ce9728a/repo/"
         "archive/private-dev-2026-12-06/addenda/atlas-v6-dot/Atlas_v6_Erdos30_Read_and_Replay.md")

def norm(s):
    for a, b in (("₀","0"),("₁","1"),("₂","2"),("₃","3"),("₄","4"),("₅","5"),("₆","6"),("₇","7"),("₈","8"),("₉","9")):
        s = s.replace(a, b)
    s = html.unescape(s).replace("−", "-").replace("–", "-").replace("’", "'").replace("“", '"').replace("”", '"')
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return re.sub(r"\s+", " ", s).strip()

titles = {}
if os.path.isfile(V6_MD):
    for line in open(V6_MD, encoding="utf-8"):
        m = re.match(r"\*\*B(\d+) \| (.+?)\.?\*\*\s*$", line.strip())
        if m:
            titles[m.group(1)] = m.group(2)

CONNECTORS = ("contrasts", "same form as", "builds on", "pairs with", "Linked from")
# the four new cards are their own corpus for cross-references
for k, c in ADD.items():
    titles[k] = c.get("hero", "")
bad = 0
for cid in sorted(ADD):
    body = ADD[cid]["body"]
    m = re.search(r"Links\s+(.*?)(?:\s+Why it holds|$)", body, re.S)
    links = m.group(1).strip() if m else ""
    print("\nB%s Links:\n  %s" % (cid, links))
    # split into chunks at connectors, keeping each chunk's own reference
    parts = re.split(r"\s+(?=(?:%s)\s)" % "|".join(CONNECTORS), links)
    for part in parts:
        mm = re.match(r"(?:%s)\s+B(\d+)\s+(.*)$" % "|".join(CONNECTORS), part, re.S)
        if not mm:
            continue
        r, phrase = mm.group(1), mm.group(2).strip()
        phrase = re.split(r"\s+(?:whose|two routes)\b", phrase)[0].strip().rstrip(".")
        phrase = re.sub(r"\s*\(.*\)\s*$", "", phrase).strip().rstrip(".")
        t = titles.get(r, "")
        p = norm(phrase)
        if t and p and (p in norm(t)):
            v = "TITLE"
        elif p and p in norm(V5.get(r, {}).get("body", "")):
            v = "BODY-ONLY"
        elif t and p and p in norm(t + " " + V5.get(r, {}).get("body", "")):
            v = "TITLE+BODY"
        else:
            v = "MISSING"
        if v == "MISSING":
            bad += 1
        print("  B%-3s %-10s quoted %r\n        actual title: %r" % (r, v, phrase[:70], t[:80]))
print("\nreferences with a MISSING phrase:", bad)
sys.exit(1 if bad else 0)
