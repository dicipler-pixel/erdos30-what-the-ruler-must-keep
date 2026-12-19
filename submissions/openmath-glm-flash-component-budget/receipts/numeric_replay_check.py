#!/usr/bin/env python3
# SCRIPT: numeric_replay_check.py -- re-check the nine four-block rows and the u = 181/182 boundary.
"""Reads receipts/numeric_replay.txt and checks each stored row against the arithmetic it reports.

This checks the stored rows; it does not regenerate them from the search.
"""
from math import isqrt, comb
from pathlib import Path
import re

if not __debug__:
    raise RuntimeError("Run without Python optimization so assertions are active")
here = Path(__file__).resolve().parent
t = (here / "numeric_replay.txt").read_text()
last = {}
for n in range(1, 6001):
    u = (isqrt(isqrt(81 * n ** 3 // 4)) + 1) // 2
    last[u] = n - 1
rows = [l for l in t.splitlines() if "sum(b)=" in l]
assert len(rows) == 9
for l in rows:
    k, u, a, b, c, d, total, pairs, span, bd = map(int, re.findall(
        r"\d+", l.replace("C(b,2)", "C").replace("u-1", "U").replace("N-1", "S").replace("c=4", "c")))
    assert total == k == a + b + c + d and pairs == u - 1 == sum(comb(x, 2) for x in (a, b, c, d))
    assert last[u] == span < bd == comb(k - 3, 2) + 3 * u + 3 and l.rstrip().endswith(" DEAD")
    print(k, u, span, bd)
first = next(u for u in sorted(last) if comb(29, 2) + 3 * u + 3 <= last[u])
assert first == 182 and comb(29, 2) + 3 * 181 == last[181] == 949
print("first budget fit", first, "omitting +3 reverses u=181")
