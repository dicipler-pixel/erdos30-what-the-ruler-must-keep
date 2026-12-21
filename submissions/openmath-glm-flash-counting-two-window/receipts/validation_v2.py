#!/usr/bin/env python3
# SCRIPT: validation_v2.py
"""Independent successor to validation_receipt.txt. No reconstruction of unspecified sampling."""
from itertools import combinations
from math import comb, isqrt


def check(ok, witness):
    if not ok:
        raise ValueError(witness)


def window(n):
    q = 81 * n**3
    L = (isqrt(isqrt(q // 4)) - 1) // 2
    check(4 * (2*L+1)**4 <= q < 4 * (2*L+3)**4, n)
    return L


for n in range(1, 20002):
    L = window(n)
    check(window(n+1)-L in (0, 1) and 3*L < 2*n, n)
    if n >= 206:
        check(L >= 57 and 3*L < n-1, n)
check([window(n) for n in (201, 206, 224)] == [56, 57, 60], 'endpoints')
print("A: all integer windows 1..20001, L(201,206,224) = 56,57,60")


def check_far(p, d, L):
    a = sum(x <= L for x in p)
    b = sum(x >= p[-1]-L for x in p)
    far = sum(t > L for t in d)
    check(far == comb(len(p), 2)-L >= a*b + 2*(len(p)-a-b), (p, L))
    return far


total = sidon = cases = 0
for k in range(3, 9):
    for tail in combinations(range(1, 26), k-1):
        total += 1
        p = (0, *tail)
        d = {y-x for x,y in combinations(p, 2)}
        if len(d) != comb(k, 2):
            continue
        sidon += 1
        check(p[-1] >= comb(k, 2), p)
        for L in range(1, (p[-1]-1)//3+1):
            if L not in d:
                break
            check_far(p, d, L)
            cases += 1
check(total == 726180 and cases > 0, (total, cases))
print("B: normalized sets k=3..8 span <=25", total, "Sidon", sidon)
print("C: all covered positive L with 3L < span on those Sidon sets", cases)
p = (0, 2, 26, 60, 81, 92, 95, 99, 100, 112, 122, 128, 137)
d = {y-x for x,y in combinations(p, 2)}
check(len(d) == 78 and window(138) == 42 and set(range(1,43)) <= d, p)
check(check_far(p,d,42) == 36, p)
print("D: span 137, 78 distinct differences, L=42, far=36")
for a in range(2, 12):
    for b in range(2, 14-a):
        check(a*b + 2*(13-a-b) == (a-2)*(b-2)+22 >= 22, (a,b))
check(47 <= comb(12,2) == 66, 'arithmetic')
print("E: budget >=22 for a,b >=2 and a+b <=13. NoCover12 48 remains a hypothesis.")
