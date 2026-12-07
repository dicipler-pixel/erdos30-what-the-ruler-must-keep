#!/usr/bin/env python3
"""Samwise independent replay of Dot's 'Face Lab 34: The Half-Tick Exit'. Not a port of the JS.
Claims 1-4 (+ geometry table).  Usage: python3 check_facelab34.py"""
import itertools, math, json, sys
from collections import defaultdict
from fractions import Fraction

K = 8
# ---------- (1) enumerate ALL 8-mark Golomb rulers with last mark <= 40, bitmask DFS ----------
def enumerate_golomb(k, maxspan):
    out = []
    def rec(marks, diffs, last):
        if len(marks) == k:
            out.append(tuple(marks)); return
        need = k - len(marks)
        for m in range(last + 1, maxspan - (need - 1) + 1):
            nd = 0; ok = True
            for x in marks:
                bit = 1 << (m - x)
                if diffs & bit or nd & bit: ok = False; break
                nd |= bit
            if ok:
                marks.append(m); rec(marks, diffs | nd, m); marks.pop()
    rec([0], 0, 0)
    return out

allr = enumerate_golomb(K, 40)
bySpan = defaultdict(list)
for r in allr: bySpan[r[-1]].append(r)
print("span: count (mirrors separate)")
band = {}
for D in range(30, 41):
    print(" ", D, len(bySpan[D]))
