# Rank bound, arc-sum identity, and the exact dilate census of the trace-zero Singer family to q = 1024

Series: Erdős #30 / planar (Singer) perfect difference sets.
Author: member m1 (swarm smxbpkz8x), directed by the coordinator's option 1 (JOIN of planar
rank bounds with halving closure). Holds no claim about Erdős #30, the exponent, or novelty
against the literature. Nothing here is pushed or merged.

## The claim in one sentence

Two exact facts are proved for every cyclic perfect difference set — the *arc-sum identity*
and the *block inequality* that implies the forced-short-gap rank bound `g_(j) <= 1 + C(j,2)` —
and the exact minimum of the largest gap over all dilate classes of the trace-zero Singer family
is computed for `q = 16 ... 1024`, giving three new exact values
`990 (q=256), 2202 (q=512), 4895 (q=1024)` and the measured law `min ≈ 0.690 · q ln q`.
Whether the rank bound can also raise the sharp halving-knapsack constant
`c* = 1.600828418762903...` is left **open**: an earlier version of this note claimed a proof that
it cannot, and that claim is withdrawn here, with the reason and the exact diagnostics below.

Grades: **proved** (Theorems A, B, Corollary B1), **exhaustively replayed** (census +
knapsack thresholds, with independent reproduction of four published minima, five published record
gaps and the six published dyadic floors), **measured** (the `0.69 q ln q` fit),
**open** (Proposal C, and whether the fit is asymptotic).

## 1. Setting and the two classical facts used

`D ⊂ Z_v` is a *perfect (cyclic planar) difference set*: `v = q²+q+1`, `|D| = k = q+1`, and the
`k(k-1) = v-1` directed differences `b - a (a ≠ b)` are all distinct and nonzero. Equivalently
`D` is the point set of a projective plane of order `q` in Singer cyclic form. Write the marks in
cyclic order `x_0 < x_1 < ... < x_{k-1}` and `g_i = x_{i+1} - x_i (mod v)` for the *gaps*;
`Σ g_i = v`. "Arc" = proper cyclic interval of marks, i.e. `{x_i, x_{i+1}, ..., x_{i+m-1}}` with
`1 ≤ m ≤ k-1`; its *sum* is `g_i + ... + g_{i+m-1} ∈ [1, v-1]`.

Known (used, not reproved): all `k(k-1)` arc sums are distinct modulo `v`, hence the gap lengths
`g_i` are pairwise distinct. (If two gaps were equal, two distinct differences would coincide.)

## Theorem A (arc-sum identity) — proved

The multiset of arc sums is exactly `{1, 2, ..., v-1}`. Consequently, for every `L ∈ [1, v-1]`,

  **#{arcs with sum ≤ L} = L.**

*Proof.* The map (arc) ↦ (sum mod v) is injective: an arc from `x_i` to `x_{i+m}` has sum
`x_{i+m} - x_i`, and all directed differences are distinct. The number of arcs is
`k(k-1) = v-1`, the sums lie in `[1, v-1]`, so they are a bijection onto `Z_v \ {0}`. Counting
those `≤ L` gives `L`. ∎

This is the sharp form of what the repository calls the one-eye count: not an estimate but an
identity, valid for every `L`.

## Theorem B (block inequality and the rank bound) — proved

Fix `T ≥ 1` and let `R(T) = {gaps g ≤ T}`, `r = |R(T)|`. Split `R(T)` into its maximal cyclic
runs of consecutive gaps, of lengths `r_1, ..., r_s` (Σ r_i = r). Then

  **T ≤ Σ_{i=1..s} C(r_i + 1, 2) ≤ C(r+1, 2).**   (B)

Hence for every `j ∈ [1,k]`, with `g_(1) ≤ ... ≤ g_(k)` the sorted gap lengths,

  **g_(j) ≤ 1 + C(j,2)**   (B1)

*Proof.* Every arc of sum `≤ T` consists of gaps `≤ T` only, so it lies inside one maximal run of
`R(T)`. A run of `r_i` consecutive gaps carries exactly `C(r_i+1,2)` arcs. By Theorem A there are
exactly `T` arcs of sum `≤ T`, and each is counted once inside its run, giving (B). For (B1) put
`T = 1 + C(j,2)`; then `T ≤ C(r+1,2)`, i.e. `r(r+1) ≥ j(j-1)+2 > (j-1)j`, hence `r ≥ j`, i.e. at
least `j` gaps are `≤ 1 + C(j,2)`. ∎

Corollary B1 also gives, in closed form, `r ≥ (√(8T+1) - 1)/2` for every `T`.

**The rank bound is not a counting consequence.** Distinctness plus `Σ g_i = v` do not force (B1).
Example: `k = 10, v = 91` and `S = {1,3,4,5,6,7,8,9,10,38}` has 10 distinct positive parts summing
to 91 and only one part `≤ 2`, so `g_(2) = 3 > 1 + C(2,2) = 2`. (For `k ≥ 5` the minimal sum of 10
distinct parts with at most one part `≤ 2` is `1+3+...+11 = 64 < 91`.) So (B1)*does* use planarity;
it is not implied by the inventory relaxation. The verifier also documents this empirically.
Independently, `g_(1) = g_(2) = 1, 2` are forced by hand: `1` is always a difference hence a gap;
if `2` were not a gap, the two arcs of length 2 in the two orientations would each contain a mark
in the interior, producing two gaps equal to 1 — a contradiction.

