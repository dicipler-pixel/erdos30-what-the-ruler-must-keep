#!/usr/bin/env python3
# SCRIPT: check_witnesses.py -- coordinator's independent exact certificate and witness read-back.
from pathlib import Path
from fractions import Fraction
import json

root = Path(__file__).resolve().parent.parent
lp = json.loads((root / 'lpvalues.json').read_text())

for key, target in [('129:209', 16426), ('129:210', Fraction(49621, 3))]:
    cert = lp[key]
    k, M = cert['k'], cert['M']
    assert (k, M) == (129, int(key.split(':')[1]))
    mu = Fraction(cert['mu'])
    nu = [Fraction(v) for v in cert['nu']]
    assert len(nu) == 20 and all(v >= 0 for v in nu)
    ts = [1 + j*(j-1)//2 for j in range(1, 21)]
    roots = {}
    for u in range(1, M + 1, 2):
        best = Fraction(0)
        for size in range(1, 9):
            if u * (1 << (size - 1)) > M:
                break
            score = u * ((1 << size) - 1)
            lhs = score - mu * size
            for T, weight in zip(ts, nu):
                supplied = sum(1 for i in range(size) if (u << i) <= T)
                lhs += supplied * weight
            best = max(best, lhs)
        roots[u] = best
    value = sum(roots.values()) + k * mu - sum(j * w for j, w in enumerate(nu, 1))
    assert value == target == Fraction(cert['obj']), (key, value, cert['obj'])
    for u in roots:
        for size in range(1, 9):
            if u * (1 << (size-1)) > M:
                break
            score = u * ((1 << size) - 1)
            lhs = score - mu * size - roots[u]
            for T, weight in zip(ts, nu):
                lhs += weight * sum(1 for i in range(size) if (u << i) <= T)
            assert lhs <= 0, (key, u, size, lhs)
    print(f'{key}: exact dual rechecked, objective={value}')

T = [1 + j*(j-1)//2 for j in range(1, 21)]
for key, expected in [('129:209', 16426)]:
    vals = []
    for option, coefficient in lp[key]['x'].items():
        u, prefix_size = map(int, option.strip('()').split(','))
        coefficient = Fraction(coefficient)
        assert coefficient >= 0 and coefficient.denominator == 1
        if coefficient:
            assert coefficient == 1
            vals.extend(u * (1 << i) for i in range(prefix_size))
    vals.sort()
    assert len(vals) == 129 == len(set(vals))
    assert max(vals) <= int(key.split(':')[1])
    assert all(x % 2 or x // 2 in vals for x in vals)
    assert all(sum(x <= threshold for x in vals) >= j
               for j, threshold in enumerate(T, 1))
    assert sum(vals) == expected
    print(f'{key}: literal inventory rechecked, n=129, sum={expected}, all 20 rank rows pass')
# M=210's LP vertex is fractional. The integer witness is the separately delivered
# branch-and-bound inventory, not a falsely integral version of that LP point.
vals = [int(x) for x in (root/'review'/'witness_210.txt').read_text().split()]
assert len(vals) == 129 == len(set(vals)) and 1 <= min(vals) and max(vals) <= 210
assert all(x % 2 or x//2 in vals for x in vals)
assert all(sum(x <= threshold for x in vals) >= j for j, threshold in enumerate(T, 1))
assert sum(vals) == 16538
print('129:210: independent B&B witness rechecked, n=129, sum=16538, all 20 rank rows pass')
print('PASS: decisive evidence verified without calling any LP solver')
