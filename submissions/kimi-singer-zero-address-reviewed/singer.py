# SCRIPT: singer.py
"""Exact trace-zero Singer difference sets in GF(2^(3m)) and their unit dilates.

Conventions (all integers, no floats anywhere):
  q  = 2^m,  d = 3m,  v = q^2+q+1,  k = q+1.
  GF(2^d) = GF(2)[x]/(f), f primitive of degree d, so g=x has order 2^d-1.
  Address of the coset g^i * GF(q)^* is i mod v.
  D = { i mod v : Tr_{q^3/q}(g^i) = 0 },  Tr(y) = y + y^q + y^(q^2).
  Since Tr(c*y)=c*Tr(y) for c in GF(q), D is well defined mod v, |D| = q+1,
  and D is a planar perfect difference set (Singer).  Because q is a power of 2,
  squaring is the Frobenius and Tr(y^2)=Tr(y)^2=Tr(y), so 2D = D.
  The address 0 is the coset of 1 and Tr(1)=3=1 in char 2, so 0 is not in D.
"""
from sympy import factorint


def mul(a, b, f, d):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> d & 1:
            a ^= f
    return r


def sqr(a, f, d):
    return mul(a, a, f, d)


def powr(a, e, f, d):
    r, base = 1, a
    while e:
        if e & 1:
            r = mul(r, base, f, d)
        base = mul(base, base, f, d)
        e >>= 1
    return r


def is_primitive_root_of_x(f, d):
    """True iff x has multiplicative order exactly 2^d-1 in GF(2)[x]/(f)."""
    n = (1 << d) - 1
    if powr(2, n, f, d) != 1:
        return False
    for p in factorint(n):
        if powr(2, n // p, f, d) == 1:
            return False
    return True


def find_primitive(d, max_terms=3):
    """Smallest primitive polynomial of degree d with <= max_terms nonzero terms
    (leading term included), falling back to more terms."""
    for terms in range(3, max_terms + 2):
        # choose exponents of the non-leading nonzero terms
        from itertools import combinations
        for exps in combinations(range(d), terms - 1):
            f = (1 << d) | 1
            for e in exps:
                f |= 1 << e
            if is_primitive_root_of_x(f, d):
                return f
    raise RuntimeError("no primitive polynomial found")


def build_D(m):
    """Return (q, v, D) with D the sorted list of marked addresses mod v."""
    q, d = 1 << m, 3 * m
    v, k = q * q + q + 1, q + 1
    f = find_primitive(d)
    tw = powr(2, q, f, d)          # g^q
    tz = powr(2, q * q, f, d)      # g^(q^2)
    D = []
    a = b = c = 1
    for j in range(v):
        if a ^ b ^ c == 0:
            D.append(j)
        a = mul(a, 2, f, d)        # *= g
        b = mul(b, tw, f, d)       # *= g^q
        c = mul(c, tz, f, d)       # *= g^(q^2)
    assert len(D) == k, (len(D), k)
    return q, v, D, f


def check_planar(D, v):
    """Every nonzero residue occurs exactly once as a directed difference."""
    k = len(D)
    seen = bytearray(v)
    for x in D:
        for y in D:
            if x != y:
                t = (x - y) % v
                if seen[t]:
                    return False, t
                seen[t] = 1
    assert k * (k - 1) == v - 1
    return all(seen[1:]), None


def gaps(marks, v):
    """Cyclic gaps of a sorted mark list: list of (start, gapposition_end, length).
    Returns gaps as (start, end, length) with end = (start+length) mod v a mark."""
    k = len(marks)
    out = []
    for i in range(k):
        s = marks[i]
        e = marks[(i + 1) % k]
        L = (e - s) % v
        if L == 0:
            L = v
        out.append((s, e, L))
    return out


def gap_through(glist, x, v):
    """The gap whose *interior* contains address x, or None if x is a mark.
    Interiors are open integer intervals (works for x=None too)."""
    for (s, e, L) in glist:
        if L == v:
            continue
        # interior addresses: s+1, ..., s+L-1  (mod v)
        t = (x - s) % v
        if 0 < t < L:
            return (s, e, L)
    return None


def orbit_plusminus2(u, v):
    """The orbit of u under multiplication by -1 and by 2 in Z_v^*."""
    o = set()
    x = u
    while x not in o:
        o.add(x)
        x = (2 * x) % v
        o.add(x)
        x = (v - x) % v
    return frozenset(o)


def dial_classes(v):
    """Representatives of the orbits of Z_v^* under <2, -1>."""
    units = [u for u in range(1, v) if _gcd(u, v) == 1]
    seen, reps = set(), []
    for u in units:
        if u in seen:
            continue
        o = orbit_plusminus2(u, v)
        seen |= o
        reps.append(u)
    return reps


def _gcd(a, b):
    while b:
        a, b = b, a % b
    return a


if __name__ == "__main__":
    import sys
    for m in range(2, 8):
        q, v, D, f = build_D(m)
        ok, bad = check_planar(D, v)
        print(f"m={m} q={q} v={v} |D|={len(D)} primitive_f={f:#x} planar={ok} D[:8]={D[:8]}")
