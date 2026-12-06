# SCRIPT: hold.py
# Samwise independent check of PR #33 prefix comparison (N=18..23, rho>=2).
from itertools import combinations
from indep_lib import collisions, min_del, rulers
h = dict(cases=0, at2=0, at3=0, one=0, two=0, better=0, worse=0, pairScores=0)
for N in range(18, 24):
    for a in rulers(N):
        for M in range(N, 2*N-2):
            ev = collisions(a, M)
            if not ev: continue
            r = min_del(a, M)
            if r < 2: continue
            h['cases'] += 1; h['at2'] += r == 2; h['at3'] += r == 3
            cnt = [sum(x in e for e in ev) for x in a]
            g = max(range(len(a)), key=lambda i: (cnt[i], -i))
            best = -1; pq = None
            for i, j in combinations(range(len(a)), 2):
                h['pairScores'] += 1
                c = sum((a[i] in e) or (a[j] in e) for e in ev)
                if c > best: best = c; pq = (a[i], a[j])
            x = 1 + min_del([m for m in a if m != a[g]], M) == r
            y = 2 + min_del([m for m in a if m not in pq], M) == r
            h['one'] += x; h['two'] += y; h['better'] += y and not x; h['worse'] += x and not y
print('HOLD', h)
