# SCRIPT: referee_ground_truth
"""Independent re-execution: rebuild the q=512 Singer set, verify planarity,
pin the gap-count conventions, re-derive the breaker pair + arcs."""
import json, math
import numpy as np

POL = 0xa000209   # x^27 + x^25 + x^9 + x^3 + 1
DEG = 27
Q, V = 512, 262657
assert Q*Q + Q + 1 == V
R_TARGET = math.ceil(V/513 * math.log(513))
assert R_TARGET == 3196

def mul2(a):
    a <<= 1
    return (a ^ POL) if (a >> DEG) & 1 else a

def mul(a, b):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1
        a = mul2(a)
    return r

def xpw(e):
    r, base = 1, 2
    while e:
        if e & 1: r = mul(r, base)
        base = mul(base, base); e >>= 1
    return r

X9, X18 = xpw(1 << 9), xpw(1 << 18)

def frob_table(basis):
    """basis[b] = image of the basis element x^(2^b) under the Frobenius; padded to 32."""
    basis = list(basis) + [0]*(32 - len(basis))
    tabs = []
    for j in range(4):
        t = [0]*256
        for val in range(1, 256):
            low = val & (-val); b = low.bit_length()-1
            t[val] = t[val ^ low] ^ basis[8*j+b]
        tabs.append(t)
    def f(x):
        return tabs[0][x & 255] ^ tabs[1][(x >> 8) & 255] ^ tabs[2][(x >> 16) & 255] ^ tabs[3][(x >> 24) & 255]
    return f

# polynomial basis: bit b <-> x^b; Frobenius maps x^b -> x^(b*2^k) (reduced mod p)
basis9  = [xpw(b << 9)  for b in range(32)]
basis18 = [xpw(b << 18) for b in range(32)]
f1, f2 = frob_table(basis9), frob_table(basis18)
assert f1(2) == X9 and f2(2) == X18

N = 2**DEG - 1
assert N == 7*73*V
prim = all(xpw(N//p) != 1 for p in (7, 73, V))
print("primitivity of x (ord = 2^27-1):", prim, flush=True)

D = []
xi = 1
for i in range(V):
    if xi ^ f1(xi) ^ f2(xi) == 0:
        D.append(i)
    xi = mul2(xi)
K = len(D)
print("k = |D| =", K, "expected", Q+1, flush=True)
assert K == Q+1

Da = np.array(D, dtype=np.int64)
diffs = (Da[:, None] - Da[None, :]) % V
cnt = np.bincount(diffs.ravel(), minlength=V)
planar = bool((cnt[1:] == 1).all()) and int(cnt[0]) == K
print("planarity: lambda(0) =", int(cnt[0]), " all nonzero exactly once:", bool((cnt[1:] == 1).all()), flush=True)
assert planar
Ds = set(D)
print("2D == D:", all((2*x) % V in Ds for x in D), flush=True)

assert (1 << 27) == 511*V + 1          # 2^27 = 1 mod v, and 2^9=512 != 1, so ord_v(2)=27
us = np.arange(1, V, dtype=np.int64)
canon = us.copy(); cur = us.copy()
for _ in range(26):
    cur = (cur * 2) % V
    canon = np.minimum(canon, cur)
reps = np.unique(canon)
print("classes:", len(reps), "expected 9728", flush=True)
assert len(reps) == 9728

r = R_TARGET
N0raw = np.zeros(len(reps), dtype=np.int64)
N0p1  = np.zeros(len(reps), dtype=np.int64)
MAXG  = np.zeros(len(reps), dtype=np.int64)
rep_list = reps.tolist()
for idx, u in enumerate(rep_list):
    marks = np.sort((Da * u) % V)
    g = np.diff(marks); g = np.append(g, V - marks[-1] + marks[0])
    N0raw[idx] = np.maximum(g - r, 0).sum()
    N0p1[idx]  = np.maximum(g - r + 1, 0).sum()
    MAXG[idx]  = g.max()
rep_pos = {u: i for i, u in enumerate(rep_list)}

def class_of(u):
    best = cur = u
    for _ in range(26):
        cur = (cur * 2) % V
        best = min(best, cur)
    return best

named = {u: class_of(u) for u in (28291, 9899, 10963, 21523, 5935, 23781)}
print("\n--- named classes ---")
for u, cu in named.items():
    print(f"u={u:6d} canon={cu:6d} N0raw={N0raw[rep_pos[cu]]:6d} N0+1={N0p1[rep_pos[cu]]:6d} maxgap={MAXG[rep_pos[cu]]:6d}")

n0_raw_zero = int((N0raw == 0).sum()); n0_p1_zero = int((N0p1 == 0).sum())
raw416 = [rep_list[i] for i in range(len(reps)) if N0raw[i] == 416]
p1_416 = [rep_list[i] for i in range(len(reps)) if N0p1[i] == 416]
raw414 = [rep_list[i] for i in range(len(reps)) if N0raw[i] == 414]
print(f"\n#N0raw=0: {n0_raw_zero} (m2: 3434)   #N0+1=0: {n0_p1_zero} (m1: 3428)")
print("raw-416 classes:", raw416, " (m2: exactly {9899, 10963})")
print("+1-conv-416 classes:", p1_416, " (m1's list)")
print("raw-414 classes:", raw414, " (m5's list)")

def norm_marks(u):
    marks = np.sort((Da * class_of(u)) % V)
    ms = set(marks.tolist())
    anchors = [x for x in marks.tolist() if ((x + 1) % V) in ms]
    assert len(anchors) == 1, anchors
    a = anchors[0]
    return set((int(m) - a) % V for m in marks.tolist())

def arc(uA, uB):
    A, B = norm_marks(uA), norm_marks(uB)
    aR = next(t for t in range(1, V) if ((t in A) != (t in B)))
    aL = next(t for t in range(1, V) if (((-t) % V in A) != ((-t) % V in B)))
    return aR, aL

print()
for (ua, ub) in ((28291, 9899), (28291, 10963), (5935, 9899), (5935, 10963), (28291, 21523)):
    aR, aL = arc(ua, ub)
    print(f"arc({ua},{ub}): agree on [-{aL-1}, {aR-1}], first differ at -{aL} and +{aR}")

out = dict(k=K, planar=planar, primitive=bool(prim), n_classes=len(reps),
           N0raw_zero=n0_raw_zero, N0p1_zero=n0_p1_zero,
           raw416=raw416, p1_416=p1_416, raw414=raw414,
           named={str(u): dict(canon=cu, N0raw=int(N0raw[rep_pos[cu]]), N0p1=int(N0p1[rep_pos[cu]]),
                               maxgap=int(MAXG[rep_pos[cu]])) for u, cu in named.items()})
json.dump(out, open("ground_truth.json", "w"), indent=1)
np.save("D.npy", Da)
np.save("reps.npy", np.array(rep_list, dtype=np.int64))
print("\nsaved ground_truth.json")
