# SCRIPT: SBB_ROLE_SWAP_CHECKS_01
# Role-swap check of the Singer builder-breaker workbench (3 Dec 2026), using our own code.
# A. q = 2048 rebuilt from OUR OWN primitive polynomial (a different field from the workbench's x^33+x^6+x^4+x+1):
#    planarity, class count, record gap, empty-window count N0 at r = 15617. Record gap and N0 are field-independent
#    because trace-zero sets from different primitive elements are unit dilates of each other.
# B. Forced short-gap theorem (P4): g_(j) <= 1 + C(j,2) for every class and every j, q = 16..1024; and the
#    displayed universal bound, maximised over s, against the least largest gap.
# C. Indexed exclusion (P6): for random known-mark sets M inside record dilates, (M+M-M) \ M never meets D.
# D. The workbench's q = 2048 full-support certificate: moments recomputed by us from its raw histogram,
#    dual feasibility on every j = 0..k in exact rationals, and the objective.
import math, json, random, time
from fractions import Fraction as Fr
import numpy as np
from sympy import factorint
from math import comb

out = {}
WB = '/home/claude/periodic-primes-private/research/erdos30-full-paper-2026-12-05/sources/singer_builder_breaker_20261203/results/'

def singer(n, F, q):
    v = q*q + q + 1; N2 = 2**n - 1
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
    if not (pw(2, N2) == 1 and all(pw(2, N2 // p) != 1 for p in factorint(N2))): return None
    trb = np.array([(1 << j) ^ pw(1 << j, q) ^ pw(1 << j, q*q) for j in range(n)], dtype=np.int64)
    # trace of alpha^i is linear in the bit vector of alpha^i: Tr = XOR of trb[j] over set bits j
    D = []; z = 1
    for i in range(v):
        tr = 0; x = z; j = 0
        while x:
            if x & 1: tr ^= int(trb[j])
            x >>= 1; j += 1
        if tr == 0: D.append(i)
        z <<= 1
        if z >> n: z ^= F
    return np.array(D, dtype=np.int64)

# ---- A. q = 2048 with our own polynomial ----
t0 = time.time()
m = 11; n = 33; q = 2048; v = q*q + q + 1; k = q + 1
D = None
for cand in [(33, 13, 0), (33, 20, 0), (33, 6, 4, 1, 0), (33, 7, 0)]:
    Fp = sum(1 << e for e in cand)
    if Fp == 8589934675: continue  # skip the workbench's own polynomial
    D = singer(n, Fp, q)
    if D is not None and len(D) == k: poly = cand; break
print('q=2048 polynomial', poly, 'built in', round(time.time()-t0, 1), 's')
Ds = np.sort(D)
# planarity: all k(k-1) differences distinct and nonzero mod v
diffs = ((Ds[:, None] - Ds[None, :]) % v)[~np.eye(k, dtype=bool)]
planar = len(np.unique(diffs)) == k*(k-1)
del diffs
r = math.ceil(v/k*math.log(k))
seen = np.zeros(v, dtype=bool); ncls = 0; G = 0; Gu = None; N0 = 0; Gmin = v
for u in range(1, v):
    if seen[u] or math.gcd(u, v) != 1: continue
    t = u; c = 0
    while not seen[t]:
        seen[t] = True; c += 1; t = (2*t) % v
    ncls += 1
    S = np.sort((u*D) % v); g = np.diff(np.append(S, S[0] + v))
    gm = int(g.max())
    N0 += c*int(np.clip(g - r, 0, None).sum())
    if gm > G: G, Gu = gm, u
    Gmin = min(Gmin, gm)
wb = json.load(open(WB + 'q2048_pool.json'))
cert = json.load(open(WB + 'q2048_certificate.json'))
out['A_q2048'] = dict(poly=str(poly), planar=bool(planar), classes=ncls, r=r, G=G, record_unit=Gu, least_G=Gmin,
                      N0=N0, workbench_N0=int(cert['empty']), workbench_total=int(cert['total']), workbench_classes=int(wb['classes']), workbench_G=int(wb['max_gap']),
                      windows=ncls*3*m*v, seconds=round(time.time()-t0, 1))
print(out['A_q2048'])

# ---- B and C on q = 16..1024 (our fields) ----
POLYS = {4: (12, [12, 6, 4, 1, 0]), 5: (15, [15, 1, 0]), 6: (18, [18, 7, 0]), 7: (21, [21, 2, 0]),
         8: (24, [24, 7, 2, 1, 0]), 9: (27, [27, 5, 2, 1, 0]), 10: (30, [30, 6, 4, 1, 0])}
def ubound(q):
    v = q*q + q + 1; k = q + 1; best = 0
    for s in range(1, k):
        val = Fr(v - s - comb(s + 1, 3), k - s) + Fr(k - s - 1, 2)
        best = max(best, math.ceil(val))
    return best
B = {}; Cres = {}
rng = random.Random(20261205)
for mm in range(4, 11):
    nn, ex = POLYS[mm]; qq = 2**mm; vv = qq*qq + qq + 1; kk = qq + 1
    Dq = singer(nn, sum(1 << e for e in ex), qq)
    seen = np.zeros(vv, dtype=bool); ok = True; worst = None; Gmin_q = vv; Grec = 0; urec = None
    for u in range(1, vv):
        if seen[u] or math.gcd(u, vv) != 1: continue
        t = u
        while not seen[t]:
            seen[t] = True; t = (2*t) % vv
        S = np.sort((u*Dq) % vv); g = np.sort(np.diff(np.append(S, S[0] + vv)))
        bnd = 1 + np.array([comb(j, 2) for j in range(1, kk + 1)])
        if (g > bnd).any() or len(set(g.tolist())) != kk: ok = False
        Gmin_q = min(Gmin_q, int(g[-1]))
        if int(g[-1]) > Grec: Grec, urec = int(g[-1]), u
    B[qq] = dict(short_gap_inequality_all_classes=ok, universal_bound=ubound(qq), least_G=Gmin_q,
                 ratio_least_to_bound=round(Gmin_q/ubound(qq), 3))
    # C: indexed exclusion on the record dilate, 20 (4 for q>=512) random known-mark sets of size ~ 3 k^(2/3)
    S = np.sort((urec*Dq) % vv); Sset = set(S.tolist()); viol = 0; covered = []
    msize = min(kk, int(3*kk**(2/3)))
    for trial in range(20 if qq <= 256 else 4):
        M = rng.sample(S.tolist(), msize); Mset = set(M); Ma = np.array(M)
        ex = set((((Ma[:, None, None] + Ma[None, :, None] - Ma[None, None, :]) % vv).ravel()).tolist()) - Mset
        viol += len(ex & Sset); covered.append(len(ex))
    Cres[qq] = dict(known_marks=msize, violations=viol, mean_excluded=round(sum(covered)/len(covered)),
                    nonmarks=vv - kk)
    print(qq, B[qq], Cres[qq])
out['B_short_gap'] = B; out['C_indexed_exclusion'] = Cres

# ---- D. the workbench's q = 2048 certificate, checked from its raw histogram ----
cert = json.load(open(WB + 'q2048_certificate.json'))
hist = [int(x) for x in wb['hist']]
tot = sum(hist)
mu = [Fr(sum(hist[j]*comb(j, i) for j in range(len(hist))), tot) for i in range(16)]
moments_match = all(mu[i] == Fr(cert['moments'][i]) for i in range(16))
y = [Fr(x) for x in cert['full_support']['dual']]
feasible = all(sum(y[i]*comb(j, i) for i in range(len(y))) <= (1 if j == 0 else 0) for j in range(0, k + 1))
obj = sum(y[i]*mu[i] for i in range(len(y)))
true_p0 = Fr(hist[0], tot)
out['D_certificate'] = dict(total_matches=tot == int(cert['total']), empty_matches=hist[0] == int(cert['empty']),
                            moments_match=moments_match, dual_feasible_full_support=feasible,
                            objective_equals_stated=obj == Fr(cert['full_support']['bound']),
                            bound=str(obj), bound_float=float(obj), true_p0=float(true_p0),
                            bound_over_true=round(float(obj/true_p0), 4))
print(out['D_certificate'])
json.dump(out, open('builder_breaker_checks.json', 'w'), indent=1, default=str)
