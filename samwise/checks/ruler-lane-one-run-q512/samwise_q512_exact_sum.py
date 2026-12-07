# SCRIPT: samwise_q512_exact_sum.py
"""Independent check of the ruler-lane q=512 claim at cap 829.

Claim (subject to the rank table below, including rank 14 <= 62 from the
L=62 exclusion, which this script does not rerun): the maximum sum of a
halving-closed 513-set in {1,...,829} is exactly 262571, attained by a
published inventory, and that sum is 86 short of the required
circumference 262657 = 512*513 + 1.

Method A: 0/1 integer program, scipy.optimize.milp + HiGHS, mip_rel_gap=0.
  Maximize the sum; then a second solve asks whether any feasible set
  has sum >= 262572 (must be infeasible). The witness from the first
  solve is re-checked in pure integer Python.

Method B: literal check of the published bitmask inventory from
  Erdos30_One_Run_and_Exact_512_Shortfall.py (the inventory is data;
  the optimality argument in that file is not used).

This is not their DP / loss-budget encoding.
"""
from __future__ import annotations
import json, sys
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from scipy.sparse import lil_matrix

M = 829
K = 513
RANK = (1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46, 48, 61, 62)
CLAIM_SUM = 262571
CIRCUMFERENCE = 512 * 513 + 1  # 262657
# Published inventory bitmask; bit i (0-based) means i+1 is in the set.
WITNESS_BITS = int(
    "0x1fffffffffff7fffffff7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7f7777777777777777"
    "77777777777777777777555555555555557fffff7fff7777777777777777755555555555"
    "555555500000007ff7f5555555540000000000007dc00000000006900001940927",
    16,
)


def decode_bits(bits: int) -> list[int]:
    return [i + 1 for i in range(M) if (bits >> i) & 1]


def literal_ok(S, *, k=K, cap=M, rank=RANK) -> bool:
    S = sorted(S)
    if len(S) != k or len(set(S)) != k:
        return False
    if not all(1 <= g <= cap for g in S):
        return False
    if any(g % 2 == 0 and (g // 2) not in set(S) for g in S):
        return False
    return all(S[j] <= t for j, t in enumerate(rank))


def milp_max(cap=M, k=K, rank=RANK, min_sum=None):
    """Maximize sum, or test feasibility of sum >= min_sum when given."""
    n = cap
    c = -np.arange(1, cap + 1, dtype=float)
    n_rank = len(rank)
    n_halve = cap // 2
    # rows: cardinality; optional sum lower bound; halving; rank counts
    extra = 1 if min_sum is not None else 0
    nrow = 1 + extra + n_halve + n_rank
    A = lil_matrix((nrow, n))
    lo, hi = [], []
    r = 0
    A[r, :] = 1
    lo.append(k)
    hi.append(k)
    r += 1
    if min_sum is not None:
        A[r, :] = np.arange(1, cap + 1)
        lo.append(min_sum)
        hi.append(np.inf)
        r += 1
        # feasibility only
        c = np.zeros(n)
    for g in range(2, cap + 1, 2):
        A[r, g - 1] = 1
        A[r, g // 2 - 1] = -1
        lo.append(-np.inf)
        hi.append(0)
        r += 1
    for j, T in enumerate(rank, start=1):
        for g in range(1, min(T, cap) + 1):
            A[r, g - 1] = 1
        lo.append(j)
        hi.append(np.inf)
        r += 1
    res = milp(
        c,
        constraints=LinearConstraint(A.tocsr()[:r], lo, hi),
        integrality=np.ones(n),
        bounds=Bounds(0, 1),
        options={"mip_rel_gap": 0, "presolve": True},
    )
    return res


def main():
    witness = decode_bits(WITNESS_BITS)
    w_sum = sum(witness)
    w_ok = literal_ok(witness)
    shortfall = CIRCUMFERENCE - CLAIM_SUM
    print("witness", json.dumps({
        "len": len(witness),
        "sum": w_sum,
        "max": max(witness) if witness else None,
        "literal_ok": w_ok,
        "first14": witness[:14],
        "rank": list(RANK),
        "matches_claim_sum": w_sum == CLAIM_SUM,
    }))

    res = milp_max()
    status = int(res.status)
    if status == 0:
        S = [g for g in range(1, M + 1) if res.x[g - 1] > 0.5]
        milp_sum = sum(S)
        assert literal_ok(S), S[:20]
        assert abs(milp_sum + res.fun) < 1e-6
    else:
        S, milp_sum = [], None
    print("milp_max", json.dumps({
        "status": status,
        "message": str(res.message),
        "sum": milp_sum,
        "equals_claim": milp_sum == CLAIM_SUM,
        "equals_witness": S == witness if status == 0 else False,
        "max": max(S) if S else None,
        "first14": S[:14] if S else None,
    }))

    res2 = milp_max(min_sum=CLAIM_SUM + 1)
    # scipy: 0 success, 1-2 infeasible / other
    print("milp_ge_262572", json.dumps({
        "status": int(res2.status),
        "message": str(res2.message),
        "infeasible": int(res2.status) != 0,
    }))

    print("circumference", json.dumps({
        "required": CIRCUMFERENCE,
        "formula": "512*513+1",
        "claim_sum": CLAIM_SUM,
        "shortfall": shortfall,
        "shortfall_ok": shortfall == 86 and CIRCUMFERENCE - w_sum == 86,
    }))

    ok = (
        w_ok
        and w_sum == CLAIM_SUM
        and status == 0
        and milp_sum == CLAIM_SUM
        and int(res2.status) != 0
        and shortfall == 86
        and CIRCUMFERENCE - w_sum == 86
    )
    print("VERDICT", "HOLD" if ok else "FAIL")
    # Not covered: the L=62 exclusion that supplies rank[14]=62.
    print("NOT_COVERED L=62 exclusion (rank-14 bound 62 is assumed, not rerun)")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
