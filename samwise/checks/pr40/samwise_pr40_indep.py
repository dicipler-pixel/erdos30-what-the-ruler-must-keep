# SCRIPT: SAMWISE_PR40_INDEP
# Independent recount for PR #40 (C1, C2, C5, C6). Own code; imports nothing from the repo.
from itertools import combinations
from collections import Counter

def marksets(k, D):
    for mid in combinations(range(1, D), k - 2):
        yield (0,) + mid + (D,)

def sidon(A):
    d = [b - a for a, b in combinations(A, 2)]
    return len(d) == len(set(d))

def rec(A, m):
    return frozenset((i, j) for i, j in combinations(range(len(A)), 2) if A[j] - A[i] <= m)

def mstar(A, rulers, D):
    # least m such that no ruler agrees with A at every level 1..m; None = never
    alive = list(rulers)
    for m in range(1, D + 1):
        ra = rec(A, m)
        alive = [B for B in alive if rec(B, m) == ra]
        if not alive:
            return m
    return None

def dist(k, D):
    S = list(marksets(k, D))
    R = [A for A in S if sidon(A)]
    c = Counter(mstar(A, R, D) for A in S)
    return S, R, c

# C1: (3,2)
S, R, c = dist(3, 2)
print("C1 (3,2): sets", S, "rulers", R, "m* values", dict(c))
# C6: (4,5)
S, R, c = dist(4, 5)
print("C6 (4,5): sets", len(S), "rulers", len(R), "m* values", dict(c))
# C2: (6,17)
S, R, c = dist(6, 17)
print("C2 (6,17): sets", len(S), "rulers", len(R), "distribution", sorted(c.items(), key=lambda x: (x[0] is None, x[0] or 0)))
nonr_above3 = sum(1 for A in S if not sidon(A) and (mstar(A, R, 17) or 0) > 3)
print("C2 non-rulers with m* > 3:", nonr_above3)
lv = sorted({next(m for m in range(1, 18) if rec(A, m) != rec(B, m)) for A, B in combinations(R, 2)})
print("C2 first-difference levels between distinct rulers:", lv)
# C5
for A in [(0, 1, 4, 10, 12, 17), (0, 1, 4, 10, 15, 17)]:
    d = Counter(b - a for a, b in combinations(A, 2))
    print("C5", A, "sidon", sidon(A), "mult(3)", d[3], "max mult", max(d.values()), "missing from 1..17", sorted(set(range(1, 18)) - set(d)))
