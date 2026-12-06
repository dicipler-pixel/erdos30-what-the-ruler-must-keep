# SCRIPT: SAMWISE_PR6_ORDER_INVARIANT_REPLAY
# Independent replay of PR #6 (written from the README definition, not from order_invariant.py).
import sys
from itertools import combinations
from collections import defaultdict
INF = float('inf')

def sets_of(k, D):
    for c in combinations(range(1, D), k - 2):
        yield (0,) + c + (D,)

def dvec(A):
    k = len(A)
    return tuple(A[j] - A[i] for i in range(k) for j in range(i + 1, k))

def is_ruler(A):
    d = dvec(A); return len(set(d)) == len(d)

def rec(A, m):
    k = len(A)
    return frozenset((i, j) for i in range(k) for j in range(i + 1, k) if A[j] - A[i] <= m)

def delta_literal(A, B, D):
    for m in range(1, D + 1):
        if rec(A, m) != rec(B, m):
            return m
    return INF

def delta_fast(dA, dB):
    v = [min(a, b) for a, b in zip(dA, dB) if a != b]
    return min(v) if v else INF

def mstar_literal(A, rulers, D):
    # least m such that no ruler matches A at every level 1..m
    for m in range(1, D + 1):
        if not any(all(rec(A, j) == rec(B, j) for j in range(1, m + 1)) for B in rulers):
            return m
    return INF

def census(k, D, literal_sample=0):
    S = list(sets_of(k, D)); R = [A for A in S if is_ruler(A)]
    dR = [dvec(B) for B in R]
    ms = {}; survive_max = 0; multi_survivor_at3 = 0; worst = None
    for A in S:
        dA = dvec(A)
        ds = [delta_fast(dA, dB) for dB in dR]
        ms[A] = max(ds) if ds else 1
        if A not in R:
            # how many rulers still match A through level 3 (delta > 3)
            if sum(1 for x in ds if x > 3) > 1: multi_survivor_at3 += 1
            fin = [x for x in ds if x != INF]
            if max(fin) > survive_max:
                survive_max = max(fin); worst = (A, R[ds.index(max(fin))], sorted(ds, reverse=True))
    # literal cross-check of the closed form
    bad = 0; checked = 0
    step = max(1, len(S) // literal_sample) if literal_sample else 1
    for A in S[::step]:
        checked += 1
        if mstar_literal(A, R, D) != ms[A]: bad += 1
    rr = sorted({delta_fast(dvec(a), dvec(b)) for a, b in combinations(R, 2)})
    cls = defaultdict(list)
    for A in S: cls[tuple(sorted(dvec(A)))].append(A)
    multi = [c for c in cls.values() if len(c) > 1]
    split = [c for c in multi if len({ms[A] for A in c}) > 1]
    dist = defaultdict(int)
    for A in S: dist[ms[A]] += 1
    print(f"({k},{D}): sets={len(S)} rulers={len(R)} classes={len(cls)} multi={len(multi)} split={len(split)}")
    print(f"   m* dist={dict(sorted(dist.items(), key=lambda t: (t[0]==INF, t[0])))}")
    print(f"   ruler-ruler first-difference levels={rr}")
    print(f"   closed form vs literal definition: {bad} disagreements on {checked} sets")
    print(f"   non-rulers with >1 ruler surviving through level 3: {multi_survivor_at3}")
    print(f"   longest survival of a reference ruler vs a non-ruler: through level {survive_max-1} (first diff {survive_max}); example {worst[0]} vs {worst[1]}, deltas {worst[2]}")
    for c in split:
        print("   split class:", [(A, ms[A]) for A in c])
    return ms, R

if __name__ == '__main__':
    census(6, 17, literal_sample=0)
    ms, R = census(7, 25, literal_sample=2000)
    # Dot's example
    A = (0,1,4,11,18,23,25); B = (0,1,4,10,18,23,25)
    print("Dot example: B is ruler:", is_ruler(B), " delta(A,B) literal =", delta_literal(A, B, 25),
          " deltas to all rulers:", sorted([delta_fast(dvec(A), dvec(r)) for r in R], reverse=True))
    A = (0,1,4,9,11,17); B = (0,1,4,10,12,17)
    print("(6,17) control: delta literal =", delta_literal(A, B, 17))
    census(7, 26, literal_sample=500)
