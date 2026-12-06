# SCRIPT: stress.py
# Samwise check of PR #33 seeded stress (port of its xorshift draw rule only;
# minimum deletion and greedy scoring are Samwise's own brute-force code).
from itertools import combinations
from indep_lib import collisions, min_del
seed = 0x30ed2026
def rng(n):
    global seed
    seed ^= (seed << 13) & 0xffffffff; seed ^= seed >> 17; seed ^= (seed << 5) & 0xffffffff
    return seed % n
s = dict(used=0, r3=0, r4plus=0, miss1=0, miss2=0)
for k in range(10000):
    n = 7 + rng(4); a = [0]; d = set()
    while len(a) < n:
        ch = []
        for x in range(1, 70):
            if x in a: continue
            ds = [abs(x - y) for y in a]
            if len(set(ds)) == len(ds) and not any(l in d for l in ds): ch.append((x, ds))
        if not ch: break
        x, ds = ch[rng(len(ch))]; a.append(x); d.update(ds)
    if len(a) < n: continue
    a.sort(); span = a[-1]; M = span + 1 + rng(span - 1)
    ev = collisions(a, M); s['used'] += 1
    r = min_del(a, M) if ev else 0
    if r < 3: continue
    s['r3' if r == 3 else 'r4plus'] += 1
    cnt = [sum(x in e for e in ev) for x in a]
    g = max(range(n), key=lambda i: (cnt[i], -i)); best = -1
    for i, j in combinations(range(n), 2):
        c = sum((a[i] in e) or (a[j] in e) for e in ev)
        if c > best: best = c; pq = (a[i], a[j])
    s['miss1'] += 1 + min_del([m for m in a if m != a[g]], M) > r
    s['miss2'] += 2 + min_del([m for m in a if m not in pq], M) > r
print('STRESS', s)
