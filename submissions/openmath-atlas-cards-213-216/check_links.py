#!/usr/bin/env python3
# SCRIPT: CHECK_LINKS_213_216
"""Check the eight proposed Links against the tracked v6 title ledger and B213."""
import argparse
import html
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
LEDGER = (HERE.parents[1] / "archive/private-dev-2026-12-06/addenda/atlas-v6-dot"
          / "Atlas_v6_Erdos30_Read_and_Replay.md")
CARDS = HERE / "atlas_cards_v5_additions_2026-12-08.json"
EXPECTED = {
    "213": [("contrasts", "108"), ("same form as", "115")],
    "214": [("builds on", "213"), ("contrasts", "104")],
    "215": [("contrasts", "138"), ("same form as", "16")],
    "216": [("contrasts", "104"), ("pairs with", "80")],
}


def unique(items):
    data = {}
    for key, value in items:
        if key in data:
            raise ValueError(f"duplicate key {key}")
        data[key] = value
    return data


def norm(value):
    return " ".join(html.unescape(value).replace("’", "'").casefold().strip(" .,").split())


def verify(cards, ledger):
    if not isinstance(cards, dict) or set(cards) != set(EXPECTED):
        raise ValueError("expected B213 through B216 exactly once")
    titles = unique(re.findall(r"^\*\*B(\d+) \| (.*?)\*\*[ \t]*$", ledger, re.M))
    if not titles:
        raise ValueError("empty ledger")
    occupied = titles.keys() & cards.keys()
    if occupied:
        raise ValueError("occupied " + ", ".join("B" + n for n in sorted(occupied)))
    titles["213"] = cards["213"]["hero"]
    count = 0
    for cid, pairs in EXPECTED.items():
        body = cards[cid]["body"]
        if not norm(cards[cid]["hero"]) or len(re.findall(r"\bLinks\b", body)) != 1:
            raise ValueError(f"B{cid}: missing title or ambiguous Links")
        hit = re.search(r"\bLinks[ \t]+([^\n]+)\nWhy it holds\b", body)
        if not hit:
            raise ValueError(f"B{cid}: missing Links")
        links = hit[1].strip()
        print(f"\nB{cid} Links:\n  {links}")
        chunks = re.split(r"\s+(?=(?:contrasts|same form as|builds on|pairs with|Linked from)\s)", links)
        if len(chunks) != 2 or len(re.findall(r"\bB\d+\b", links)) != 2:
            raise ValueError(f"B{cid}: expected two references")
        for chunk, (relation, target) in zip(chunks, pairs):
            prefix = f"{relation} B{target} "
            if not chunk.startswith(prefix):
                raise ValueError(f"B{cid}: expected {prefix}")
            phrase = chunk[len(prefix):].strip().rstrip(".")
            if target == "138":
                phrase = phrase.removesuffix(" (its closed-when line is 'at r = 3 the count proves nothing there')")
            if target == "80":
                phrase = phrase.removesuffix(" two routes to one number sharing no machinery")
            title = titles.get(target, "").strip().rstrip(".") if target != "213" else titles["213"]
            # B138 quotes the complete main title before its subtitle.
            quoted = title.split(":", 1)[0] if target == "138" else title
            if not norm(phrase) or norm(phrase) != norm(quoted):
                raise ValueError(f"B{cid}: title mismatch for B{target}")
            print("  B%-3s %-10s quoted %r\n        actual title: %r" % (target, "TITLE", phrase[:70], title[:80]))
            count += 1
    if count != 8:
        raise ValueError("expected eight title references")
    print("\nreferences with a MISSING phrase: 0")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cards", type=Path, default=CARDS)
    parser.add_argument("--ledger", type=Path, default=LEDGER)
    args = parser.parse_args()
    try:
        verify(json.loads(args.cards.read_text(encoding="utf8"), object_pairs_hook=unique),
               args.ledger.read_text(encoding="utf8"))
    except (OSError, AttributeError, ValueError, KeyError, TypeError) as exc:
        raise SystemExit(f"FAIL {exc}") from None
