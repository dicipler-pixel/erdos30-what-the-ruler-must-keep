#!/usr/bin/env python3
# SCRIPT: samwise_pr41_indep.py -- Samwise's independent recount for PR #41 (imports nothing from the repo)
import math, sys
from math import gcd, comb, ceil
from fractions import Fraction

# --- GF(2^n) with an irreducible polynomial found by brute force; Singer set via the
# --- "points of PG(2,q) on a line" construction: D = {i mod v : Tr_{q^3/q}(g^i) = 0},
# --- with g found by testing order, independent of their make_field/primitive search.
def gf2_mul(a, b, poly, n):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1
        a <<= 1
        if a >> n: a ^= poly
    return r

def is_irreducible(poly, n):
    # Rabin-style: x^(2^n) == x mod poly and gcd checks via brute (n<=21 small enough for trial division)
    # trial division by all polys of degree 1..n//2
    def pmod(a, b):
        db = b.bit_length()-1
        while a and a.bit_length()-1 >= db:
            a ^= b << (a.bit_length()-1-db)
        return a
    for d in range(1, n//2+1):
        for b in range(1 << d, 1 << (d+1)):
            if pmod(poly, b) == 0: return False
    return True

def singer(m):
    q = 1 << m; n = 3*m; v = q*q+q+1; N = (1 << n)-1
    # largest irreducible poly (different choice from typical smallest search)
    for poly in range((1 << (n+1))-1, 1 << n, -2):
        if is_irreducible(poly, n): break
    pf = [p for p in range(2, N+1) if N % p == 0 and all(p % r for r in range(2, int(p**.5)+1))]
    def pw(a, e):
        r = 1
        while e:
            if e & 1: r = gf2_mul(r, a, poly, n)
            a = gf2_mul(a, a, poly, n); e >>= 1
        return r
    for g in range(N, 1, -1):
        if all(pw(g, N//p) != 1 for p in pf): break
    # trace to GF(q): x + x^q + x^{q^2}; zero test
    D = set(); x = 1
    for i in range(N):
        t = x ^ pw(x, q) ^ pw(x, q*q)
        if t == 0: D.add(i % v)
        x = gf2_mul(x, g, poly, n)
    D = sorted(D)
    assert len(D) == q+1, (m, len(D))
    diffs = sorted((a-b) % v for a in D for b in D if a != b)
    assert diffs == list(range(1, v))
    return q, v, D

def gaps(S, v):
    S = sorted(S)
    return [((S[(i+1) % len(S)]-S[i]) % v or v, S[i]) for i in range(len(S))]  # (length, start)

out = []
def P(s): print(s); out.append(s)

sets = {m: singer(m) for m in range(2, 8)}
# make doubling-invariant translate: find b with 2(D+b) = D+b, i.e. translate by c where 2D = D + c' ...
def doubling_translate(q, v, D):
    for b in range(v):
        E = {(d+b) % v for d in D}
        if {(2*e) % v for e in E} == E: return sorted(E)
    raise SystemExit("no doubling-invariant translate")

# 1. Singer orbit minima of max gap over all unit dilates
for m in range(2, 8):
    q, v, D = sets[m]
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    mins = min(max(L for L, _ in gaps([(u*d) % v for d in D], v)) for u in units)
    maxs = max(max(L for L, _ in gaps([(u*d) % v for d in D], v)) for u in units)
    P(f"orbit q={q} v={v} units={len(units)} min_u maxgap={mins} max_u maxgap={maxs}")

# 2. address census on the doubling-invariant translate (unique such translate, 0 not in it)
for m in range(2, 7):
    q, v, D = sets[m]
    E = doubling_translate(q, v, D)
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    best = [0]*v; recs = []
    Gstar = 0; Goff = 0
    for u in units:
        S = sorted((u*e) % v for e in E)
        for L, s in gaps(S, v):
            interior = [(s+t) % v for t in range(1, L)]
            recs.append((u, L, frozenset(interior)))
            Gstar = max(Gstar, L)
            if 0 not in interior: Goff = max(Goff, L)
    # full family support
    full = set(); 
    for u, L, I in recs:
        if L == Gstar: full |= I
    # sign-reduced family: representative = smallest u in each <2,-1> orbit
    seen = set(); reps = []
    for u in units:
        if u in seen: continue
        reps.append(u); orb = {u}; fr = [u]
        while fr:
            z = fr.pop()
            for w in ((2*z) % v, (-z) % v):
                if w not in orb: orb.add(w); fr.append(w)
        seen |= orb
    reps = set(reps)
    red = set()
    for u, L, I in recs:
        if L == Gstar and u in reps: red |= I
    # number of distinct record interiors
    nint = len({I for u, L, I in recs if L == Gstar})
    nz = max(L for u, L, I in recs if any(a != 0 for a in I))
    P(f"address q={q} 0inE={0 in E} G*={Gstar} Gstar_nonzero={nz} Goff*={Goff} full={len(full)} reduced={len(red)} record_interiors={nint} reps={len(reps)} full_formula={2*(Gstar-1)-len(set.intersection(*[set(I) for u,L,I in recs if L==Gstar]))}")

# 3. full-run lemma: for every unit dilate of q=4..32 and every T: proper case holds, full case fails exactly when T>C(k+1,2)
for m in range(2, 6):
    q, v, D = sets[m]; k = q+1
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    proper_viol = 0; full_fail = set(); words = set()
    for u in units:
        g = [L for L, _ in gaps([(u*d) % v for d in D], v)]
        mg = max(g)
        for T in range(1, v):
            short = [x <= T for x in g]
            if all(short):
                if T > comb(k+1, 2): full_fail.add(T)
                continue
            # maximal runs, cyclic, starting after a long gap
            i0 = short.index(False); runs = []; c = 0
            for t in range(1, k+1):
                if short[(i0+t) % k]: c += 1
                else:
                    if c: runs.append(c)
                    c = 0
            if T > sum(comb(r+1, 2) for r in runs): proper_viol += 1
    lo, hi = (min(full_fail), max(full_fail)) if full_fail else (None, None)
    P(f"fullrun q={q} C(k+1,2)={comb(k+1,2)} proper-run violations over all dilates={proper_viol} full-cycle failing T: {lo}..{hi} count={len(full_fail)}")

# 4. caps and q=25 B(M) panel
Lam = [1, 3, 6, 9, 13, 18, 21, 28, 37, 45, 47]   # from a594fe1 receipt.out h1..h11 POS lines
A = [1] + [x+1 for x in Lam[:10]]
P(f"A_j from Lam: {A}; all A_j<=1+C(j,2): {all(a <= 1+comb(j,2) for j,a in enumerate(A,1))}; A_5={A[4]} vs 1+C(5,2)={1+comb(5,2)}")
q = 25; k = 26; v = q*q+q+1
def B(caps, M): return Fraction(v - sum(caps(j) for j in range(1, M+1)) + comb(k-M, 2), k-M)
gen = lambda j: 1+comb(j, 2)
act = lambda j: A[j-1] if j <= 11 else gen(j)
for name, c in (("generic", gen), ("actual", act)):
    vals = [(math.ceil(B(c, M)), M) for M in range(1, k)]
    mx = max(x for x, _ in vals)
    P(f"q=25 {name}: max ceil B = {mx} at M={[M for x,M in vals if x==mx]}; B(6)={B(c,6)}")
# monotonicity in A_j (numeric check)
P(f"B decreasing in A_j: {all(B(lambda j: act(j)+(1 if j==i else 0), M) < B(act, M) for M in range(1,k) for i in range(1,M+1))}")

# 5. ratio range (floats, then exact integer recheck)
s = lambda L: min(h for h, l in enumerate(Lam, 1) if l >= L)
bad = [L for L in range(1, 48) if not (1.41 <= s(L)/math.sqrt(L) <= 1.72)]
P(f"ratio outside [1.41,1.72] for L<=47: {bad}; min={min(s(L)/math.sqrt(L) for L in range(1,48)):.4f} max={max(s(L)/math.sqrt(L) for L in range(1,48)):.4f}")
