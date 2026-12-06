# SCRIPT: ERDOS30_PAPER_CHECKS_01
# Recomputes every Singer-side number that "Erdős Problem 30: What the Ruler Must Keep" (full paper v1) states.
# Why it proves what it claims: each Singer set is rebuilt from a primitive polynomial whose primitivity is
# checked; planarity is checked by counting all directed differences; gaps, empty-window counts and the small-gap
# census are then read directly from the sorted marks of every unit-dilate class (classes = orbits of doubling,
# which fixes D because 2D = D). Nothing is taken from earlier outputs.
# Writes paper_checks.json and paper_checks.txt.
import math, json
import numpy as np
from sympy import factorint, isprime

lines = []
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); lines.append(s)

POLYS = {4: (12, [12, 6, 4, 1, 0]), 5: (15, [15, 1, 0]), 6: (18, [18, 7, 0]), 7: (21, [21, 2, 0]),
         8: (24, [24, 7, 2, 1, 0]), 9: (27, [27, 5, 2, 1, 0]), 10: (30, [30, 6, 4, 1, 0])}

def build(m):
    n, ex = POLYS[m]
    F = sum(1 << e for e in ex)
    q = 2**m; v = q*q + q + 1; k = q + 1; N2 = 2**n - 1
    def mul(a, b):
        r = 0
        while b:
            if b & 1: r ^= a
            b >>= 1; a <<= 1
            if a >> n: a ^= F
        return r
    def pw(a, e):
        r = 1
        while e:
            if e & 1: r = mul(r, a)
            a = mul(a, a); e >>= 1
        return r
    prim = pw(2, N2) == 1 and all(pw(2, N2 // p) != 1 for p in factorint(N2))
    trb = [(1 << j) ^ pw(1 << j, q) ^ pw(1 << j, q*q) for j in range(n)]
    D = []; z = 1
    for i in range(v):
        tr = 0; x = z; j = 0
        while x:
            if x & 1: tr ^= trb[j]
            x >>= 1; j += 1
        if tr == 0: D.append(i)
        z <<= 1
        if z >> n: z ^= F
    D = np.array(D, dtype=np.int64)
    return dict(q=q, v=v, k=k, n=n, poly=hex(F), primitive=prim, D=D)

out = {}
for m in range(4, 11):
    B = build(m); q, v, k, D = B['q'], B['v'], B['k'], B['D']
    assert B['primitive'] and len(D) == k
    if m <= 9:
        dif = np.bincount(((D[:, None] - D[None, :]) % v).ravel(), minlength=v)
        planar = bool(dif[0] == k and (dif[1:] == 1).all())
    else:  # q = 1024: check by sorted difference list, in chunks
        cnt = np.zeros(v, dtype=np.int32)
        for i0 in range(0, k, 128):
            np.add.at(cnt, ((D[i0:i0+128, None] - D[None, :]) % v).ravel(), 1)
        planar = bool(cnt[0] == k and (cnt[1:] == 1).all())
    twoD = bool(set(((2*D) % v).tolist()) == set(D.tolist()))
    r = math.ceil(v/k*math.log(k))
    seen = np.zeros(v, dtype=bool)
    ncls = 0; orbit_sizes = set(); Gmax = 0; Gu = []; Gmin = v; N0 = 0
    small_ok = True; theta4 = {0: 0, 1: 0}; halving_ok = True; zero_in_record = []
    for u in range(1, v):
        if seen[u] or math.gcd(u, v) != 1: continue
        t = u; cnt_o = 0
        while True:
            seen[t] = True; cnt_o += 1; t = (2*t) % v
            if t == u: break
        orbit_sizes.add(cnt_o); ncls += 1
        S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v))
        N0 += cnt_o*int(np.clip(g - r, 0, None).sum())
        gm = int(g.max())
        if gm > Gmax: Gmax, Gu = gm, [u]
        elif gm == Gmax: Gu.append(u)
        Gmin = min(Gmin, gm)
        n1, n2, n4 = int((g == 1).sum()), int((g == 2).sum()), int((g >= 4).sum())
        th4 = n4 - (k - 3)
        if n1 != 1 or n2 != 1 or th4 not in (0, 1): small_ok = False
        else: theta4[th4] += 1
        gs = set(g.tolist())
        if any((x % 2 == 0) and (x//2 not in gs) for x in gs): halving_ok = False
    # record classes: does the residue 0 lie inside a record gap?
    for u in Gu:
        S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v)); i = int(np.argmax(g))
        a = int(S[i]); zero_in_record.append(bool((0 - a) % v < g[i] and (0 - a) % v > 0))
    phi = sum(1 for x in range(1, v) if math.gcd(x, v) == 1) if v < 300000 else None
    M = ncls/2
    rand = (v/k)*(math.log(k) + math.log(M) + 0.5772156649)
    res = dict(q=q, v=v, v_prime=bool(isprime(v)), poly=B['poly'], planar=planar, twoD_equals_D=twoD,
               zero_in_D=bool(0 in set(D.tolist())), classes=ncls, orbit_sizes=sorted(orbit_sizes), r=r,
               G=Gmax, G_units=[int(x) for x in Gu[:4]], Gmin=Gmin, N0=N0, windows=ncls*3*m*v,
               G_over_window=round(Gmax/(v/k*math.log(k)), 4), random_model=round(rand, 1),
               G_over_random=round(Gmax/rand, 3), excess=round(k - math.sqrt(v - Gmax + 1), 3),
               small_gap_census_holds=small_ok, theta4_counts=theta4, halving_holds=halving_ok,
               zero_in_record_gap=zero_in_record,
               diameter_cap_1p88607=round(1.88607*k**1.5 - k + 1, 1) if k >= 483 else None,
               shakan=round(2*v/k - 2, 1) if isprime(v) else None)
    out[q] = res
    say(json.dumps(res))
    if m == 9:
        # the master paper's q = 512 pair
        for u, wantG, wantN0 in [(1229, 2229, 0), (515, 3612, 416)]:
            S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v))
            n0 = int(np.clip(g - 3196, 0, None).sum())
            i1 = int(np.where(g == 1)[0][0]); adj = int(S[i1])
            say(f'q=512 pair u={u}: G={int(g.max())} (stated {wantG}), N0 at r=3196 = {n0} (stated {wantN0}), adjacent pair starts {adj}')
            if u == 515:
                Sset = set(S.tolist()); starts = [a for a in range(v) if all(((a + j) % v) not in Sset for j in range(3196))] if False else None
                # empty starts = positions a with no mark in [a, a+3196): inside the gap after mark s, starts s+1 .. s+g-3196
                i = int(np.argmax(g)); s = int(S[i])
                say(f'  empty starts for u=515: {(s+1) % v} to {(s+int(g[i])-3196) % v} (stated 261057-261472)')
        for u, a0 in [(1229, 228956), (515, 228558)]:
            S = set(((u*D) % v).tolist())
            near = sorted(((x - a0 + v//2) % v) - v//2 for x in S if abs(((x - a0 + v//2) % v) - v//2) <= 2012)
            say(f'  u={u}: marks within +-2012 of the adjacent pair start {a0}: {near}')
        for u, st, want in [(1229, 261662, 13), (515, 261264, 0)]:
            S = set(((u*D) % v).tolist()); occ = sum(1 for j in range(3196) if (st + j) % v in S)
            say(f'  u={u}: occupancy of the window at {st} = {occ} (stated {want})')
    if m == 10:
        for u in (18079, 13609):
            S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v))
            gs = sorted(g.tolist(), reverse=True)
            say(f'q=1024 u={u}: G={gs[0]}, next gaps {gs[1:4]}, N0 at r={r}: {int(np.clip(g - r, 0, None).sum())}, contributions {[int(x - r) for x in g if x > r]}')
    if m == 4:
        for u in (29, 11):
            S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v))
            say(f'q=16 u={u}: G={int(g.max())}, N0 at r=46: {int(np.clip(g - 46, 0, None).sum())}')

