# SCRIPT: pr43_indep.py -- Samwise independent check of PR #43 (own Singer sets, own counts)
import itertools, random, sys
from sympy import factorint, isprime
from pathlib import Path
random.seed(43)

def gf_setup(p, n):
    # find primitive poly of degree n over GF(p) by brute force; elements = tuples of coeffs (low->high)
    N = p**n - 1; fac = list(factorint(N))
    def mulmod(a, b, poly):
        r = [0]*(2*n-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: r[i+j] = (r[i+j] + x*y) % p
        for i in range(2*n-2, n-1, -1):
            c = r[i]
            if c:
                for j in range(n+1):
                    r[i-n+j] = (r[i-n+j] - c*poly[j]) % p
        return tuple(r[:n])
    def powmod(a, e, poly):
        res = tuple([1]+[0]*(n-1)); base = a
        while e:
            if e & 1: res = mulmod(res, base, poly)
            base = mulmod(base, base, poly); e >>= 1
        return res
    one = tuple([1]+[0]*(n-1)); x = tuple([0,1]+[0]*(n-2))
    for coeffs in itertools.product(range(p), repeat=n):
        if coeffs[0] == 0: continue
        poly = list(coeffs)+[1]
        if powmod(x, N, poly) != one: continue
        if all(powmod(x, N//f, poly) != one for f in fac):
            return poly, mulmod
    raise SystemExit('no primitive poly')

def singer(q):
    f = factorint(q); (p, m), = f.items()
    n = 3*m; poly, mulmod = gf_setup(p, n)
    v = q*q+q+1; N = p**n-1
    # elements of subfield GF(q) are g^(j*N/(q-1)); D = { i mod v : g^i in span_GF(q){1,g} } via lines:
    # use trace-free characterisation: points of PG(2,q) = g^i mod GF(q)^*, i in [0,v); a line = 2-dim GF(q)-subspace.
    # Take the subspace U = { y : coefficient-free test } built explicitly as span{1,g} over GF(q).
    sub = set(); cur = tuple([1]+[0]*(n-1)); powers = []
    g = tuple([0,1]+[0]*(n-2))
    logt = {}
    for i in range(N):
        logt[cur] = i; cur = mulmod(cur, g, poly)
    F = [None] + [ (lambda j: j) ]  # placeholder
    step = N//(q-1)
    sub_logs = [0] + [ (j*step) for j in range(q-1) ]  # logs of nonzero GF(q) elements
    gq = sorted(set(sub_logs[1:]))
    def elem(l): 
        # inverse log
        return inv[l]
    inv = {l:e for e,l in logt.items()}
    def add(a,b): return tuple((x+y)%p for x,y in zip(a,b))
    zero = tuple([0]*n)
    span = set()
    GFq = [zero] + [inv[l] for l in gq]
    for a in GFq:
        for b in GFq:
            e = add(a, mulmod(b, g, poly))
            if e != zero: span.add(logt[e] % v)
    D = sorted(span)
    assert len(D) == q+1, (q, len(D))
    return v, D

def planar(v, D):
    diffs = [(a-b) % v for a in D for b in D if a != b]
    return len(set(diffs)) == len(diffs) == v-1

def ssms(S, v):
    return {(b+c-d) % v for b in S for c in S for d in S}

out = []
# 1. Singer sets and the counting identities
for q in [2,3,4,5,7,8,9,11,13,16]:
    v, D = singer(q)
    assert planar(v, D)
    checked = 0; worst = 0
    k = len(D)
    sizes = range(1, k+1) if q <= 5 else range(1, 7)
    for s in sizes:
        combos = itertools.combinations(D, s)
        if q > 5:
            combos = [tuple(random.sample(D, s)) for _ in range(3000)]
        for S in combos:
            T = ssms(S, v)
            assert len(T) <= s*(s*s-s+2)//2, (q, S)
            assert T & set(D) == set(S), (q, S)
            assert len(T - set(D)) <= s*s*(s-1)//2
            worst = max(worst, len(T) - s*(s*s-s+2)//2)
            checked += 1
    out.append(f'q={q} v={v} k={k}: planar OK; {checked} subsets: |S+S-S|<=s(s^2-s+2)/2 and (S+S-S)∩D=S all hold; max slack used {worst} (0 = tight somewhere)')

# 2. floors
def fl(L, f, lo=1): return next(s for s in range(lo, 10**4) if f(s) >= L)
for L in (61, 90, 184):
    out.append(f'|W|={L}: min s with s^2(s-1)/2>=|W| (i.e. s^2(s-1)>=2|W|) = {fl(L, lambda s: s*s*(s-1)//2)}; '
               f'as printed min{{s>=3: s^2(s-1)>=|W|}} = {fl(L, lambda s: s*s*(s-1), 3)}; old s^2(s+1)/2 = {fl(L, lambda s: s*s*(s+1)//2)}')

# 3. counterexample to "any provider of a nonempty window has s>=3"
v, D = 7, [0,1,3]
assert planar(v, D)
W = {2}; S = [0,1]
cov = {(b+c-d) % v for b in S for c in S for d in S if c != d and (b+c-d) % v not in (b,c,d)}
out.append(f'q=2 D={{0,1,3}} mod 7, window = strict interior of gap 1->3 = {{2}}: S={{0,1}} covers {sorted(cov & W)} with side conditions; c(W)=2 < 3; s=2 gives s^2(s-1)={4}, not 0')

# 4. the packaged data and witnesses, own reading
base = Path(sys.argv[1])
wit = {16:[23,37,46,74,91,92,117,155,182,234], 32:[1,2,4,8,16,55,64,110,349,698,703,755,793],
       64:[432,2604,2468,2506,371,2508,2647,627,2679,2406,2682,617,2707,651,742,2833,2774,775,2394],
       '32b':[1,2,16,55,64,299,349,678,698,703,755,793,991]}
for key, S in wit.items():
    q = 32 if key == '32b' else key
    t = list(map(int, (base/f'data/data_q{q}.txt').read_text().split()))
    v, k, L, g, st = t[:5]; D = t[5:5+k]; W = t[5+k:]
    assert planar(v, D) and len(D) == q+1 and set(S) <= set(D) and len(set(S)) == len(S)
    gaps = sorted(((D[(i+1)%k]-D[i]) % v, D[i]) for i in range(k))
    assert gaps[-1][0] == g and gaps[-2][0] < g  # unique longest gap
    assert W == [(gaps[-1][1]+j) % v for j in range(1, g)]
    cov = ssms(S, v) & set(W)
    out.append(f'q={key}: v={v}, longest gap {g} (unique), |W|={len(W)}, witness {len(S)} marks covers {len(cov)}/{len(W)}')
    assert cov == set(W)
print('\n'.join(out))
