#!/usr/bin/env python3
# SCRIPT: window_check.py -- the prize-window integer and a 50-digit rounding check for N = 1..200000.
"""Finite numeric receipt: for every N in 1..200000 the integer window from the exact fourth-power
inequality agrees with 50-digit decimal rounding, and the nearest half-integer distance is reported.

This is a finite check over the stated range. It does not prove the rounding theorem for all N.
"""
from math import isqrt
from decimal import Decimal as D, getcontext

getcontext().prec = 50
best = (D(1), 0)
for n in range(1, 200001):
    a = 81 * n ** 3
    u = (isqrt(isqrt(a // 4)) + 1) // 2
    if not 4 * (2 * u - 1) ** 4 < a < 4 * (2 * u + 1) ** 4:
        raise SystemExit(f"integer window failed at N={n}")
    x = (D(a) / 64).sqrt().sqrt()
    if int(x + D('0.5')) != u:
        raise SystemExit(f'decimal rounding failed at N={n}')
    best = min(best, (abs(x - int(x) - D('0.5')), n))
print('200000 matches, nearest half-integer distance and N', *best)
if best[1] != 80066:
    raise SystemExit("nearest half-integer changed")