# the 73-site Sidon pair
say('== 73-site pair ==')
def inv(gaps):
    pts = np.cumsum([0] + gaps[:-1]); vv = sum(gaps)
    d = [(a - b) % vv for a in pts for b in pts if a != b]
    L = len(gaps); invs = {}
    for j in range(1, L + 1):
        invs[j] = sorted(sum(gaps[(i + t) % L] for t in range(j)) for i in range(L))
    return vv, len(set(d)), invs
A = [16, 5, 17, 2, 6, 4, 3, 20]; Bg = [16, 5, 3, 4, 6, 17, 2, 20]
va, da, ia = inv(A); vb, db, ib = inv(Bg)
say('moduli', va, vb, 'distinct directed differences', da, db)
for j in range(1, 9):
    say(f'  length {j}: equal={ia[j] == ib[j]}' + ('' if ia[j] == ib[j] else f'  A {ia[j]}  B {ib[j]}'))
mirror = Bg == A[::-1] or any(Bg == (A[::-1][i:] + A[::-1][:i]) for i in range(8))
rot = any(Bg == A[i:] + A[:i] for i in range(8))
say('B is a rotation of A:', rot, ' B is a rotation of the mirror of A:', mirror)

# cyclic bound check: h(7)=4 and C(7)=3 (brute force)
import itertools
def sidon_int(S):
    d = [b - a for a, b in itertools.combinations(sorted(S), 2)]; return len(d) == len(set(d))
def sidon_cyc(S, vv):
    d = [(a - b) % vv for a in S for b in S if a != b]; return len(d) == len(set(d))
h7 = max(len(S) for r_ in range(1, 8) for S in itertools.combinations(range(1, 8), r_) if sidon_int(S))
c7 = max(len(S) for r_ in range(1, 8) for S in itertools.combinations(range(7), r_) if sidon_cyc(S, 7))
say('h(7) =', h7, ' C(7) =', c7, ' B(7) =', int((1 + math.isqrt(4*7 - 3))//2))
json.dump({str(k_): v_ for k_, v_ in out.items()}, open('paper_checks.json', 'w'), indent=1)
open('paper_checks.txt', 'w').write('\n'.join(lines) + '\n')
