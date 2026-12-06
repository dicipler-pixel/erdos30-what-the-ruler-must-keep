# Coordinator review — k=129 (order q=128)

The member's full report is `README.md`. This folder is an independently reviewed packaging of its accepted result, not a fresh claim about a planar difference set.

## Accepted exact statements

For the finite rank-relaxed halving inventory at `k=129`, `V=16513`, the first target-feasible cap is **210**. The exact integer maximum is **16538** there. `209` has exact LP optimum and integer optimum **16426 < 16513**. The uniform exact rational certificate for every `129 <= M <= 209` is in `lpvalues.json`, with independent option-by-option verification in `verify_dual.py` and the coordinator's additional checker `review/check_witnesses.py`.

The decisive checks performed are:

* `replay.sh`: exact simplex primal feasibility, exact dual signs/inequalities and primal=dual; raw literal integer inventories; full branch-and-bound and both boundary checks at each cap; all negative controls.
* Comparison with the inherited unranked dyadic inventory: cap **205**, maximum **16549**, is a distinct necessary-cap computation and is not rank-admissible. Earlier halving at `q=128` gives **205**, not the ranked inventory threshold.
* Inherited published all-planar order-128 maximum minimum gap: **464**. This is an inherited control, not re-derived here and not contradicted by inventory maxima.
* `c*=(192 sqrt(5246)-12320)/991 = 1.600828418762903...`; `210/128 = 1.640625` exceeds it, but this does **not** establish a new leading constant. No COT/diameter comparison is made: those quantities are not this finite inventory threshold.

The actual 210 positive witness is explicit in `review/witness_210.txt` and in `receipts/bnb_max.out`: 129 distinct positive integers at most 210, closed under halving, satisfying all 20 rank rows, with sum 16538. The LP optimum at 210 is 49621/3 and its vertex is fractional, so that LP point is **not** the integer witness. The separate B&B witness is what supplies feasibility. At 209 the exact LP vertex is integral and therefore settles both the LP and integer optimum.

The separate integer maxima are 15854 (203), 15938 (204), 16047 (205), 16166 (206), 16277 (207), 16302 (208), 16426 (209), 16538 (210), 16652 (211), 16736 (212). They are not labels for exact planar floors. Exact integer B&B proves every branch node using the substituted remaining rank demand, not the full target—this was checked against the different erroneous fixed-rank accounting found in one auxiliary draft, which is not shipped here.

## Independent and secondary checks

**Provenance:** the judge run, complementary DP and comparison reports named in this section are **recorded from another run, not in this repository**. They are comparison and review notes, not additional self-contained certificates. The independently reviewable evidence delivered here is the source code, raw witnesses, exact rational certificates, replay scripts and committed receipts in this folder. `REVIEW.md` is the Open Math lane's own internal review, not the independent readiness record.

The judge ran the member replay on this VM (exact LP and B&B), compared every reported value, and accepted the report after reading the primal/dual verifier, the B&B source and its threshold conventions. The complementary exact DP (`smxbubwt1/m1`) gives the same values; its receipt was also byte-identical on replay. The smaller comparison package (`smxbubwt1/m4`) gives valid but non-tight upper bounds, not incorrectly advertised exact LP optima. The initial m3 witness/210 cap argument was accepted only after repair of an unrelated M=208 branch-accounting error in its auxiliary B&B.

`review/check_witnesses.py` is separately written by the coordinator. It re-parses the exact rational certificates from delivered JSON, rebuilds option data directly, and checks every 209/210 dual option inequality plus the literal integral inventory properties. It never invokes an LP solver.

No floating-point output is accepted as an exact lower bound: it only proposes a starting basis, after which all certificate components are tested using `Fraction` arithmetic. The older `rank_dp.cpp` mixed-radix code is not included: at `R=20`, its base product is 51090942171709440000, larger than 2^64.

## Replay and excluded files

* `replay.sh` (several minutes on this shared 4-core VM), reproducing the full `receipts/replay_full.log`;
* `validate_small.sh`, reproducing `receipts/bnb_small_validation.out`;
* `python3 review/check_witnesses.py`, which is fast and solver-independent.

The wrapper runs the supplied replay in `_build/` so the delivered sources and receipts remain unchanged. `lp_float.py`, `exact_lp_v0.py.bak`, `_scratch`, and the verbose exploratory `certificates.json` are not packaged: they are not required for the exact result. This decision was made before the packaging step, not after using them as proof.
