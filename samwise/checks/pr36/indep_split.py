# SCRIPT: SAMWISE_PR36_INDEP_SPLIT
# Independent check of PR #36 (samwise). Different method from split_classes.py:
# each mark set becomes its level sequence (for t = 1..D, the bitmask of index pairs
# whose gap is exactly t). Records agree through level t iff these sequences agree on
# their first t entries, so m*(A) = 1 + (longest common prefix of A's sequence with
# any genuine ruler's sequence). That prefix is found by bisect in the sorted list of
# ruler sequences (the best match is a neighbour of the insertion point).
import sys, bisect
from itertools import combinations
from collections import defaultdict

def seq(marks, D):
    k = len(marks); s = [0]*(D+1); b = 0
    for i in range(k):
        for j in range(i+1, k):
            s[marks[j]-marks[i]] |= 1 << b; b += 1
    return tuple(s[1:])

def lcp(a, b):
    n = 0
    for x, y in zip(a, b):
        if x != y: break
        n += 1
    return n

def run(k, D):
    sets = [(0,)+m+(D,) for m in combinations(range(1, D), k-2)]
    rul = []; info = []
    for m in sets:
        d = [m[j]-m[i] for i in range(k) for j in range(i+1, k)]
        r = len(set(d)) == len(d)
        info.append((tuple(sorted(d)), r))
        if r: rul.append(seq(m, D))
    if not rul: return len(sets), 0, []
    rul.sort()
    cls = defaultdict(list)
    for m, (key, r) in zip(sets, info):
        if r: ms = None
        else:
            s = seq(m, D); p = bisect.bisect_left(rul, s); best = 0
            for q in (p-1, p):
                if 0 <= q < len(rul): best = max(best, lcp(s, rul[q]))
            ms = best + 1
        cls[key].append((m, ms))
    splits = [v for v in cls.values() if len({x[1] for x in v}) > 1]
    return len(sets), len(rul), splits

tot = 0
for k, lo, hi in [(3, 3, 60), (4, 1, 60), (5, 1, 60), (6, 1, 60), (7, 1, 35)]:
    first_r = None; n = 0; sp_all = []
    for D in range(max(lo, k-1), hi+1):
        a, r, sp = run(k, D); n += a
        if r and first_r is None: first_r = D
        for v in sp: sp_all.append((D, v))
    tot += n if k >= 4 else 0
    print(f"k={k} D<= {hi}: sets {n:,}, first span with a ruler {first_r}, split classes {len(sp_all)}", flush=True)
    for D, v in sp_all: print(f"   D={D}: " + "; ".join(f"{m} m*={s}" for m, s in sorted(v)), flush=True)
# 8 marks: any ruler at span <= 33?
cnt = 0; nsets = 0
for D in range(7, 34):
    for mid in combinations(range(1, D), 6):
        m = (0,)+mid+(D,); nsets += 1
        d = {m[j]-m[i] for i in range(8) for j in range(i+1, 8)}
        if len(d) == 28: cnt += 1
print(f"k=8 spans 7..33: {nsets:,} sets, genuine rulers {cnt}", flush=True)
