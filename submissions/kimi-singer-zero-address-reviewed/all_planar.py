# SCRIPT: all_planar.py
"""Does the largest gap pass through the centre address, for EVERY planar difference set?

Scope.  For even q, Hall's multiplier theorem gives 2D = D + b for a planar
difference set D in Z_v, v = q^2+q+1; translating by the centre c = (2-1)^{-1} b
makes the set doubling-invariant: 2E = E with E = D - c.  Translation preserves
all cyclic gap lengths, so the question below is translation invariant; only the
*address* 0 (the centre) depends on the normalisation, and it is canonical.

We enumerate every doubling-invariant planar difference set at q = 16, 32, 64 by
choosing unions of doubling cycles of the right total size, and for each one
record the largest gap, whether a largest gap contains address 0, and the
through-0 gap.  No Singer assumption is made and no sampling.
"""
import sys
from itertools import combinations


def cycles(v):
    """The orbits of x -> 2x on Z_v."""
    seen = [False] * v
    out = []
    for x in range(v):
        if seen[x]:
            continue
        o = []
        y = x
        while not seen[y]:
            seen[y] = True
            o.append(y)
            y = (2 * y) % v
        out.append(o)
    return out


def is_planar(marks, v):
    k = len(marks)
    seen = bytearray(v)
    for x in marks:
        for y in marks:
            if x != y:
                t = (x - y) % v
                if seen[t]:
                    return False
                seen[t] = 1
    return k * (k - 1) == v - 1


def gaps_of(marks, v):
    m = sorted(marks)
    k = len(m)
    return [(m[i], (m[(i + 1) % k] - m[i]) % v or v) for i in range(k)]


def enumerate_sets(q):
    v, k = q * q + q + 1, q + 1
    cyc = cycles(v)
    lens = [len(c) for c in cyc]
    found = []
    # depth-first over cycles, prune by remaining size
    cyc_sorted = sorted(range(len(cyc)), key=lambda i: -lens[i])

    def rec(i, chosen, size):
        if size == k:
            if is_planar([x for c in chosen for x in cyc[c]], v):
                found.append(tuple(sorted(x for c in chosen for x in cyc[c])))
            return
        if i == len(cyc_sorted):
            return
        # bound: remaining total
        c = cyc_sorted[i]
        if size + lens[c] <= k:
            chosen.append(c)
            rec(i + 1, chosen, size + lens[c])
            chosen.pop()
        rec(i + 1, chosen, size)

    rec(0, [], 0)
    return v, k, found, lens


if __name__ == "__main__":
    for q in [int(a) for a in sys.argv[1:]] or [16, 32]:
        v, k, found, lens = enumerate_sets(q)
        from collections import Counter
        print(f"# q={q} v={v} k={k} cycle lengths {Counter(lens)} centered planar sets: {len(found)}")
        stats = []
        for S in found:
            g = gaps_of(S, v)
            G = max(L for _, L in g)
            thru0 = [L for s, L in g if s + L > v]
            L0 = thru0[0] if thru0 else 0
            stats.append((G, L0, G == L0, sum(1 for _, L in g if L == G)))
        n_zero_wins = sum(1 for s in stats if s[2])
        print(f"#   largest gap through centre: {n_zero_wins}/{len(stats)}")
        print(f"#   G values: {sorted(Counter(s[0] for s in stats).items())}")
        print(f"#   through-0 gap values: {sorted(Counter(s[1] for s in stats).items())}")
        bad = [s for s in stats if not s[2]]
        print(f"#   counterexamples (G, L0): {bad[:12]}")
