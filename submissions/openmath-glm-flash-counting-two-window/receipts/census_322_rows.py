#!/usr/bin/env python3
# SCRIPT: census_322_rows.py -- check the 322 stored census rows and the far-pair bound on them.
"""Reads the merged census files from the repository and re-checks every stored solution row.

Scope, stated plainly: this checks the *census subset* that is already recorded. It does not establish
census completeness, it does not re-enumerate any span, and it does not discharge `NoCover12 48`.
"""

from itertools import combinations
from math import comb, isqrt
from pathlib import Path

if not __debug__:
    raise RuntimeError("Run without Python optimization so assertions are active")
ROOT = Path(__file__).resolve().parents[3]
seen = set()
BASE = ROOT / "submissions" / "openmath-coordinator-window-ledger-review" / "negative-controls"

count = applicable = 0
for k in range(8, 13):
    for line in (BASE / f"census_output_k{k}.txt").read_text().splitlines():
        if not line.startswith("SOL "):
            continue
        s = int(line.split("span=")[1])
        p = list(map(int, line.split()[1:k + 1]))
        L = (isqrt(isqrt(81 * (s + 1) ** 3 // 4)) - 1) // 2
        assert len(set(p)) == k and sorted(p) == p and p[0] == 0 and p[-1] == s
        assert tuple(p) not in seen
        seen.add(tuple(p))
        d = {y - x for x, y in combinations(p, 2)}
        assert s >= len(d) == comb(k, 2) and set(range(1, L + 1)) <= d
        far = sum(x > L for x in d)
        assert far == comb(k, 2) - L
        if s > 3 * L:
            a = sum(x <= L for x in p)
            b = sum(x >= s - L for x in p)
            assert far >= a * b + 2 * (k - a - b)
            applicable += 1
        count += 1
print("rows", count, "far bound applicable", applicable)
assert count == 322 and applicable == 88
