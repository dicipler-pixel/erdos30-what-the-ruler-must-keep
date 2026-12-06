# Exact small rank + halving inventory DP (reviewed package)

This package computes the **exact maximum total size of a relaxed gap inventory** for three small orders. It does not construct a planar difference set, prove the exact global planar floor, or establish a new asymptotic constant.

## Definition and result

For integers `k` and cap `M`, choose `k` distinct positive integers at most `M`, closed when an even member is replaced by its half. For every `j` with `T_j = 1 + C(j,2) <= M`, require at least `j` chosen integers at most `T_j`. This is precisely the planar rank condition `g_(j) <= T_j`, restricted to the thresholds visible below the cap.

The program computes the maximum sum `M_rank(k,M)` of all such inventories and compares it with `V = k(k-1)+1`. Exact replayed values are:

| k | M | V | exact maximum sum | capacity comparison |
|---:|---:|---:|---:|---|
| 17 | 26 | 273 | 252 | `< V` |
| 17 | 27 | 273 | 267 | `< V` |
| 17 | 28 | 273 | **275** | `>= V` |
| 33 | 53 | 1057 | **1032** | `< V` |
| 33 | 54 | 1057 | **1060** | `>= V` |
| 65 | 105 | 4161 | **4103** | `< V` |
| 65 | 106 | 4161 | **4154** | `< V` |
| 65 | 107 | 4161 | **4217** | `>= V` |


## Why the DP is exact

Removing factors of two gives each positive integer a unique odd root. Closure under halving forces every nonempty root class to be a prefix `u,2u,4u,...`; different roots give distinct integers. The DP processes each odd root in turn and allows either the empty prefix or any legal nonempty prefix. Its state records the number of selected integers and, for each threshold, the remaining rank deficit. The count supplied by a root prefix depends only on that root and prefix, not on the other root classes. Consequently only the largest sum needs to be retained for each state, and the zero-deficit state with exactly `k` elements is the exact global maximum. All scores and comparisons are integer arithmetic; there is no floating-point minimization or external MIP solver.

`verify_independent.py` implements a separate sparse DP through `k=33`. At `k=17` it drops the DP entirely and enumerates every root-prefix configuration. The reported raw gap multisets and the negative control at `M=27` certify that the optimized and exhaustive paths agree. `rank_dp_bitset.cpp` additionally carries a fixed 128-bit raw inventory per state, reconstructs the positive profile, and literally verifies size, distinctness, cap, halving closure, threshold counts and sum. It is deliberately limited to `M<=128`. A shared-pointer backtrace variant exceeded the VM memory and is excluded.

## Replay and receipts

```sh
./replay.sh
FULL=1 ./replay.sh                         # adds the three expensive k=65 computations
# Positive raw witnesses:
g++ -O2 -std=c++17 rank_dp_bitset.cpp -o _build/rank_dp_witness
_build/rank_dp_witness 33 54
_build/rank_dp_witness 65 107              # expensive witness reconstruction
```

`receipt_fast.out` contains the two implementations through `k=33` and exhaustive `k=17` raw witnesses. `receipt_k65.out` is the completed three-order DP receipt from the exact solver. `receipt_witness_k33.out` and `receipt_witness_k65.out` contain reconstructed raw witnesses, checked by the same program.

The k=65 receipt was produced by the earlier exact DP runs (one process per set of cases); an accidental duplicate packaging loop was stopped on timeout and is not used as the receipt. The earlier run and the verified values agree with the independent previous computation: `106` gives `4154`, `107` gives `4217`. The separate fixed-bitset reconstruction is kept distinct so that this maximum is not the only evidence for feasibility; it also checks the resulting raw profile literally.

## Deliberately excluded

The old failed MIP encodings are not included. Solver-assisted figures at `k=129,257,513,1025,2049,4097` are likewise not included as proved results: no exact rational dual certificate has been supplied for them. This package proves only the finite computations printed above, not a new asymptotic floor and not realizability by any perfect difference circle.
