#!/usr/bin/env python3
# SCRIPT: VERIFY_THEOREMD
# INDEPENDENT RE-VERIFICATION of Theorem D (BUILD_TRUE_R1.md 3.4), lane d10 / swarm smx5pk3zn m9.
#
# Statement checked (indexed form, exactly as in the ledger):
#   A = {a_0 < a_1 < ... < a_{k-1}} finite subset of Z, u >= 1,
#   T = {t in Z : a_0-u+1 <= t <= a_{k-1}},  a_t = #{x in A : t <= x <= t+u-1}.
#   For r >= 2:   sum_{t in T} C(a_t, r) = sum_{0<=i<j<k, a_j-a_i<u} (u-(a_j-a_i)) * C(j-i-1, r-2)
#   For r = 1:    sum_{t in T} a_t = k*u.
# Pair form (the form formalised in Lean, TheoremD.lean), same value:
#       sum_{t in T} C(a_t, r) = sum_{i,j in A, i<j, j-i<u} (u-(j-i)) * C(#(A cap (i,j)), r-2).
#
# Exact integer arithmetic. Three independent implementations of the left side:
#   counts_naive  - direct rewrite of the definition (small sets only)
#   lhs_sweep     - a_t is constant between breakpoints {a_i+1, a_i-u+1}: O(k log k)
#   lhs_r2_closed - sum_t C(a_t,2) = u*N(u) - S(u), N(u)=#pairs lag<u, S(u)=sum of those lags
import sys, random, bisect
from math import comb

RECORD = "record_witnesses.txt"
if not __debug__:
    raise RuntimeError("enable the arithmetic assertions")

def load_records(path):
    out = []
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        head, marks = line.split(":")
        k, L = head.split()
        A = [int(x) for x in marks.split()]
        assert len(A) == int(k) and A == sorted(A) and A[0] == 0 and A[-1] == int(L)
        out.append(A)
    return out

CT = [[comb(a, r) for r in range(9)] for a in range(600)]
def C(a, r):
    return CT[a][r] if a < 600 else comb(a, r)

def counts_naive(A, u):
    return [sum(1 for x in A if t <= x <= t + u - 1) for t in range(A[0] - u + 1, A[-1] + 1)]

def lhs_sweep(A, u, r):
    """sum over t in [a0-u+1, a_{k-1}] of C(a_t, r); a_t is constant between the
    breakpoints t = a_i+1 (a_i leaves) and t = a_i-u+1 (a_i enters)."""
    lo, hi = A[0] - u + 1, A[-1]
    if hi < lo:
        return 0
    pts = {lo, hi + 1}
    for x in A:
        for p in (x + 1, x - u + 1):
            if lo < p <= hi:
                pts.add(p)
    pts = sorted(pts)
    tot = 0
    for idx in range(len(pts) - 1):
        t0, t1 = pts[idx], pts[idx + 1] - 1
        if t1 < t0:
            continue
        v = bisect.bisect_right(A, t0 + u - 1) - bisect.bisect_left(A, t0)
        tot += (t1 - t0 + 1) * C(v, r)
    return tot

def lhs_r2_closed(A, u):
    """sum_t C(a_t,2) = sum over pairs with lag<u of (u-lag) = u*N(u) - S(u)."""
    pref = [0]
    for x in A:
        pref.append(pref[-1] + x)
    N = S = 0
    for i in range(len(A) - 1):
        J = bisect.bisect_right(A, A[i] + u - 1, i + 1)   # A[j]-A[i] < u  <=>  A[j] <= A[i]+u-1
        N += J - i - 1
        S += (pref[J] - pref[i + 1]) - A[i] * (J - i - 1)
    return u * N - S

def rhs_indexed(A, u, r):
    k = len(A); tot = 0
    for i in range(k):
        ai = A[i]
        for j in range(i + 1, k):
            d = A[j] - ai
            if d >= u:
                break
            tot += (u - d) * C(j - i - 1, r - 2)
    return tot

def rhs_pair(A, u, r):
    """same sum with the inner count taken from bisect instead of a scan"""
    tot = 0
    k = len(A)
    for a in range(k):
        i = A[a]
        for b in range(a + 1, k):
            j = A[b]
            d = j - i
            if d >= u:
                break
            inner = bisect.bisect_left(A, j) - bisect.bisect_right(A, i)
            tot += (u - d) * C(inner, r - 2)
    return tot

def greedy_sidon(k, N, rng):
    """one randomised greedy pass; returns the set it reached (may be shorter than k)"""
    chosen, diffs = [], set()
    cand = list(range(N)); rng.shuffle(cand)
    for x in cand:
        new = {abs(x - y) for y in chosen}
        if 0 in new or len(new) != len(chosen) or (new & diffs):
            continue
        chosen.append(x); diffs |= new
        if len(chosen) == k:
            break
    return sorted(chosen)

def random_sidon(k, N, rng, tries=400):
    """restart the randomised greedy pass until it reaches k marks"""
    best = []
    for _ in range(tries):
        S = greedy_sidon(k, N, rng)
        if len(S) == k:
            return S
        if len(S) > len(best):
            best = S
    return best   # the largest Sidon set this randomised greedy search reached

