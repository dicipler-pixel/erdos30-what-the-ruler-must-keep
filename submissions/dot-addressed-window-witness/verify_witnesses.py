# SCRIPT: verify_witnesses.py
"""Check every exclusion address independently, with no graph or Fourier code."""
import hashlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parent
receipt = json.loads((root / "receipt.json").read_text())
witnesses = Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(witnesses).hexdigest() == receipt["certificate"]["sha256"]

v = 262657
r = 3196
start = 261264
q = 512
poly = 0x8000027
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
def square_steps(a, steps):
    for _ in range(steps):
        a = mul(a, a)
    return a
# Independently obtain g^q and g^(q²) by repeated squaring.
step_q = square_steps(2, 9)
step_qq = square_steps(step_q, 9)
def row(c):
    return [[mul(c, j << shift) for j in range(256)] for shift in (0, 8, 16, 24)]
tables = [row(c) for c in [2, step_q, step_qq]]
def step(table, a):
    return table[0][a & 255] ^ table[1][(a >> 8) & 255] ^ table[2][(a >> 16) & 255] ^ table[3][a >> 24]
x = y = z = 1
base = []
T0, T1, T2 = tables
for i in range(v):
    if not (x ^ y ^ z):
        base.append(i)
    x, y, z = step(T0, x), step(T1, y), step(T2, z)
assert len(base) == q + 1
D = {(515 * i) % v for i in base}
E = {(1229 * i) % v for i in base}
# Check that known marks are genuinely in the input wheel.
M = set(receipt["certificate"]["marks"])
assert len(M) == 97 and M <= D
p = bytearray(v)
for a in D:
    for b in D:
        if a != b:
            d = (a-b) % v
            assert not p[d]
            p[d] = 1
assert sum(p) == v - 1

rows = [tuple(map(int, line.split())) for line in witnesses.decode().splitlines()]
assert [x for x, *_ in rows] == [(start+i) % v for i in range(r)]
for x, a, b, c in rows:
    assert x not in M and a in M and b in M and c in M
    assert a != x and b != c
    assert (x-a) % v == (b-c) % v
# Negative control: none of the occupied addresses in the matched window can
# be certified by applying the same three-mark exclusion to the full wheel.
e = set(E)
occupied = sorted(a for a in E if (a-261662) % v < r)
assert len(occupied) == 13
for x in occupied:
    for a in e:
        if x != a:
            assert sum((c+x-a) % v in e for c in e) == 1

print("PASS: 97 input marks, 262656 directed differences, 3196 pointwise certificates, 13 occupied controls")

