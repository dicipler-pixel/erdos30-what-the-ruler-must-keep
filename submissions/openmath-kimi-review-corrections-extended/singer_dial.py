#!/usr/bin/env python3
# SCRIPT: singer_dial.py -- finite Singer trace sets and cyclic interval primitives.
"""Independent from-definitions audit of the Singer/dial GAP layer.

Written from the primary text only (kimi-singer-zero-address-reviewed/README.md
sections 1,3,5): q = 2^m, d = 3m, v = q^2+q+1, k = q+1,
    D = { i mod v : Tr_{GF(2^d)/GF(q)}(g^i) = 0 },  g primitive, Tr(y)=y+y^q+y^{q^2},
dial = u*D for a unit u in Z_v^*, and the gap statistics G, L0, Goff.

Nothing is imported from the submitted code.  Every decisive quantity is an
exact integer / Fraction.

Checks performed
  C1  |D| = k, planarity (all v-1 directed differences distinct), 0 not in D, 2D = D
  C2  for every dial and its through-0 gap: A, B odd, L0 = A+B,
      (#odd interior addresses) == L0/2 - 1   (the correction)
      (#odd interior addresses) != L0/2       (the source's printed count)
  C3  for every dial, every gap: no representation of the interior with |y| < v is
      halving closed when |I| >= 2 (repair of Lemma 1(4)); and |I| = 1 is closed
      exactly for the odd representative; |I| = 0 is closed vacuously.
  C4  gap-length-1 and gap-length-2 counts per dial (the "small gap census").
  C5  exact sums: sum L0, sum_g g^2, sum_g g(g-1) over the whole dial family, so
      that the three means (length biased, strict interior over all addresses,
      strict interior over nonmarks) are exact rationals.
"""
import sys
from fractions import Fraction
from math import gcd