def main():
    rng = random.Random(20261130)
    small, big = [], []
    for A in load_records(RECORD):
        (small if A[-1] <= 400 else big).append(A)
    extra_small = [("homometric R", [0, 2, 7, 18, 22, 31]),
                   # (a random Sidon attempt that stalls returns None; dropped below)
                   ("homometric S", [0, 2, 15, 20, 24, 31]),
                   ("homometric R shifted by 100", [100 + x for x in [0, 2, 7, 18, 22, 31]]),
                   ("random Sidon k=8", random_sidon(8, 60, rng)),
                   ("random Sidon k=12", random_sidon(12, 140, rng)),
                   ("random Sidon k=20", random_sidon(20, 400, rng)),
                   ("random arbitrary k=6", sorted(rng.sample(range(40), 6))),
                   ("random arbitrary k=15", sorted(rng.sample(range(200), 15))),
                   ("singleton", [7]), ("two points", [3, 9]),
                   ("interval 0..11", list(range(12))),
                   ("arithmetic step 7", list(range(0, 60, 7)))]
    extra_small = [e for e in extra_small if e[1] is not None]

    ok = [0]; bad = [0]; fails = []
    def rec(name, u, r, L, R1, R2=None):
        if L == R1 and (R2 is None or L == R2):
            ok[0] += 1
        else:
            bad[0] += 1
            fails.append((name, u, r, L, R1, R2))

    # (1) exhaustive: every u, every r, on the small sets, all three lhs implementations
    n_exh = 0
    for name, A in [(("record k=%d L=%d" % (len(A), A[-1])), A) for A in small] + extra_small:
        diam = A[-1] - A[0]
        for u in range(1, diam + 3):
            naive = counts_naive(A, u)
            for r in range(1, 7):
                L = sum(C(v, r) for v in naive)
                assert L == lhs_sweep(A, u, r), (name, u, r, "sweep disagrees with naive")
                if r == 1:
                    rec(name, u, r, L, len(A) * u)
                elif r == 2:
                    rec(name, u, r, L, rhs_indexed(A, u, r), rhs_pair(A, u, r))
                    assert L == lhs_r2_closed(A, u), (name, u, "closed form disagrees")
                else:
                    rec(name, u, r, L, rhs_indexed(A, u, r), rhs_pair(A, u, r))
                n_exh += 1

    # (2) sampled on the large rulers: small u, plus r=1,2 through the fast formulas on many u
    n_samp = 0
    for A in big[::10]:
        name = "record k=%d L=%d" % (len(A), A[-1])
        for u in [1, 2, 3, 5, 10, 20, 50, 100]:
            if u > A[-1] + 2:
                continue
            for r in range(1, 7):
                L = lhs_sweep(A, u, r)
                if r == 1:
                    rec(name, u, r, L, len(A) * u)
                else:
                    if r == 2:
                        assert L == lhs_r2_closed(A, u), (name, u, "closed form disagrees")
                    rec(name, u, r, L, rhs_indexed(A, u, r))
                n_samp += 1
        for _ in range(15):
            u = rng.randint(1, A[-1] + 2)
            L2 = lhs_sweep(A, u, 2)
            assert L2 == lhs_r2_closed(A, u), (name, u, "closed form disagrees")
            rec(name, u, 2, L2, rhs_indexed(A, u, 2))
            n_samp += 1
        for _ in range(15):
            u = rng.randint(1, A[-1] + 2)
            rec(name, u, 1, lhs_sweep(A, u, 1), len(A) * u)
            n_samp += 1

    print("exhaustive cases: %d   sampled cases: %d   total: %d" % (n_exh, n_samp, ok[0] + bad[0]))
    print("PASS: %d   FAIL: %d" % (ok[0], bad[0]))
    for f in fails[:20]:
        print("FAIL", f)

    print("\n-- readings quoted in BUILD_TRUE_R1.md 3.3/3.4 --")
    R = [0, 2, 7, 18, 22, 31]; S = [0, 2, 15, 20, 24, 31]
    print("sum_t C(a_t,3), u=2..31, R:", [lhs_sweep(R, u, 3) for u in range(2, 32)])
    print("sum_t C(a_t,3), u=2..31, S:", [lhs_sweep(S, u, 3) for u in range(2, 32)])
    print("sum a_t^2 at u=12: R =", sum(a * a for a in counts_naive(R, 12)),
          " S =", sum(a * a for a in counts_naive(S, 12)))
    print("sum_t C(a_t,2) at u=12: R =", lhs_sweep(R, 12, 2), " S =", lhs_sweep(S, 12, 2))
    print("u in 2..31 where sum_t C(a_t,3) separates R,S:",
          sum(1 for u in range(2, 32) if lhs_sweep(R, u, 3) != lhs_sweep(S, u, 3)))
    print("u in 2..31 where sum_t C(a_t,2) separates R,S:",
          sum(1 for u in range(2, 32) if lhs_sweep(R, u, 2) != lhs_sweep(S, u, 2)))

    if bad[0] or ok[0] != 22812:
        raise SystemExit("wrong case count or arithmetic failure")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        RECORD = sys.argv[1]
    main()
