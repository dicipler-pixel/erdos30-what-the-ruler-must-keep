# SCRIPT: excl.py
"""Independent machinery for cyclic planar difference sets + "pointwise exclusion" certificates.

Objects:
  * GF(2^{3m}) trace-zero Singer set D(q), q = 2^m, as an exponent set in Z/V, V = q^2+q+1.
  * exact planarity check (all k(k-1) ordered differences distinct mod V)
  * exact gap structure of any dial uD, anchored (through-address-0) gap
  * the exclusion counters
        R(x)  = #{(b,c,d) in D^3 : x = b+c-d}
        R*(x) = same, restricted to the "nontrivial" witnesses (b != d and c != x)
  * the addressing cost c(W) = min{|S| : S subset of D, W subset of S+S-S}
"""
from itertools import combinations

# ---------- GF(2^n) arithmetic, bit-packed ----------
def gf_mul(a, b, n, mod):
    r = 0
    for i in range(n):
        if (b >> i) & 1:
            r ^= a << i
    # reduce
    for i in range(2 * n - 2, n - 1, -1):
        if (r >> i) & 1:
            r ^= mod << (i - n)
    return r

def gf_pow(a, e, n, mod):
    r = 1
    while e:
        if e & 1:
            r = gf_mul(r, a, n, mod)
        a = gf_mul(a, a, n, mod)
        e >>= 1
    return r

def find_primitive(n, mod):
    """smallest field element that generates GF(2^n)^* (n<=6 for the python path)"""
    order = (1 << n) - 1
    f = set()
    o = order
    d = 2
    while d * d <= o:
        while o % d == 0:
            f.add(d); o //= d
        d += 1
    if o > 1: f.add(o)
    for a in range(2, 1 << n):
        if all(gf_pow(a, order // p, n, mod) != 1 for p in f):
            return a
    return None

def smallest_poly(n):
    """lexicographically smallest primitive polynomial of GF(2^n), trinomials first"""
    best = None
    cands = []
    for r in (1, 2, 3):
        for degs in combinations(range(1, n), r):
            mod = (1 << n) | 1
            for d in degs:
                mod |= 1 << d
            cands.append((r, degs, mod))
    cands.sort()
    for r, degs, mod in cands:
        # primitivity of x
        order = (1 << n) - 1
        f = set(); o = order; d = 2
        while d * d <= o:
            while o % d == 0:
                f.add(d); o //= d
            d += 1
        if o > 1: f.add(o)
        ok = gf_pow(2, order, n, mod) == 1 and all(gf_pow(2, order // p, n, mod) != 1 for p in f)
        if ok:
            return mod, degs
    raise RuntimeError("no trinomial primitive polynomial")

def singer_set(q):
    """D = {i mod V : Tr_{GF(2^{3m})/GF(2^m)}(alpha^i) = 0}, q = 2^m, V = q^2+q+1."""
    m = q.bit_length() - 1
    assert (1 << m) == q
    n = 3 * m
    V = q * q + q + 1
    mod, degs = smallest_poly(n)
    # a_j = alpha^j, b_j = alpha^{q j}, c_j = alpha^{q^2 j}; trace to GF(q) is a+b+c (3 terms)
    D = []
    a = b = c = 1
    # step: multiply by alpha = x, i.e. shift and reduce by mod
    def step(x):
        x <<= 1
        if x >> n:
            x ^= mod
        return x
    st = step
    stq = gf_pow(2, q, n, mod)          # alpha^q
    stz = gf_pow(2, q * q, n, mod)      # alpha^{q^2}
    for j in range(V):
        if a ^ b ^ c == 0:
            D.append(j)
        a = st(a)
        b = gf_mul(b, stq, n, mod)
        c = gf_mul(c, stz, n, mod)
    return D, V, (mod, degs)

def is_planar(D, V):
    seen = bytearray(V)
    for x in D:
        for y in D:
            if x != y:
                d = (x - y) % V
                if seen[d]:
                    return False
                seen[d] = 1
    return True

def gaps(A, V):
    a = sorted(A)
    k = len(a)
    return sorted(((a[i + 1] if i + 1 < k else a[0] + V) - a[i]) for i in range(k))

def maxgap(A, V):
    return max(gaps(A, V))

def anchored(A, V):
    """length of the cyclic gap of A that contains the address 0 (A must not contain 0)"""
    a = sorted(A)
    return a[0] + V - a[-1]

def dials(q):
    """one representative per class under u ~ +-2^j u (2D = D makes these the same dial)"""
    V = q * q + q + 1
    seen = bytearray(V)
    reps = []
    classes = []
    for u in range(1, V):
        if seen[u]:
            continue
        orb = []
        w = u
        while not seen[w]:
            seen[w] = 1
            orb.append(w)
            v2 = V - w
            if not seen[v2]:
                seen[v2] = 1
                orb.append(v2)
            w = 2 * w % V
        reps.append(u)
        classes.append(orb)
    return reps, classes

def R_counts(D, V):
    """exhaustive R and R* over all addresses x, by direct triple enumeration."""
    R = [0] * V
    Rs = [0] * V
    Dset = set(D)
    for b in D:
        for c in D:
            bc = b + c
            for d in D:
                x = (bc - d) % V
                R[x] += 1
                if c != d and x != b and x != c and x != d:
                    Rs[x] += 1
    return R, Rs

def R_counts_fast(D, V):
    """R via the convolution identity: R = (k-1) + k*[x in D]; computed by summing pair-sums."""
    k = len(D)
    Dset = set(D)
    R = [0] * V
    # sumcount[y] = #{(b,c) : b+c = y}
    S = {}
    for b in D:
        for c in D:
            y = (b + c) % V
            S[y] = S.get(y, 0) + 1
    for y, cnt in S.items():
        for d in D:
            R[(y - d) % V] += cnt
    return R

if __name__ == "__main__":
    print("# SCRIPT: excl.py -- Theorem A: exact exclusion census of a planar difference set")
    print("# R(x) = #{(b,c,d) in D^3 : x = b+c-d} = k + (k-1)[x in D]")
    print("# W(x) = #{... c != d, x not in {b,c,d}}  = k[x not in D]")
    for q in (2, 4, 8, 16):
        D, V, mod = singer_set(q)
        k = len(D); Dset = set(D)
        assert k == q + 1 and is_planar(D, V) and all(2 * x % V in Dset for x in D)
        R, Rs = R_counts(D, V)
        okR = all(R[x] == k + (k - 1) * (x in Dset) for x in range(V))
        okW = all(Rs[x] == (k if x not in Dset else 0) for x in range(V))
        print(f"q {q}  V {V}  k {k}  R identity {okR}  W identity {okW}  sum W = {sum(Rs)} = k(V-k) = {k*(V-k)}")
        assert okR and okW
    print("# all four orders agree")
