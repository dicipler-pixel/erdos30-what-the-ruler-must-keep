# SCRIPT: SAMWISE_PR38_HOMOMETRY_OWN
# Independent check for PR #38: brute-force grouping by difference multiset
# (no reconstruction), plus m* via max over rulers of first-difference level.
import sys, time
from itertools import combinations
from collections import defaultdict
import numpy as np

def dm(A):
    return tuple(sorted(y - x for x, y in combinations(A, 2)))
def mir(A):
    D = A[-1]; return tuple(sorted(D - x for x in A))

def classes(k, Dmax):
    """per span D: number of sets, classes, and non-mirror homometric classes."""
    out = []
    for D in range(k - 1 if k > 1 else 0, Dmax + 1):
        g = defaultdict(list)
        n = 0
        for mid in combinations(range(1, D), k - 2):
            A = (0,) + mid + (D,)
            g[dm(A)].append(A); n += 1
        bad = []
        for key, mem in g.items():
            if len(mem) > 2 or (len(mem) == 2 and mem[1] != mir(mem[0])):
                bad.append(mem)
        out.append((D, n, len(g), bad))
    return out

t0 = time.time()
for k, Dmax in ((2, 100), (3, 100), (4, 100), (5, 70)):
    res = classes(k, Dmax)
    N = sum(r[1] for r in res); nb = sum(len(r[3]) for r in res)
    print(f"k={k} spans {res[0][0]}..{Dmax}: {N:,} sets, {sum(r[2] for r in res):,} classes, "
          f"{nb} classes not (singleton or mirror pair)  [{time.time()-t0:.1f}s]")
    sys.stdout.flush()

# k=6: least span with a non-mirror homometric class
for D in range(5, 30):
    res = classes(6, D)[-1]
    if res[3]:
        print(f"k=6: least span with a non-mirror homometric class: {D}; {len(res[3])} such classes there, e.g. {res[3][0]}")
        break
A, B = (0, 1, 4, 10, 12, 17), (0, 1, 8, 11, 13, 17)
print("k=6 Golomb pair", A, B, "homometric:", dm(A) == dm(B), "mirror:", B == mir(A),
      "both Golomb:", len(set(dm(A))) == 15 and len(set(dm(B))) == 15)
# least span with non-mirror homometric pair among Golomb 6-mark rulers
for D in range(17, 30):
    g = defaultdict(list)
    for mid in combinations(range(1, D), 4):
        S = (0,) + mid + (D,); d = dm(S)
        if len(set(d)) == 15: g[d].append(S)
    bad = [m for m in g.values() if len(m) > 2 or (len(m) == 2 and m[1] != mir(m[0]))]
    if bad:
        print(f"k=6 Golomb: least span with non-mirror homometric pair: {D}: {bad}"); break

# m* reflection invariance, own formula: m*(A) = max over rulers R of
# min{ min(gA_p, gR_p) : gA_p != gR_p }  (rulers themselves: None)
def mstar_all(k, D):
    pairs = list(combinations(range(k), 2))
    sets = [(0,) + m + (D,) for m in combinations(range(1, D), k - 2)]
    G = np.array([[A[j] - A[i] for i, j in pairs] for A in sets], dtype=np.int32)
    isr = np.array([len(set(r)) == len(r) for r in G])
    R = G[isr]
    idx = {A: n for n, A in enumerate(sets)}
    ms = np.zeros(len(sets), dtype=np.int32)
    BIG = 10**6
    for s in range(0, len(sets), 2000):
        a = G[s:s+2000][:, None, :]; r = R[None, :, :]
        m = np.where(a != r, np.minimum(a, r), BIG).min(axis=2)  # BIG when identical
        ms[s:s+2000] = m.max(axis=1)
    ms[isr] = -1
    dis = sum(1 for A, n in idx.items() if ms[n] != ms[idx[mir(A)]])
    return len(sets), int(isr.sum()), dis, ms, sets

tot = 0
for k, D in ((6, 17), (6, 25), (7, 25), (7, 29)):
    n, nr, dis, ms, sets = mstar_all(k, D); tot += n
    print(f"m* ({k},{D}): {n:,} sets, {nr} rulers, {dis} sets with m*(A) != m*(mirror A)  [{time.time()-t0:.1f}s]")
    sys.stdout.flush()
print(f"m* total sets: {tot:,}")
