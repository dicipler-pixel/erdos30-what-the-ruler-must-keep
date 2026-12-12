# Erdős 30 | Two exclusions and the next experiment
Jeromie Beasley research program · 12 December 2026 · working note for independent review

## Decision

Pause construction searches for the two specific targets below pending a separate replay. The first exclusion is elementary. The second is a finite integer certificate. Neither settles the one-window conjecture, improves an exponent, or establishes priority. The quadratic test is classical positivity applied to selected groups of marks. Its usefulness here comes from knowing which group must supply which distances.

## Evidence map

- [Light Ledger handoff](https://github.com/dicipler-pixel/light-ledger-lean/tree/e7da19a55c9696025a40820429dfef3ca833f724) — INDEX, results/erdos30/BOARD and results/retry/INDEX. Keep the failed wrap-collision route and the distinction between a cyclic construction and a universal linear bound.
- [Open Math master record](https://github.com/dicipler-pixel/dicipler-pixel/blob/4b7266f4e2f719aacd67e06f9507a79a010f1a37/open_math_2/results/ERDOS30_MASTER_RECORD_v1.md) §§5, 11 and its companion BOARD. A pooled count loses the supplier's position. Recover that position before spending on scale.
- [Ruler repository](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/c13d3f9cd1fe61cc7137107c9df19b46335fc866/OPEN_PROBLEMS.md) items 1, 2, 7–9 and [paper](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/c13d3f9cd1fe61cc7137107c9df19b46335fc866/submissions/openmath-coordinator-window-ledger-review/paper/main.tex) notation and final kill test supply the hypotheses.
- [Coordinator revision](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/14d0fdf69006ee864710fed50f7508aa3926cc3a/submissions/openmath-coordinator-window-ledger-review-v2/DISTSUM_FULL_STACK_SCAN.md) updates 5, 11, 12. Open PR #61 reports 76 binding sets at 13 marks and a relaxed staircase through 62. These are source reports. Keep the distinct definitions of marks, gaps and consecutive coverage. Swarm G reports G1 Singer-family closure, G2 a near miss, G3 moment flexibility, G4 cyclic cuts, G5 absent from its accepted list, G6 multiplier and binding results. The G2 ruler misses 89 and 100 in 1–101. Its count of 99 there alone cannot certify 99 consecutive distances.
- [Samwise state](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/blob/f8a0545bd37ce128e71ad834ac0fe781e4b234e6/samwise/STATE.md) records an earlier review queue. [#60](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/60) reports six of eight cases fall to local filtering. Keep m1 and m6 as joint-placement controls. [#64](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/64) corrects the separator baseline to 40,132. No speed claim should use the old count. These PR descriptions were inspected, not replayed.

This is a targeted review across three GitHub repositories. It does not cover every archived run, binary, unindexed branch or Lean dependency.

## A. A partition test with one strip of signs

For any periodic real list v of period p put C(d) = Σᵢ v(i)v(i+d), summing a full period. For any set A of marks,

    Σᵢ (Σₐ∈A v(i+a))² = |A| C(0) + 2 Σₐ<ᵦ C(b−a) ≥ 0.

Apply this separately to each block and add. Suppose all within-block positive differences together are exactly 1 through L, once each, with k total marks. Cross-block distances do not enter. Choose m = ceil(L/3), p = 4m, with half the strip +1 and half −1. Counting disagreements gives C(d) = p − 4 min(d,p−d) for 0 ≤ d ≤ p. Its sum over 1 through 3m is −2m(m+1). Stopping one term early omits zero. Stopping two early omits zero and −4. Thus

    0 ≤ 4m(k−m−1) + 8.

For m ≥ 3 this forces k ≥ m+1, hence L ≤ 3(k−1). At k = 92 and L = 918 the actual sum of squares is −263160, impossible. The argument excludes any such exact partition regardless of placement. For c blocks, Cauchy gives L ≥ k²/(2c) − k/2, so k ≥ 7c already contradicts the bound for L ≥ 7. This covers the reported four-block range k = 32…48 and five-block range k ≥ 92 under the exact partition hypothesis. Extra internal distances beyond L invalidate this version.

## B. The 26-mark jammed ends

Assume a Sidon ruler spanning 0 to 619 with four marks at each end and 18 in the middle, both separating gaps at least 132. Require every distance 1…131 and the paper's ρ < 1. With inward end coordinates (0,a,b,s) and (0,c,d,t), assume s,t ≤ 131. The particular end pairs below are also excluded directly without a cost assumption.

**End budget.** Write qᵢ = (751i−3432)². Multiplying the paper's two-end cost W by 751² gives

    262q₄ + (s+t)(q₃−q₄) + (b+d)(q₂−q₃) + (a+c)(q₁−q₂) < 132³·751/9.

This follows by counting the widths 1…131 with each end count. Distinctness gives a+c ≥ 3. Each of b,d is at least 3, and one is at least 6 because the first triples supply six distinct positive distances between them. Thus b+d ≥ 9 and s+t ≤ 93. Each span is at least 6.

**Middle budget.** No cross-gap pair supplies a short distance. The ends remove 12 different values H from 1…131. The middle must have the other 119 and exactly 34 longer distances, all distinct and at most 355−s−t.

**Integer test.** For p = 132, 186, 310 let r = min(i,p−i) on one period. Use v(i) = 1 if 6r < p, −1 if 3r > p and 0 otherwise. Set K = 3C₁₃₂ + 5C₁₈₆ + 2C₃₁₀. Section A makes its energy nonnegative. K(0) = 1280 and the baseline 18K(0) + 2Σ₁…₁₃₁ K(d) = 6928.

For each span s compute B(s), the largest −2Σ K(y−x) over the six pairs of any (0,a,b,s), allowing repeats in this upper bound. Let T(h) be twice the sum of the 34 largest K values indexed by 132…355−h. Then the middle energy is at most

    6928 + B(s) + B(t) + T(s+t).

The maximum over 3403 ordered span pairs is **−480**, attained in the relaxation at (48,45) and its swap. This contradicts positivity. A separate pass retaining actual disjoint end differences and exact costs gives 830658 ordered pairs, maximum span sum 89, maximum upper bound −5524. The original inward ends (0,1,3,7) and (0,9,19,30) give −14232. The revised low-cost pair (0,1,4,10) and (0,2,7,15) gives −14148.

The same program evaluated both passes. Independent review remains due. The proof leaves other window sizes, other component patterns, unrestricted 18-mark covers and the general conjecture open. An exploratory relaxation combining all 26 marks and ignoring the end holes failed to exclude the target. The first exploratory dual calculation had a reversed sign and was discarded. All reported exclusions use the integer test only.

## C. What to keep when a ruler slides

For ordered marks xᵢ and width u let M(u) be the sum of choose(count,3) over all integer window starts, including overhangs. Every triple with outside marks i,j fits in exactly max(0,u−(xⱼ−xᵢ)) windows. Its middle mark has j−i−1 choices. Therefore

    M(u) = Σᵢ<ⱼ (j−i−1) max(0,u−(xⱼ−xᵢ)).

The second difference M(d+1)−2M(d)+M(d−1) returns the number of marks strictly inside the unique pair at distance d when present. A missing distance and an adjacent pair both return zero. Keep the ordinary difference list alongside it. This is a direct bridge from a window measurement to rank separations. It need not recover the supplier's absolute address.

Control rulers (0,1,4,10,12,17) and (0,1,8,11,13,17) share all 15 distances. At width 5 the counts are 1 and 0. The first contains (0,1,4). The second has no triple fitting in five sites. Only widths 5,6,10,11,12 distinguish these rulers. This is a sensitivity test, with no novelty or asymptotic claim.

## D. Six assignments for Open Math

1. **Independent referee.** Derive A and B from the paper. Rebuild K by cyclic convolution in separate code. Try to break the gap, endpoint and cost assumptions. Stop on a single discrepancy. Return exact maxima, inputs, commit and a negative control. Send each result separately to Samwise for review.
2. **Linear constructions.** Enumerate the first remaining patterns with extra internal distances or smaller seams. For each, bound the contribution of the extra distances before branching. Keep a known feasible binding ruler as a control. Stop if the filter rejects a witness.
3. **Window experiment.** Group small Sidon rulers by difference set up to reflection and translation. Split them by the whole rank-separation list in C. Return the smallest surviving noncongruent pair or a scoped exhaustive count. Test the five distinguishing widths first.
4. **Upper exponent.** For dense linear rulers write the sliding variance separately on windows with high and low counts. Try to bound the third moment by using distinct interior addresses. Require an explicit inequality in k,N and compare with the exact variance identity. A coefficient gain alone stays on the one-window track. For an exponent gain demand a bound of order N^(1/4−δ) for fixed δ > 0 on the excess. Ultimately every positive exponent is needed.
5. **Lower side.** Track the constructed size for every interval length between successive available orders. Record the worst deficit. A longer empty arc at one order improves a cut there. Require an explicit argument across the intervening lengths before calling it a lower-side advance.
6. **Breaker and record.** Test each claim on the G2 ruler, the two six-mark controls and the eight frozen seam cases where applicable. Compare against corrected baselines on identical inputs. Preserve misses. Have a different worker review each result on the submitted commit.

Keep the large Singer search and unrestricted 18-mark search separate from the two excluded targets. Release heavy compute only for a surviving family with a precise success test. The main question needs upper and lower estimates for all sufficiently large N.

## Replay

Run `python Erdos30.py` with assertions enabled. Python 3.12.16, standard library, exit 0. Integer loops cover every index specified in A–C. The G2 control gives energy 17192 by both direct squares and the pair expansion. Its 120 distances through 131 do not match the prescribed 119. No Lean build, external compute launch, publication or GitHub edits were made.
