# SCRIPT: check_dot_q512_table.py
"""Independent recount of the table in submissions/dot-addressed-window-witness/README.md.

Rebuilds the q=512 planar Singer wheel (modulus 262657, trace-zero field GF(2^27) with
polynomial 0x8000027, generator 2), dilates by 515 and 1229, and recomputes: perfect
difference-set property, largest cyclic gap, number of empty window starts for r=3196,
and the number of marks inside the window of length 3196 starting at 261264 / 261662.
Expected: 515 -> gap 3612, 416 empty starts, 0 marks at 261264;
          1229 -> gap 2229, 0 empty starts, 13 marks at 261662.
Run: python3 check_dot_q512_table.py   (about 1 second)
"""
import sys
q, v, poly, r = 512, 262657, 0x8000027, 3196

def mul(a, b):
    t = 0
    while a:
        if a & 1:
            t ^= b
        a >>= 1
        b <<= 1
        if b >> 27:
            b ^= poly
    return t

def sq(a, n):
    for _ in range(n):
        a = mul(a, a)
    return a

gq = sq(2, 9); gqq = sq(gq, 9)
# trace-zero condition x^1 + x^q + x^(q^2) = 0 for g^i; step by multiplying by g each time
x = y = z = 1
base = []
for i in range(v):
    if not (x ^ y ^ z):
        base.append(i)
    x, y, z = mul(x, 2), mul(y, gq), mul(z, gqq)
assert len(base) == q + 1, len(base)

def check(unit):
    D = sorted((unit * i) % v for i in base)
    seen = bytearray(v)
    for a in D:
        for b in D:
            if a != b:
                d = (a - b) % v
                assert not seen[d], "repeated difference"
                seen[d] = 1
    assert sum(seen) == v - 1, "not a perfect difference set"
    gaps = [(D[(i + 1) % len(D)] - D[i]) % v for i in range(len(D))]
    return D, max(gaps), sum(max(0, g - r) for g in gaps)

def marks_in(D, start):
    return sum(1 for a in D if (a - start) % v < r)

ok = True
for unit, start, exp in [(515, 261264, (3612, 416, 0)), (1229, 261662, (2229, 0, 13))]:
    D, mg, empt = check(unit)
    got = (mg, empt, marks_in(D, start))
    print(unit, "largest gap / empty starts / marks at", start, "=", got, "expected", exp, "OK" if got == exp else "MISMATCH")
    ok &= got == exp
sys.exit(0 if ok else 1)
