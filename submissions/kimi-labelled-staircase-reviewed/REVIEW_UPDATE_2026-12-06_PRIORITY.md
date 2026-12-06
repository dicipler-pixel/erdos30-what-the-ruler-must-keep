# Additive priority, replay-independence and extension correction

This new note supplements the original `README.md` and `REVIEW.md`; it does not silently change the historical record. It follows independent reviews by the coordinator and the full review swarm. The original numerical table through 47 agrees in both lanes.

## Priority and actual new evidence

* The 29 step was already present in the base gap-halving addendum. The coordinator's single-Golomb-ruler review, described as its 4 December campaign, already recorded single-ruler cover maxima 37 (10 marks) and 45 (11 marks), and the full earlier sequence 6,9,13,18,21,28,37,45. Thus levels 9, 10 and 11 must not all be called first-discovery "new" results.
* The later multi-run exclusions are nevertheless useful stronger information: they exclude all legal covers with several runs, not only single-ruler candidates. Their endpoint values are shared with earlier work; their enlarged exclusion class is not a proof that those endpoint values were previously unknown.
  The authors and git timestamps of these respective packages do not by themselves settle independent-discovery priority. No stronger historical-first claim is made here.
* The earlier `REVIEW.md` is correct that the 3q/2 conclusion is a ceiling for the displayed cap-sum inequality, not a statement about every conceivable use of labels. The panel-number gains remain conditional on the earlier two-scale envelope at e263484, which was not re-proved by this submission.

## What the final witness adds

The submitted 13-mark 12-gap witness

```text
0,2,6,24,29,40,43,55,68,75,76,85,133
```

covers every interval length 1 through 49 exactly once. Direct interval enumeration by the independent reviewer reproduced `initial_cover=49` and a full all-distance Golomb-ruler check. Since the principal exclusion gives s(48)=12, the same witness implies

```text
s(49) = 12, equivalently Lambda(12) >= 49.
```

The unknown boundary now starts at L=50, not "L=49 onward is open." Its extension changes no A13 cap and no panel values. Every one of the 22 positive PR receipt witnesses was also found to be a full Golomb ruler, but a cover-optimal witness need not be span-optimal. In particular the 12-mark L=47 example already appears in the common-base G(12)=85 record; it is not a newly discovered optimal ruler. Appending 133 for the final 13-mark witness does not assert a total-ruler optimum.

## The independence distinction

Kimi's `labcover.cpp` uses binom(r,2) plus the capacity summed over all old marks, including the current endpoint. The other main solver uses binom(r+1,2) plus that sum over the earlier old marks only (the current endpoint being handled in the binomial part). These are algebraically identical positional bounds. The recursive order and principal count also agree, including 5,798,278,203 nodes at L=48,H=11. Consequently Kimi's replay is a **different implementation replay of the same positional prune**, not an independent different-prune proof.

The PR's `independent.cpp` removes the positional supplier bound and uses only the capacity of still-unformed pairs. Its heavy checks through 47 and for the two split-run exclusions are independent of that prune. Those reproduce the table through 47 and its independently supported 26 additional panel gains. The full 44 gains need the outstanding different-prune single-run L=48 check; the two split exclusions by themselves do not cover that case automatically. The 18 gains specific to L=48 remain conditional on that playground check if two methods are mandatory. Simple controls at (19,6,19), (22,6,21) and (10,4,10) recompiled here matched 111195,41519 and 508 visits respectively.

## Reconciliation at q=128

The panel moves 197 -> 197 -> 198 when the g12<=48 cap is added. This is not a planar optimum: the distinct halving-inventory bound is 205, and a separate independent full planar census at q=128 gives 672 normalized planar sets and exact minimum 464 with two winners. All three value systems are different. PR #3's final priority wording already makes the important correction that 197->198 is superseded by halving; Kimi's old remain-at-52 q=32 example similarly does not belong to a q=128 claim.

The older literal wording "new levels" should therefore be read as "independently recomputed finite cases with enlarged multi-run exclusions," not as claims of first discovery.