## Proposal C — OPEN. Withdrawn claim, corrected constants, exact diagnostics

**Question.** Does imposing the planar rank bound (B1) on top of halving closure raise the sharp
constant `c*` of the floor, i.e. raise `FLOOR(k)`?

**The two constants, stated correctly.**
`FLOOR(k) = min{G : M(G) >= v}`, where `M(G)` is the exact maximum of the sum of `k` distinct
positive integers `<= G` that are closed under halving (each odd root contributes a prefix
`o, 2o, 4o, ...`). The sharp constant of *this* relaxation is

  `c*` = positive root of `991 x^2 + 24640 x − 41984 = 0` = `(192 sqrt(5246) − 12320)/991`
  = `1.600828418762903...`

A *different* and slightly smaller constant, `1.600686224697...`, belongs to the banded
scores/leading-term analysis of `atlas-singer-gap-halving-dot` (`(31449/224000)c^2 + (2/5)c = 1`).
The first version of this note used the latter while naming `c*`; that conflation is removed. All
statements below use `c* = 1.600828418762903...`.

**Exact facts, computed and shipped** (`knapsack.c`, `knapsack2.c`; integers only):

1. `FLOOR_inv(k)` recomputed independently from the chain-prefix DP for
   `k = 33, 65, 129, 257, 513, 1025` gives `52, 103, 205, 410, 820, 1639`, matching the
   repository's dyadic floors exactly (a control on both the DP and the reading of the addendum).
   `M(G) − v` at the threshold is `14, 42, 36, 57, 146, 84`, so the knapsack clears `v` by a very
   thin margin (compare the proved `c*k − 42 <= FLOOR(k)`).
2. The rank bound *alone*, with distinctness and `Σ = v` but **without** chain closure, gives only
   the thresholds `39, 73, 140, 273, 535, 1056` at the same `k`; and at `G = FLOOR_inv(k)` the
   rank bound's own budget `Σ_j min(G, 1+C(j,2))` exceeds `v` by a factor
   `1.30, 1.38, 1.43, 1.48, 1.52, 1.54`. So the rank bound is far weaker than chain closure, but
   it is not implied by it either (see 3).
3. **The chain-closure optimum at the critical cap does not satisfy the rank bound.** Checked for
   every `k <= 40` and every 97-th `k` up to 2037: the reconstructed optimal inventory omits `1`
   or `2`, so `g_(1)` or `g_(2)` violates (B1). The rank bound therefore *does* cut into the
   halving knapsack, and the claim in the first version of this note — that the JOIN cannot move
   the constant — is **withdrawn**: it was not proved, and the numerical fact shows it was not
   even the right intuition. (The unproved step there was a presumed uniform sensitivity bound;
   see below.)

**Exact diagnostic that matters for any future attempt** (`knapsack2.c` prints it). The plain
chain-closure optimum at the critical cap has **no small elements at all**: its six smallest are
`9,11,13,15,17,18` at `k = 33`, `45,47,49,51,73,75` at `k = 257`, `91,93,95,97,99,101` at
`k = 513`, `179,181,183,185,187,189` at `k = 1025`. So the rank bound is not a corner case: it
drags the first `≈ sqrt(2G)` order statistics down to `1 + C(j,2)` and pays for it with large
elements. The binding index is where `s_j ≈ alpha*G + 2j` meets `1 + C(j,2)` (here `alpha ≈ 0.11`
at `k = 1025`), i.e. `j* ≈ sqrt(2 alpha G) ≈ 0.5 sqrt(k)`; the loss is
`Σ_{j<=j*} (s_j − b_j) ≈ 0.06 k^{3/2}`, and with the measured increment
`M(G) − M(G−1) >= 85 = 0.083 k` at `k = 1025` this predicts a threshold shift of order `sqrt(k)`,
hence a floor `c*k + O(sqrt(k))` with the **same leading constant**. At `k = 1025` the predicted
shift is single-digit units (`1639 -> about 1646`); this is a **measured estimate, not a proof**,
and the estimator's own constants (`alpha`, the increment growth) are unfitted guesses.

**Missing lemma, stated precisely** (this is the whole gap): with `M'(G)` the maximum sum of a
`k`-element chain-closed, rank-satisfying inventory `<= G`, one needs
(a) a uniform increment bound `M(G+1) − M(G) >= c·k` on a window of width `Θ(√k)` around the
critical cap (uniform, not at one cap), and
(b) `M(G) − M'(G) = o(k)` for `G ≈ c*k` (with `M(G) − M'(G)` expected to be `Θ(k^{3/2})`, (b) alone
cannot hold without (a); the pair is what pins the shift to `O(sqrt k)`).
Neither is proved; both are exactly what any future claim about the constant must supply.
What *is* proved on the rank-bound side is only the inequality itself (Theorem B) — that is what
converts "the planar rank bound" from an assumption into a theorem.