# ---------------------------------------------------------------- field GF(2^d)
def make_field(d):
    """Return (mul, powgen) for GF(2)[x]/(f), f primitive of degree d."""
    n = 1 << d
    order = n - 1

    def polymul(a, b, f):
        r = 0
        while b:
            if b & 1:
                r ^= a
            b >>= 1
            a <<= 1
            if a & n:
                a ^= f
        return r

    def order_of_x(f):
        """multiplicative order of x modulo f (f irreducible assumed)."""
        o = order
        # order divides 2^d-1; test prime factors
        p = 2
        fac = []
        t = o
        while p * p <= t:
            if t % p == 0:
                fac.append(p)
                while t % p == 0:
                    t //= p
            p += 1
        if t > 1:
            fac.append(t)
        for pr in fac:
            if polymul_pow(2, o // pr, f) == 1:
                return None
        return polymul_pow(2, o, f) == 1 and o

    def polymul_pow(a, e, f):
        r = 1
        while e:
            if e & 1:
                r = polymul(r, a, f)
            a = polymul(a, a, f)
            e >>= 1
        return r

    f = None
    for cand in range(n | 1, n * 2, 2):        # odd (constant term 1) monic degree d
        if cand.bit_length() != d + 1:
            continue
        if order_of_x(cand) == order:
            f = cand
            break
    assert f is not None, "no primitive polynomial"
    mul = lambda a, b: polymul(a, b, f)
    g = 2                                       # x
    return mul, (lambda e: polymul_pow(g, e, f))


def singer_set(m):
    d = 3 * m
    q = 1 << m
    v = q * q + q + 1
    mul, gpow = make_field(d)
    # frobenius powers y -> y^q, y -> y^(q^2) by repeated squaring
    def fq(y):
        r = y
        for _ in range(m):
            r = mul(r, r)
        return r
    D = []
    for i in range(v):
        y = gpow(i)
        if mul(y, 1) ^ mul(fq(y), 1) ^ mul(fq(fq(y)), 1) == 0:
            D.append(i)
    return q, v, D


# ---------------------------------------------------------------- gap toolkit
def dial_gaps(marks, v):
    """marks sorted; return list of (start, length) cyclically."""
    k = len(marks)
    out = []
    for i in range(k):
        s = marks[i]
        e = marks[i + 1] if i + 1 < k else marks[0] + v
        out.append((s, e - s))
    return out


def interior_interval(s, g, v):
    """The interior as an explicit tuple of integers with |y| < v.

    Returns (ys, wrapped) where ys is the consecutive integer run.
    wrapped=True means 0 (i.e. v) is inside, and ys is shifted to be centred on 0.
    """
    if s + g > v:                       # through the address 0
        return tuple(range(s + 1 - v, s + g - v)), True
    return tuple(range(s + 1, s + g)), False


def halving_closed(ys, v):
    """closed under integer halving of even elements, inside the same run."""
    S = set(ys)
    for y in ys:
        if y % 2 == 0 and (y // 2) not in S:
            return False
    return True


def gap_stats(marks, v):
    gaps = dial_gaps(marks, v)
    k = len(gaps)
    L0 = None
    A = B = None
    oddcnt = None
    g1 = g2 = 0
    sq = 0
    strict = 0
    closed_big = []      # gaps with |I| >= 2 and some representation halving closed
    closed_one = []
    for (s, g) in gaps:
        sq += g * g
        strict += g * (g - 1)
        if g == 1:
            g1 += 1
        if g == 2:
            g2 += 1
        ys, wrapped = interior_interval(s, g, v)
        if len(ys) >= 2:
            if halving_closed(ys, v):
                closed_big.append((s, g, ys))
            # the other representation of the same residues
            ys2 = tuple(y - v for y in ys) if not wrapped else tuple(y + v for y in ys)
            if all(abs(y) < v for y in ys2) and halving_closed(ys2, v):
                closed_big.append((s, g, ys2))
        elif len(ys) == 1:
            y = ys[0]
            if y % 2 == 1:
                closed_one.append((s, g, 'odd point', halving_closed(ys, v)))
            else:
                closed_one.append((s, g, 'even point', halving_closed(ys, v)))
        if wrapped:
            L0 = g
            A = (s + g) - v          # least positive mark  (next mark)
            B = v - s                # magnitude of least negative mark
            assert A >= 1 and B >= 1
            oddcnt = sum(1 for y in ys if y % 2 != 0)
    assert L0 is not None, "no gap through 0"
    return dict(gaps=gaps, L0=L0, A=A, B=B, odd=oddcnt, g1=g1, g2=g2,
                sq=sq, strict=strict, closed_big=closed_big, closed_one=closed_one)


def check_planar(D, v):
    seen = set()
    k = len(D)
    for x in D:
        for y in D:
            if x != y:
                d = (x - y) % v
                if d in seen:
                    return False
                seen.add(d)
    return len(seen) == v - 1 == k * (k - 1)


def run(m, verbose=True):
    q, v, D = singer_set(m)
    k = q + 1
    assert len(D) == k, (len(D), k)
    assert 0 not in D
    assert set((2 * x) % v for x in D) == set(D), "2D != D"
    assert check_planar(D, v), "not planar"
    units = [u for u in range(1, v) if gcd(u, v) == 1]
    tot_L0 = 0
    tot_sq = 0
    tot_strict = 0
    G = 0
    L0max = 0
    Goff = 0
    nG = 0
    nL0eqG = 0
    bad_C2 = []
    bad_C3 = []
    one_odd = one_even = zero = 0
    bad_small = []
    per_dial = {}
    for u in units:
        marks = sorted((u * x) % v for x in D)
        st = gap_stats(marks, v)
        A, B, odd, L0 = st['A'], st['B'], st['odd'], st['L0']
        # C2
        assert A % 2 == 1 and B % 2 == 1, (u, A, B)
        assert L0 == A + B
        if odd != L0 // 2 - 1:
            bad_C2.append((u, L0, odd))
        assert odd != L0 // 2, (u, L0, odd)
        # C3
        if st['closed_big']:
            bad_C3.append((u, st['closed_big']))
        for (s, g, kind, cl) in st['closed_one']:
            if kind == 'odd point':
                assert cl, (u, s, g)
                one_odd += 1
            else:
                assert not cl, (u, s, g, 'even singleton should not be closed')
                one_even += 1
        zero += sum(1 for (s, g) in st['gaps'] if g == 1)
        # C4
        if st['g1'] != 1 or st['g2'] > 1:
            bad_small.append((u, st['g1'], st['g2']))
        tot_L0 += L0
        tot_sq += st['sq']
        tot_strict += st['strict']
        gmax = max(g for (s, g) in st['gaps'])
        gOff = max([g for (s, g) in st['gaps'] if s + g <= v] or [0])
        G = max(G, gmax)
        L0max = max(L0max, L0)
        Goff = max(Goff, gOff)
        if gmax == G:
            nG += 1                      # provisional, fixed after loop
        if L0 == gmax:
            nL0eqG += 1
        key = (tuple(sorted(st['gaps'], key=lambda t: t[1])),)
        per_dial[u] = (st['L0'], st['sq'])
    n = len(units)
    nG = sum(1 for u in units if max(g for (s, g) in
             dial_gaps(sorted((u * x) % v for x in D), v)) == G)
    meanL0 = Fraction(tot_L0, n)
    meanSq = Fraction(tot_sq, v * n)
    meanStrictAll = Fraction(tot_strict, v * n)
    meanStrictNon = Fraction(tot_strict, (v - k) * n)
    res = dict(m=m, q=q, v=v, k=k, units=n, G=G, L0max=L0max, Goff=Goff,
               nG=nG, nL0eqG=nL0eqG,
               meanL0=meanL0, meanSq=meanSq,
               ratio=meanL0 / meanSq,
               meanStrictAll=meanStrictAll, meanStrictNon=meanStrictNon,
               bad_C2=bad_C2, bad_C3=bad_C3, bad_small=bad_small,
               one_odd=one_odd, one_even=one_even, zero=zero)
    if verbose:
        print(f"q={q} v={v} k={k} units={n} G*={G} L0*={L0max} Goff*={Goff} "
              f"#G=G*:{nG} #L0=Gdial:{nL0eqG}")
        print(f"  meanL0={meanL0} meanAddressGap=sum(g^2)/v={meanSq} "
              f"ratio={float(meanL0/meanSq):.6f}")
        print(f"  strict-interior all addresses = {meanStrictAll}, "
              f"nonmark-conditioned = {meanStrictNon}")
        print(f"  C2 violations (odd != L0/2-1): {bad_C2[:3]} count={len(bad_C2)}")
        print(f"  C3 violations (|I|>=2 closed, 0 not inside): {bad_C3[:3]} count={len(bad_C3)}")
        print(f"  singleton interiors: odd-point={one_odd} even-point={one_even}; "
              f"empty interiors={zero}")
        print(f"  dials with (#gap1,#gap2) != (1,<=1): {bad_small[:3]} count={len(bad_small)}")
    return res


if __name__ == '__main__':
    for m in [int(a) for a in sys.argv[1:]] or [2, 3, 4]:
        run(m)
