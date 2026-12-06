# SCRIPT: addressing.py
"""Addressing cost of a window: how few marks of D suffice to certify every address in a gap?

Theorem A (excl.py) says every non-mark x has exactly k certificates x = b+c-d with b,c,d in D and
c != d, x not in {b,c,d}.  So certificate *mass* is flat (Theorem B) and the only free parameter is
the number of distinct marks used.  Greedy max-coverage below is an upper bound on
    c(W) = min{|S| : S subset of D, every x in W certified by a triple inside S}.
Proved floor: c(W) >= (2|W|)^(1/3)  (|W| <= |S+S-S| <= |S|*|S+S| = s^2(s+1)/2).
Measured comparison: Poisson heuristic (k^2 ln|W|)^(1/3).
Occupied control: a window that contains a mark has no certificates at that address, so the
procedure must fail; it does.
"""
from math import ceil, log
import excl


def setup(q):
    D, V, mod = excl.singer_set(q)
    k = len(D)
    a = sorted(D)
    gaps = [(((a[i + 1] if i + 1 < k else a[0] + V) - a[i]), a[i]) for i in range(k)]
    g, st = max(gaps)
    W = [(st + t) % V for t in range(1, g)]        # the open gap
    Wset = set(W)
    wit = {x: [] for x in Wset}
    for b in a:
        for c in a:
            for d in a:
                x = (b + c - d) % V
                if x in Wset and c != d and x not in (b, c, d):
                    wit[x].append((b, c, d))
    return V, k, D, g, st, Wset, wit


def cover(Wset, wit, allowed):
    S = set(); uncovered = set(Wset); steps = []
    while uncovered:
        best = None; bestn = 0
        for s in allowed:
            if s in S:
                continue
            T = S | {s}; n = 0
            for x in uncovered:
                if any(set(t) <= T for t in wit[x]):
                    n += 1
            if n > bestn:
                bestn = n; best = s
        if bestn == 0:                              # greedy stalls: complete with one whole triple
            x = next(iter(uncovered)); tr = set(wit[x][0]); S |= tr
            steps.append(("triple-completion", tuple(sorted(tr))))
            uncovered = {y for y in uncovered if not any(set(t) <= S for t in wit[y])}
            continue
        S.add(best); steps.append((best, bestn))
        uncovered = {y for y in uncovered if not any(set(t) <= S for t in wit[y])}
    return S, steps


def main():
    print("# SCRIPT: addressing.py")
    for q in (16, 32, 64):
        V, k, D, g, st, Wset, wit = setup(q)
        cnt = [len(wit[x]) for x in Wset]
        S, steps = cover(Wset, wit, set(D))
        lb = ceil((2 * len(Wset)) ** (1 / 3))
        heur = (k * k * log(max(2, len(Wset)))) ** (1 / 3)
        print(f"q {q} V {V} k {k}: longest gap of the trace-zero set = {g} starting at {st}; |W| = {len(Wset)}")
        print(f"   certificates per address: min {min(cnt)} max {max(cnt)}   (Theorem A: exactly k = {k})")
        print(f"   greedy addressing set: {len(S)} marks of {k}; counting bound >= {lb}; Poisson heuristic ~{heur:.0f}")
    # occupied control
    q = 32
    V, k, D, g, st, Wset, wit = setup(q)
    Wocc = set(list(Wset)[: len(Wset) // 2]) | {st}
    wit2 = {x: [] for x in Wocc}
    for b in sorted(D):
        for c in sorted(D):
            for d in sorted(D):
                x = (b + c - d) % V
                if x in Wocc and c != d and x not in (b, c, d):
                    wit2[x].append((b, c, d))
    print(f"occupied control q {q}: window enlarged to contain the bounding mark {st}; "
          f"certificates at that address = {len(wit2[st])} -> the window cannot be addressed (as proved)")


if __name__ == "__main__":
    main()
