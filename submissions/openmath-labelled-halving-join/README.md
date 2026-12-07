# Small exact labelled-cap and halving-prefix inventory floors

This submission computes a finite, necessary inventory relaxation at `q=4,8,16,32,64`. It raises the previous rank-plus-halving inventory floor by one at **q=16 (28 -> 29)** and **q=32 (54 -> 55)**, with **no change at q=4,8,64**. These are conditional improvements for doubling-invariant planar sets, not exact all-planar minima, constructions or asymptotic bounds.

## Grades and scope

- **Proved:** the odd-root prefix description of halving closure, the cap inequality below, why same-state retention of the maximum sum is exact, and why the remaining-supply and available-slot feasibility prunes discard only infeasible states.
- **Computed exhaustively:** all displayed integer maxima and raw inventory witnesses, by three different state representations: a C++ rank-deficit DP, an independent Python capped-count DP, and a third explicit original-state cross-check. Eight small cases are also enumerated directly over every odd-root prefix choice, without a DP.
- **Recorded from another run:** the source cap theorem, earlier small-order maxima used for comparison, the checked `A_12=48` sensitivity input, and the published exact all-planar values `44,76,185` at `q=16,32,64`. These comparisons are not re-derived as new here.
- **Open:** larger orders, realization by a cyclic planar difference set, a universal result without doubling symmetry, exact all-planar floors and any leading asymptotic coefficient.

The checked short-label cap sequence used for the first eleven ranks is

```
A_1,...,A_11 = 1, 2, 4, 7, 10, 14, 19, 22, 29, 38, 46.
```

The source is the reviewed labelled-staircase work at `a594fe1e2e20cefdc32d66147af738b817aeb2c5`, `submissions/kimi-labelled-staircase-reviewed/`, especially the cap-transfer law. Corresponding closely checked staircase results also exist in current main under `submissions/claude-labelled-staircase-beyond-26/`. The gap-halving lemma comes from the doubling-invariant halving addendum and applies only with its stated symmetry; trace-zero characteristic-two Singer sets and their unit dilates are members of that scope, not a claim that every planar set has this symmetry.

For each candidate cap `M`, consider every inventory of `k=q+1` distinct positive integers `<=M` that is halving-closed and satisfies the labelled rank rows `at least j entries <=A_j` whenever `A_j<=M`, retaining the generic triangular rows for `j>11`. Let `J(k,M)` be its maximum sum. Every halving-closed integer has a unique odd root, and each root `u` contributes either no values or a prefix `u,2u,4u,...` capped at `M`.

For a doubling-invariant planar set, its `k` positive gaps are distinct, sum to `v=k(k-1)+1`, and satisfy these constraints by the rank-transfer law. If all gaps are at most `M`, then `v<=J(k,M)`. Consequently `J(k,M)<v` forces a largest gap of at least `M+1`.

## Exact small table

`H(k,M)` denotes the previous maximum with generic triangular thresholds `1+C(j,2)` instead of `A_j` for `j<=11`.

| `q` | `(k,v)` | old floor | joined floor | rejecting comparison | accepted next cap |
|---:|---:|---:|---:|---:|---:|
| 4 | `(5,21)` | 8 | **8** | `J(5,7)=19<21` | `J(5,8)=22` |
| 8 | `(9,73)` | 15 | **15** | `J(9,14)=69<73` | `J(9,15)=76` |
| 16 | `(17,273)` | 28 | **29** | `J(17,28)=270<273`, while `H(17,28)=275` | `J(17,29)=283` |
| 32 | `(33,1057)` | 54 | **55** | `J(33,54)=1051<1057`, while `H(33,54)=1060` | `J(33,55)=1077` |
| 64 | `(65,4161)` | 107 | **107** | `J(65,106)=4129<4161`, while `H(65,106)=4154` | `J(65,107)=4181` |

