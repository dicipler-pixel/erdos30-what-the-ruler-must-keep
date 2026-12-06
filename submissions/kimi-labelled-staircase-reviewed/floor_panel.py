# SCRIPT: floor_panel.py
"""Port of the finite two-scale envelope of
archive/private-dev-2026-12-06/addenda/atlas-labelled-integer-floor-dot/replay.js
(commit e263484 baseline) with an upgraded labelled staircase.

priorCaps: the published "prior" (unlabelled two-scale) envelope.
labelled:  the same envelope with the componentwise caps
           g_j <= min{L : s(L) = j}   (s = least number of short gaps)
           injected for every staircase level that is *proved*.
floor:     G >= (v - sum_{i<=j} cap_i + C(k-j,2)) / (k-j), maximised over j.
"""
from math import isqrt, floor
C2 = lambda a: a*(a-1)//2

def hbound(L):
    n = (1+isqrt(1+8*L))//2
    for t in range(1, min(n, 2*isqrt(isqrt(L))+4)):
        m = (isqrt(1+4*L*t*(t+1))-1)//2
        n = min(n, max(t, (m+t*(t+1)//2)//t))
    return n-1

def twice(t,H,K):
    if t <= H: return t*(t+1)
    if t <= K: return 2*H*t - H*(H-1)
    d = K-H
    return (t+1)*K - d*(d+1)

def priorCaps(M):
    A = [0]*(M+2); j = 1
    for L in range(1, 2+C2(M)):
        if j > M: break
        H = hbound(L); K = min(2*H, max(H, hbound(2*L)))
        while j <= M:
            s = j-1; f = min(s, K)
            if s and (s*twice(f,H,K) >= 2*L*f or twice(s,H,K) >= 2*L): break
            A[j] = L; j += 1
    for i in range(1, M+1):
        A[i] = min(A[i] if A[i] else 10**9, 1+C2(i))
    return A

def staircase_levels():        # s(L) for L=1..47, exhaustive (this work)
    lev = {1:1,2:2,3:2,4:3,5:3,6:3,7:4,8:4,9:4,10:5,11:5,12:5,13:5,
           14:6,15:6,16:6,17:6,18:6,19:7,20:7,21:7,22:8,23:8,24:8,25:8,
           26:8,27:8,28:8,29:9,30:9,31:9,32:9,33:9,34:9,35:9,36:9,37:9,
           38:10,39:10,40:10,41:10,42:10,43:10,44:10,45:10,46:11,47:11}
    return lev

def labelledCaps(A, lev, maxlevel):
    B = A[:]
    for L in range(1, 48):
        s = lev[L]
        if s > maxlevel: continue
        for j in range(1, s+1):
            B[j] = min(B[j], L)
    return B

def bound(q, C, M):
    v = q*q+q+1; k = q+1; s = 0; best = 0; arg = 0
    for j in range(1, min(M, k-1)+1):
        s += C[j]; b = k-j
        f = (v - s + C2(b) + b - 1)//b
        if f >= best: best, arg = f, j
    return best, arg

def primepowers(Q):
    out = set()
    for p in range(2, Q+1):
        if all(p % d for d in range(2, isqrt(p)+1)):
            q = p
            while q <= Q: out.add(q); q *= p
    return sorted(out)

if __name__ == "__main__":
    Q = 32768
    M = 3*isqrt(Q)+10
    A = priorCaps(M); lev = staircase_levels()
    B8  = labelledCaps(A, lev, 8)     # published: 8 proved levels
    B11 = labelledCaps(A, lev, 11)    # this work: 11 proved levels
    rows = []
    for q in primepowers(Q):
        p = bound(q, A, M); b8 = bound(q, B8, M); b11 = bound(q, B11, M)
        if p[0] < b8[0] or p[0] < b11[0]:
            rows.append((q, p, b8, b11))
    gains8  = [r for r in rows if r[1][0] < r[2][0]]
    gains11 = [r for r in rows if r[1][0] < r[3][0]]
    newg    = [r for r in rows if r[2][0] < r[3][0]]
    print("prefix caps (prior)   :", A[1:12])
    print("prefix caps (8 levels):", B8[1:12])
    print("prefix caps (11 levels):", B11[1:12])
    print("prime powers tested:", len(primepowers(Q)))
    print("gains with 8 levels (published):", len(gains8))
    print("  ", [(g[0], g[1][0], g[2][0]) for g in gains8])
    print("gains with 11 levels (this work):", len(gains11))
    print("  ", [(g[0], g[1][0], g[2][0], g[3][0]) for g in gains11][:60])
    print("strictly new gains from levels 9-11:", len(newg))
    for g in newg: print(f"   q={g[0]:6d} prior={g[1][0]:7d} 8lvl={g[2][0]:7d} 11lvl={g[3][0]:7d} (arg j={g[3][1]})")