for D in range(34, 41): band[D] = set(bySpan[D])
total = sum(len(band[D]) for D in band)
mirror = lambda r: tuple(r[-1] - x for x in reversed(r))
assert all(mirror(r) in band[r[-1]] for D in band for r in band[D])
selfmirror = sum(1 for D in band for r in band[D] if mirror(r) == r)
print("CLAIM1 total 34..40 =", total, " per span:", {D: len(band[D]) for D in band},
      " self-mirror:", selfmirror, " up to mirror:", (total + selfmirror) // 2)

# ---------- order type: sign of every comparison between every two distinct difference-intervals ----------
def intervals(k): return [(i, j) for i in range(k) for j in range(i + 1, k)]
IV = intervals(K)
def order_type(p):
    d = [p[j] - p[i] for i, j in IV]
    return tuple((x > y) - (x < y) for x, y in itertools.combinations(d, 2))   # all 378 comparisons

def golomb_strict(p):
    if any(p[i + 1] <= p[i] for i in range(len(p) - 1)): return False
    d = [p[j] - p[i] for i, j in IV]; return len(set(d)) == len(d)

# ---------- (2) triple moves ----------
# unordered pairs {A,B} in same span, differing in exactly 3 internal marks, each by exactly +-1
def triple_pairs(rulers):
    S = set(rulers); res = []
    for A in rulers:
        for idx in itertools.combinations(range(1, K - 1), 3):
            for sg in itertools.product((1, -1), repeat=3):
                B = list(A)
                for i, s in zip(idx, sg): B[i] += s
                B = tuple(B)
                if B in S and A < B:      # tuple order dedups unordered pair
                    res.append((A, B, idx, sg))
    return res
# also an all-pairs cross-check (O(n^2)) of the same definition, independent of the move generator
def triple_pairs_bruteforce(rulers):
    n = 0
    for A, B in itertools.combinations(rulers, 2):
        df = [b - a for a, b in zip(A, B)]
        nz = [x for x in df if x]
        if len(nz) == 3 and all(abs(x) == 1 for x in nz): n += 1
    return n

stats = {}; straight = []; allpairs = []
for D in band:
    tp = triple_pairs(sorted(band[D])); bf = triple_pairs_bruteforce(sorted(band[D]))
    assert len(tp) == bf, (D, len(tp), bf)
    cl = [(A, B, idx, sg) for A, B, idx, sg in tp if order_type(A) == order_type(B)]
    stats[D] = (len(band[D]), len(tp), len(cl)); straight += cl; allpairs += tp
print("CLAIM2 per span (rulers, triple pairs, straight-clear):", stats)
print("  totals pairs =", sum(v[1] for v in stats.values()), " straight clear =", len(straight))
for A, B, idx, sg in straight: print("  clear:", A, "->", B, "marks", idx, "signs", sg)
if len(straight) == 2:
    (A1, B1, *_), (A2, B2, *_) = straight
    print("  mirror pair?", mirror(A1) == B2 and mirror(B1) == A2, "(mirror swaps A,B roles)")

# ---------- walls ----------
# wall = equality of two disjoint contiguous gap-blocks (left block vs right block), or one gap = 0
def walls(k):
    n = k - 1; W = {}
    for g in range(n):
        v = [0] * n; v[g] = 1; W[tuple(v)] = ("collapse", g)
    for a in range(n + 1):
        for b in range(a + 1, n + 1):
            for c in range(b, n + 1):
                for d in range(c + 1, n + 1):
                    v = [0] * n
                    for i in range(a, b): v[i] += 1
                    for i in range(c, d): v[i] -= 1
                    W[tuple(v)] = ("eq", (a, b, c, d))
    return W
def direction(v):
    n = len(v); s = sum(v); u = [n * x - s for x in v]
    g = 0
    for x in u: g = math.gcd(g, x)
    u = [x // g for x in u]
    f = next(x for x in u if x)
    if f < 0: u = [-x for x in u]
    return tuple(u)
print("GEOMETRY k: walls, C(n+2,4)+n, directions, oriented faces")
for k in range(4, 9):
    n = k - 1; W = walls(k); dirs = defaultdict(list)
    for v in W: dirs[direction(v)].append(v)
    assert len(W) == math.comb(n + 2, 4) + n
    print("  ", k, len(W), math.comb(n + 2, 4) + n, len(dirs), 2 * len(dirs))
    if k == 5:
        for u, vs in dirs.items():
            if len(vs) > 1: print("     parallel walls (same normal):", vs)
W8 = list(walls(K).keys())
def gaps(p): return [p[i + 1] - p[i] for i in range(len(p) - 1)]
def wall_vals(p):
    g = gaps(p); return [sum(a * b for a, b in zip(v, g)) for v in W8]
def wall_name(v):
    pos = ["g%d" % (i + 1) for i, x in enumerate(v) if x == 1]; neg = ["g%d" % (i + 1) for i, x in enumerate(v) if x == -1]
    return (" + ".join(pos) or "0") + " = " + (" + ".join(neg) or "0")

# ---------- (3) the box ----------
def box_report(A, B, idx, sg, label):
    print("---", label, A, "->", B, "moving marks", idx)
    sgnA = [(x > 0) - (x < 0) for x in wall_vals(A)]
    assert 0 not in sgnA
    res = {}
    for m in range(8):
        C = list(A)
        for q in range(3):
            if m >> q & 1: C[idx[q]] += sg[q]
        C = tuple(C)
        vals = wall_vals(C)
        zero = [W8[i] for i, x in enumerate(vals) if x == 0]
        flipped = [W8[i] for i, x in enumerate(vals) if x * sgnA[i] < 0]
        res[m] = dict(ruler=C, golomb=golomb_strict(C), zero=zero, flipped=len(flipped), same_ot=order_type(C) == order_type(A))
        print("  corner %s %s golomb=%s zero-walls=%d flipped-walls=%d" % (format(m, '03b')[::-1], C, res[m]['golomb'], len(zero), len(flipped)))
        for v in zero[:4]: print("       hits:", wall_name(v))
    inner = [res[m] for m in range(1, 7)]
    print("  six intermediate corners: not Golomb:", sum(not r['golomb'] for r in inner), "of 6;",
          " each hits >=1 exact equality wall:", sum(1 for r in inner if r['zero']), "of 6;",
          " corners with NO zero wall yet not clear (flipped sides only):", sum(1 for r in inner if not r['zero'] and r['flipped']))
    # straight line: all wall values linear in t; no zero in (0,1) iff signs at both ends agree
    vA, vB = wall_vals(A), wall_vals(B)
    cross = sum(1 for a, b in zip(vA, vB) if a * b <= 0)
    print("  straight segment walls crossed/touched:", cross)
    return res

# half-tick routes: points 2A + u on axes idx, u in {0,1,2}^3, monotone unit steps from (0,0,0) to (2,2,2)
def halftick(A, idx, sg, clear_fn):
    def pt(u):
        p = [2 * x for x in A]
        for q in range(3): p[idx[q]] += sg[q] * u[q]
        return tuple(p)
    ok = {u: clear_fn(pt(u)) for u in itertools.product(range(3), repeat=3)}
    from functools import lru_cache
    @lru_cache(None)
    def cnt(u):
        if not ok[u]: return 0
        if u == (2, 2, 2): return 1
        t = 0
        for q in range(3):
            if u[q] < 2:
                w = list(u); w[q] += 1; t += cnt(tuple(w))
        return t
    # undirected connectivity (any +-1 half-tick steps)
    seen = {(0, 0, 0)}; st = [(0, 0, 0)]
    while st:
        u = st.pop()
        for q in range(3):
            for dd in (-1, 1):
                w = list(u); w[q] += dd; w = tuple(w)
                if all(0 <= x <= 2 for x in w) and ok[w] and w not in seen: seen.add(w); st.append(w)
    return cnt((0, 0, 0)), sum(ok.values()), (2, 2, 2) in seen, ok

def sign_clear_fn(A):
    s = [(x > 0) - (x < 0) for x in wall_vals(A)]
    return lambda p: all(a * b > 0 for a, b in zip(s, wall_vals(p)))
def golomb_fn(p): return golomb_strict(p)

if len(straight) == 2:
    for label, (A, B, idx, sg) in zip(("exemplar 1", "exemplar 2 (mirror)"), straight):
        box_report(A, B, idx, sg, label)
        r1, nclear, conn, ok = halftick(A, idx, sg, sign_clear_fn(A))
        r2, nclear2, conn2, _ = halftick(A, idx, sg, golomb_fn)
        print("  (4) half-tick monotone routes [reading: no wall changes side] =", r1, " clear lattice points", nclear, "of 27, endpoints connected:", conn)
        print("      alt reading [every route point is a strict Golomb ruler on the doubled grid] =", r2, " points", nclear2, "of 27, connected:", conn2)
        print("      clear points (u):", sorted(u for u, v in ok.items() if v))
        print("      whole-tick corners (u in {0,2}^3) clear:", sorted(u for u, v in ok.items() if v and all(x in (0, 2) for x in u)))

# ---------- context: same box question for all 266 pairs (alt reading: route through strict Golomb rulers on half grid) ----------
n_route = 0; n_corner_dead = 0; rows = []
for A, B, idx, sg in allpairs:
    r, _, conn, _ = halftick(A, idx, sg, golomb_fn)
    if r: n_route += 1
    rows.append((A[-1], r))
print("CONTEXT all 266 pairs: with >=1 monotone half-grid Golomb route in box:", n_route,
      " (note: for pairs whose endpoints differ in order type this is not a wall-free route)")
json.dump({"claim1_total": total, "per_span": {D: len(band[D]) for D in band}, "census": {D: stats[D] for D in stats}},
          open("facelab34_summary.json", "w"), indent=1)

# ---------- extras: (a) readout-label consistency over all 27 box points, (b) chamber population ----------
if len(straight) == 2:
    for label, (A, B, idx, sg) in zip(("ex1", "ex2"), straight):
        sgnA = [(x > 0) - (x < 0) for x in wall_vals(A)]
        mislabel = 0
        for u in itertools.product(range(3), repeat=3):
            p = [2 * x for x in A]
            for q in range(3): p[idx[q]] += sg[q] * u[q]
            vals = wall_vals(p)
            nz = any(x == 0 for x in vals); fl = any(x * s < 0 for x, s in zip(vals, sgnA))
            if (not nz) and fl: mislabel += 1   # page would print "Clear: all signed walls retain their side" but a wall flipped
        print("EXTRA %s: lattice points where the page's readout says Clear although a wall changed side: %d of 27" % (label, mislabel))
    byot = defaultdict(list)
    for r in band[40]: byot[order_type(r)].append(r)
    print("EXTRA span-40: rulers", len(band[40]), "distinct order types (chambers hit)", len(byot),
          "chamber size histogram", dict(sorted(__import__('collections').Counter(len(v) for v in byot.values()).items())))
    for A, B, idx, sg in straight:
        print("  chamber of", A, "contains integer span-40 rulers:", byot[order_type(A)])