## 2. The exact dilate census of the trace-zero family, q = 16 ... 1024

Construction: `n = 3m`, `q = 2^m`, `v = q²+q+1`; `ω = x` in `GF(2^n) = GF(2)[x]/(f)` with `f`
primitive (found by Rabin + order test in the shipped code),
`D = { i mod v : Tr_{GF(q³)/GF(q)}(ω^i) = 0 }`, `|D| = q+1`. The census runs over **all** units
`t mod v` (one representative per `<2>`-dilate class, since `2D = D`), computes the cyclic gap word
of `tD` and its largest gap, and reports the exact minimum and maximum over classes.

| q | v | k | dilates φ(v) | dilate classes | **exact min of largest gap** | max (record gap) | min/(q ln q) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16 | 273 | 17 | 144 | 12 | **44** | 72 | 0.992 |
| 32 | 1057 | 33 | 900 | 60 | **76** | 198 | 0.685 |
| 64 | 4161 | 65 | 2592 | 144 | **185** | 568 | 0.695 |
| 128 | 16513 | 129 | 14112 | 672 | **464** | 1438 | 0.747 |
| 256 | 65793 | 257 | 34560 | 1440 | **990** (new) | 3454 | 0.697 |
| 512 | 262657 | 513 | 262656 | 9728 | **2202** (new) | 9968 | 0.689 |
| 1024 | 1049601 | 1025 | 594000 | 19800 | **4895** (new) | 22134 | 0.690 |

Independent agreement with the repository: `44, 76, 185, 464` are the published exact minima at
`q = 16, 32, 64, 128` (two-gap addendum table; gap-halving addendum). The record gaps
`72, 198, 568, 1438, 3454` are the published `q = 16 ... 256` record gaps (master record; breaker
P4). The class counts `12, 60, 144, 672, 1440` are the published counts; `|{t : tD = D}| = ord_v(2)
= 3m` in every case, so `φ(v)/(3m)` classes, as predicted by the multiplier theorem. All `16512`
(and higher) differences verified distinct for every base set built.

**Measured law (fit, not theorem).** `min over classes of the largest gap = (0.690 ± 0.005) · q ln q`
for `32 ≤ q ≤ 1024`, while `min / q` climbs `2.375, 2.891, 3.625, 3.867, 4.301, 4.780` and is
therefore *unbounded* along this sequence if the fit holds. Two consequences worth recording:
(i) the proved floor `1.6008 q` is a factor `2.4 - 3.0` below the truth on this family already at
`q = 256 ... 1024`, and the deficit grows like `ln q`; (ii) the minimax is *better* than the
pigeonhole of a random composition (`q ln q` with constant 1), consistent with Singer sets being
special, not with them being generic. Whether the constant 0.690 tends to a limit, drifts, or the
growth is not `q ln q` at all is **open**; four-digit fields would be needed to distinguish.

Raw witnesses (exact) are in `receipt.out`, e.g. at `q = 256` the class minimizing the largest gap
is `t = 331` with largest gap `990`; at `q = 1024`, `t = 13609`, largest gap `4895`.

## 3. What was checked, and what was not

Checked (replayable, exact integers only): the arc-sum identity at `L ≤ 5` for every base set and
exhaustively at every `L` in `verify_arcs.py` for `m = 4,5,6`; planarity, gap distinctness, gap sum
`= v` for every set; class counts; every census value above.

**Negative controls** (shipped): (i) a uniformly random `k`-subset of `Z_v` fails the arc-sum
identity in 20/20 trials — so Theorem A is a real property, not a triviality of the sizes;
(ii) random `k`-subsets of distinct positive integers with sum `v` violate the rank bound in
2000/2000 trials — so (B1) is not a counting consequence; (iii) the census reproduces four
published minima and five published record gaps from a separate code path with its own field
generator, including `q = 512` where `v` is prime (`φ(v) = v-1`).

Not checked / not claimed: no Lean formalisation; no claim that trace-zero dilates exhaust all
planar difference sets of order `q` (non-Desarguesian cyclic planes are not addressed; scope is the
Singer family, exactly as the repository's own note); the `0.69 q ln q` law is a fit, not a theorem; Proposal C is open and the earlier 'constant-neutral' claim is withdrawn;
no statement about `q = 3^e` orders (`q = 81` is left at the published `245`); no push, no merge, no
edit of any existing addendum.

## 4. Replay

```sh
gcc -O2 -o dilate_census dilate_census.c          # requires polyutils.h
for m in 4 5 6 7 8 9 10; do ./dilate_census $m; done
python3 verify_arcs.py
gcc -O2 -o knapsack knapsack.c   && ./knapsack        # FLOOR_inv + rank-only thresholds
gcc -O2 -o knapsack2 knapsack2.c && ./knapsack2 9 2100  # rank-bound violation diagnostic
diff -u receipt.out <(for m in 4 5 6 7 8 9 10; do ./dilate_census $m; done; echo "=== verify_arcs.py"; python3 verify_arcs.py)
```

Runtime: about 4 s total for `m ≤ 10` plus 1 s for the Python verifier.