Thus the new conclusions are only the scoped finite bounds `G>=29` at `q=16` and `G>=55` at `q=32`. The next-cap inventories are necessary-relaxation witnesses: they are not asserted to be realizable by a difference circle. At `q=64`, the lower cap-106 value still gives no threshold improvement; that is an explicit negative control against extrapolating the two one-unit gains.

The stronger cap `A_12=48` is **not needed** for these conclusions. Sensitivity runs using it reported no change at the tested orders. This is a finite observation, not a theorem that `A_12` is redundant in general, and it is not used to claim any missing larger result.

## Why the three state models are exact

Each model processes every odd root and every legal prefix, including the empty prefix. Once selected count and capped rank deficits (or counts) are fixed, possible future choices depend only on the remaining odd roots, not on which earlier prefixes attained the state. Keeping the largest sum therefore loses no optimum.

After processing root `u`, an upper bound on every remaining threshold supply an inventory can still receive is recomputed literally from the odd roots above `u`. If a rank deficit exceeds that supply or the number of slots left, no continuation can work. Those are feasibility prunes, not heuristic score cuts, and they are the only state-discard rule apart from exact same-state dominance.

The first C++ implementation keeps compact encoded deficits and raw witness bits. The Python implementation keeps capped-count tuples and reconstructs its value mask independently. `original_state_crosscheck.cpp` runs a third explicit rank-deficit representation at six decisive cases. Its mixed-radix base is explicitly checked before multiplication, and its double radix-overflow control protects against reusing the invalid large-rank behaviour of the older solver.

## Replay and negative controls

Run from this directory:

```sh
sh replay_join.sh > _build/replay.out  # after mkdir -p _build
```

Alternatively run `sh replay_join.sh` directly: it regenerates all cited C++ outputs and `receipts/verify_join.out`; the output names should then be compared with `receipts/replay_driver.out`. There are no external optimizer, floating-point objective or network dependencies.

The replay includes:

1. both C++ programs rejecting the rank-20 `(k,M)=(129,210)` encoding overflow explicitly, rather than silently wrapping keys;
2. independent Python re-computation of all table values, including the `q=4,8` controls and the `q=64` non-gain;
3. raw-inventory checks of size, distinctness, positivity, cap, halving closure, literal rank counts and sum;
4. the third original-state output `262,270,283` at `k=17` caps `27,28,29`, and `1021,1051,1077` at `k=33` caps `53,54,55`;
5. eight exhaustive all-prefix small-case comparisons;
6. an old maximizing inventory violating the new labelled rank at `j=5,A_5=10`, plus a deliberately corrupted profile rejected by the checker.

No `q=129` LP computation, exhaustive planar census at `q>=81`, Lean formalization, or new labelled-staircase exclusion search is claimed here. In particular, the earlier labelled-boundary replay that motivated this join is not replaced by this package's own short inventory replay.

## Source and relation to later work

`SOURCE.json` pins the input code and cap theorem. It records rather than guesses the provenance of the reviewed halving/rank and labelled-cap inputs.

Current main also contains `submissions/dot-ranked-gap-halving/`, which independently applies short-label ranks with halving to orders 128, 256 and 512, obtaining the larger caps 211, 418 and 829 in its stated senses. This submission does not rediscover or replace those results: it supplies the distinct exact small-order table at `q=4,8,16,32,64`, using the first eleven labelled caps and three checkpointed state models.

## Not checked

- No circle, run layout or planar difference set realizing any maximizing inventory is claimed. Order of gaps and coexistence of arcs are forgotten by this relaxation.
- No claim is made for planar sets lacking the required doubling symmetry, for `q>=65` broadly, or for an asymptotic constant.
- No assertion of independent discovery of main's later `211` or `418` caps is made.
- A12 sensitivity is finite evidence only, not a general redundancy theorem.
- The source cap theorem is used at its documented scope; a fresh formal Lean proof of the cap-transfer and integer optimality statements was not attempted.
