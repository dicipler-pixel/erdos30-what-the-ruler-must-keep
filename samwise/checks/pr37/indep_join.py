"""samwise independent check for PR #37: J(k,M) by two methods not used in the PR.

J(k,M) = max sum of k distinct positive integers <= M, halving-closed
(g even and in set => g/2 in set), with sorted g_j <= T_j for every row j whose
T_j <= M; T_j = A_j (j<=11, labelled) else 1 + C(j,2).

Method A: exact 0/1 integer program (scipy milp / HiGHS, mip_rel_gap=0),
          witness then re-checked literally in pure integer Python.
Method B: top-down memoised recursion over odd roots in DESCENDING order,
          state = (root index, count, sorted-position vector capped), no
          feasibility prunes, no witness bits.  (PR uses ascending roots + prunes.)
"""
import sys, functools
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

A = {1:1,2:2,3:4,4:7,5:10,6:14,7:19,8:22,9:29,10:38,11:46}

def rows(M, mode):
    out = []
    for j in range(1, M + 2):
        T = 1 + j*(j-1)//2
        if mode in ("labelled11", "labelled12") and j <= 11: T = A[j]
        if mode == "labelled12" and j == 12: T = 48
        if T <= M: out.append((j, T))
    return out

def literal_ok(S, k, M, mode):
    S = sorted(S)
    if len(S) != k or len(set(S)) != k or not all(1 <= g <= M for g in S): return False
    if any(g % 2 == 0 and g//2 not in S for g in S): return False
    return all(sum(1 for g in S if g <= T) >= j for j, T in rows(M, mode))

def milp_J(k, M, mode):
    n = M  # x_g for g=1..M at index g-1
    c = -np.arange(1, M+1, dtype=float)
    R = rows(M, mode)
    nrow = 1 + M//2 + len(R)
    Amat = lil_matrix((nrow, n)); lo = []; hi = []
    r = 0
    Amat[r, :] = 1; lo.append(k); hi.append(k); r += 1
    for g in range(2, M+1, 2):   # x_g - x_{g/2} <= 0
        Amat[r, g-1] = 1; Amat[r, g//2-1] = -1; lo.append(-np.inf); hi.append(0); r += 1
    for j, T in R:
        for g in range(1, T+1): Amat[r, g-1] = 1
        lo.append(j); hi.append(np.inf); r += 1
    res = milp(c, constraints=LinearConstraint(Amat.tocsr()[:r], lo, hi),
               integrality=np.ones(n), bounds=Bounds(0, 1),
               options={"mip_rel_gap": 0, "presolve": True})
    if res.status == 2: return None, None
    assert res.status == 0, res.message
    S = [g for g in range(1, M+1) if res.x[g-1] > 0.5]
    assert literal_ok(S, k, M, mode), S
    val = sum(S)
    assert abs(val + res.fun) < 1e-6
    return val, S

def dp_J(k, M, mode):
    R = rows(M, mode)
    roots = list(range(M if M % 2 else M-1, 0, -2))   # descending odd roots
    chains = []
    for u in roots:
        ch = []; x = u
        while x <= M: ch.append(x); x *= 2
        chains.append(ch)
    NEG = -10**9
    sys.setrecursionlimit(10000)
    @functools.lru_cache(maxsize=None)
    def best(i, cnt, have):
        if i == len(chains):
            return 0 if cnt == k and all(have[t] >= j for t, (j, T) in enumerate(R)) else NEG
        b = NEG; ch = chains[i]
        for s in range(0, len(ch)+1):
            if cnt + s > k: break
            pre = ch[:s]
            nh = tuple(min(j, have[t] + sum(1 for g in pre if g <= T)) for t, (j, T) in enumerate(R))
            v = best(i+1, cnt+s, nh)
            if v > NEG: b = max(b, v + sum(pre))
        return b
    v = best(0, 0, tuple(0 for _ in R))
    return None if v <= NEG else v

if __name__ == "__main__":
    cases = [(5,"labelled11",7),(5,"labelled11",8),(9,"labelled11",14),(9,"labelled11",15),
             (5,"generic",7),(5,"generic",8),(9,"generic",14),(9,"generic",15),
             (17,"generic",27),(17,"generic",28),(17,"labelled11",27),(17,"labelled11",28),(17,"labelled11",29),
             (33,"generic",53),(33,"generic",54),(33,"labelled11",53),(33,"labelled11",54),(33,"labelled11",55),
             (33,"labelled12",54),(33,"labelled12",55),
             (65,"generic",106),(65,"generic",107),(65,"labelled11",105),(65,"labelled11",106),(65,"labelled11",107),
             (65,"labelled12",106),(65,"labelled12",107)]
    dpmax = int(sys.argv[1]) if len(sys.argv) > 1 else 33
    for k, mode, M in cases:
        a, S = milp_J(k, M, mode)
        b = dp_J(k, M, mode) if k <= dpmax else "skip"
        v = k*(k-1)+1
        print(f"k={k} mode={mode} M={M} milp={a} dp={b} target={v} feasible={a is not None and a>=v} witness={S}", flush=True)
        if b != "skip": assert a == b
    # overflow case: R at (129,210) labelled11 and (R+1)! vs 2^64
    import math
    R = len(rows(210, "labelled11"))
    print(f"(129,210) labelled11 rows R={R}; (R+1)!={math.factorial(R+1)} > 2^64={2**64}: {math.factorial(R+1) > 2**64}")
