# SCRIPT: indep.py
# Samwise independent replay of PR #33 (dot-labelled-overlap-sieve).
# Own method: minimum deletion by brute force over kept subsets with a direct
# cyclic-difference test; pair cut from direct "does deleting {i,j} leave any
# collision pair" counting of colliding difference pairs; no shared code.
from itertools import combinations
import sys

def cyclic_ok(s, M):
    seen = set()
    for x in s:
        for y in s:
            if x != y:
                d = (x - y) % M
                if d in seen: return False
                seen.add(d)
    return True

def collisions(a, M):
    """Labelled conflict events: list of frozensets of marks. Own derivation:
    for each unordered pair of distinct unordered mark-pairs {p,q}, they collide
    mod M if some orientation gives equal residues; plus antipodal single pairs."""
    pairs = list(combinations(a, 2))
    ev = []
    for (x, y) in pairs:
        if (2 * (y - x)) % M == 0: ev.append(frozenset((x, y)))
    for p, q in combinations(pairs, 2):
        dp = {(p[1]-p[0]) % M, (p[0]-p[1]) % M}
        dq = {(q[1]-q[0]) % M, (q[0]-q[1]) % M}
        if dp & dq: ev.append(frozenset(p) | frozenset(q))
    return ev

def min_del(a, M):
    n = len(a)
    for k in range(n + 1):
        for D in combinations(a, k):
            keep = [x for x in a if x not in D]
            if cyclic_ok(keep, M): return k
    return n

def rulers(N):
    out = []
    def rec(a, diffs):
        out.append(list(a))
        for x in range(a[-1] + 1, N):
            ds = [x - y for y in a]
            if any(d in diffs for d in ds): continue
            rec(a + [x], diffs | set(ds))
    rec([0], set())
    return out

def packing_bounds(E):
    """solo: max number of pairwise-disjoint supports; triple: max over packings
    of disjoint units where a unit is a support (weight 1) or the union of three
    pairwise-meeting supports with empty common intersection (weight 2)."""
    E = list(set(E))
    T = set()
    for x, y, z in combinations(E, 3):
        if x & y and x & z and y & z and not (x & y & z): T.add(x | y | z)
    def best(units):
        units = sorted(units, key=lambda u: -u[1])
        b = 0
        def go(i, used, w):
            nonlocal b
            if w > b: b = w
            for j in range(i, len(units)):
                s, ww = units[j]
                if not (s & used): go(j + 1, used | s, w + ww)
        go(0, frozenset(), 0)
        return b
    solo = best([(e, 1) for e in E])
    triple = best([(e, 1) for e in E] + [(t, 2) for t in T]) if T else solo
    return solo, triple

def cut(a, ev):
    m = len(ev)
    if any(all(x in e for e in ev) for x in a): return 1
    if any(all((x in e) or (y in e) for e in ev) for x, y in combinations(a, 2)): return 2
    return 3

tot = dict(rulers=0, cells=0, nonempty=0, better=0, improvedCells=0, oldExact=0, newExact=0, oldExactCells=0, newExactCells=0, noconflict_direct_ok=0)
misses = []
for N in range(7, 24):
    R = rulers(N); tot['rulers'] += len(R)
    cell = {M: [0, 0, 0, 0] for M in range(N, 2 * N - 2)}
    for a in R:
        for M in range(N, 2 * N - 2):
            ev = collisions(a, M)
            if not ev:
                assert cyclic_ok(a, M); tot['noconflict_direct_ok'] += 1; continue
            tot['nonempty'] += 1
            r = min_del(a, M)
            solo, triple = packing_bounds(ev)
            c = cut(a, ev); mixed = max(triple, c)
            assert solo <= triple <= mixed <= r
            tot['better'] += triple > solo; tot['oldExact'] += triple == r; tot['newExact'] += mixed == r
            if triple < r: misses.append((N, M, a, r, triple, mixed))
            for i, v in enumerate((solo, triple, mixed, r)): cell[M][i] = max(cell[M][i], v)
    for p, q, s, r in cell.values():
        tot['cells'] += 1; tot['improvedCells'] += q > p; tot['oldExactCells'] += q == r; tot['newExactCells'] += s == r
    print(N, len(R), file=sys.stderr)
print('CENSUS', tot)
print('MISSES', misses)
