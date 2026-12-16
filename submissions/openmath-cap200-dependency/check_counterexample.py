#!/usr/bin/env python3
# SCRIPT: check_counterexample.py
"""Exact finite check of a counterexample to TwoWindow.NoCover12 48."""
from collections import Counter

B = [0, 1, 3, 6, 13, 20, 27, 34, 41, 45, 49, 50]
differences = Counter(y - x for i, x in enumerate(B) for y in B[i + 1:])
covered = set(differences)
missing = [v for v in range(1, 49) if v not in covered]
print(f"B={B}")
print(f"cardinality={len(B)}")
print(f"diameter={max(B) - min(B)}")
print(f"covers_1_through_50={all(v in covered for v in range(1, 51))}")
print(f"missing_1_through_48={missing}")
print(f"distinct_positive_differences={len(covered)}")
print(f"repeated_differences={dict(sorted((v, n) for v, n in differences.items() if n > 1))}")
assert len(B) == len(set(B)) == 12
assert not missing
# TwoWindow.NoCover12 48 would require some missing v in 1..48 for this B.
