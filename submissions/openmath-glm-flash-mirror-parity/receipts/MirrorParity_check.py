#!/usr/bin/env python3
# SCRIPT: MirrorParity_check.py -- exhaustive mirror-symmetric enumeration, span <= 40.
"""Every normalized mirror-symmetric set of 2..8 marks with span <= 40, and how many are Sidon."""
from itertools import combinations

hits = [0] * 9
tested = 0
for s in range(1, 41):
    for k in range(2, 9):
        if k % 2 and s % 2:
            continue
        for a in combinations(range(1, (s + 1) // 2), (k - 2) // 2):
            marks = [0, *a] + ([s // 2] if k % 2 else []) + [s - x for x in a[::-1]] + [s]
            if len(marks) != k or marks != sorted(set(marks)) or any(x + y != s for x, y in zip(marks, marks[::-1])):
                raise SystemExit(f"bad candidate {marks}")
            tested += 1
            hits[k] += len({y - x for x, y in combinations(marks, 2)}) == k * (k - 1) // 2
print('mirror candidates', tested, 'Sidon hits k=2..8', hits[2:])
if tested != 13740 or hits[2:] != [40] + [0] * 6:
    raise SystemExit("mirror census changed")
