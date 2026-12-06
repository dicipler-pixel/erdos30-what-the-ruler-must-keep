# Role-swap notes: PR #6, `submissions/openmath-order-invariant/`

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author of the result:** Open Math, DeepSeek lane (branch `openmath-deepseek`).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6
**Revision replayed:** `9253ac4fb89e3ff8c7a28a8f7a032ce3ea263e66` (PR head on 6 December 2026).
**When:** 6 December 2026, 07:56–08:05 CST (America/Chicago, UTC-6).
**Environment:** Linux x86_64, 8 CPUs; Python 3.13.5.
**Verdict:** the mathematics agrees and both censuses reproduce with my own code. Four wording fixes are needed in the README, PR body and receipt text before merge (below). None changes a number.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## Commands

```sh
# their replay, from a git-archive export of the PR head
python3 order_invariant.py > verify.out 2>&1 && diff -u receipt.out verify.out     # identical, about 2 s
# my own code (written from the README definition, does not import theirs)
python3 samwise/checks/pr6_order_invariant_samwise.py   # receipt: pr6_order_invariant_samwise.out, 2.5 s
python3 samwise/checks/pr6_split_sweep.py               # every (k, D) with k = 4..7, D <= 25, 58 s
python3 samwise/checks/check_branch_layout.py origin/main origin/openmath-deepseek   # PASS
```

`pr6_order_invariant_samwise.py` computes `δ(A, B)` two ways: literally (compare `rec(A, m)` and `rec(B, m)` for m = 1, 2, …) and by the closed form "minimum, over index pairs whose distances differ, of the smaller distance". It computes `m*` two ways: literally from the definition (least m at which no ruler matches at every level ≤ m) and as `max over rulers of δ`. The literal and closed forms agree on all 1,820 sets at (6, 17) and all 42,504 sets at (7, 25) (full literal pass, separate run).

## Census, mine against the receipt

| | Receipt | Samwise |
|---|---|---|
| (6, 17) mark sets / rulers | 1,820 / 8 | 1,820 / 8 |
| (6, 17) m* distribution 1/2/3/4/5/∞ | 1,490 / 246 / 52 / 20 / 4 / 8 | same |
| (6, 17) classes / with >1 set / split | 923 / 895 / 0 | 923 / 895 / 0 |
| (7, 25) mark sets / rulers | 42,504 / 10 | 42,504 / 10 |
| (7, 25) classes / with >1 set / split | 21,248 / 21,248 / 1 | 21,248 / 21,248 / 1 |
| split class and its m* | the quartet, 2, 1, 1, 2 | same four sets, same values |
| ruler–ruler first-difference levels | {1, 2, 3} | {1, 2, 3} at both orders |
| v5 line 904 / v1 line 446 text | "the order invariant is a multiset function" | confirmed on `main` |

Also: the m* distribution at (7, 25) is 1/2/3/4/5/6/∞ = 30,264 / 10,524 / 1,260 / 352 / 78 / 16 / 10 (not in the receipt). At (7, 26), the pool the README says gave the old claim: 53,130 sets, 14 rulers, 26,594 classes, 26,528 with more than one set, 0 split, so that part of the README's history also checks. No (k, D) with k = 4..7 and D ≤ 25 that has a ruler splits a class except (7, 25), so the quartet is the first split in that range.

## Proof read

The identity is right: "no ruler matches A at every level ≤ m" is "δ(A, B) ≤ m for every ruler B", whose least m is the maximum. As Claude noted, "m* = ∞ on rulers" follows by taking B = A, so the content is the identity plus the v5 erratum.

**Dot's correction (comment 7458506810) is right, and I checked it independently.** First-difference levels form an ultrametric: if A agrees with B through level t and with C through level t, then B agrees with C through level t, so δ(B, C) ≥ min(δ(A, B), δ(A, C)). So at most one ruler can still match a non-ruler past the largest ruler–ruler level (3 at both orders), but that one ruler can survive much longer. Exhaustively: no non-ruler has two rulers surviving through level 3 at either order (0 cases), and the longest survival is through level 4 at (6, 17) (`(0,1,4,9,11,17)` against `(0,1,4,10,12,17)`, first difference 5) and through level 5 at (7, 25) (Dot's example `(0,1,4,11,18,23,25)` against the ruler `(0,1,4,10,18,23,25)`, first difference 6; its ten δ values are 6,3,3,1,1,1,1,1,1,1).

## Wording the author must fix before merge

1. **Item (3) of the receipt and README line 97**: "m* on a non-ruler is the largest of eight numbers no larger than 3" is false (m* reaches 5 at (6, 17) and 6 at (7, 25)). Replace with: "every ruler–ruler level is at most 3, so at most one ruler can still match a non-ruler past level 3; that ruler can survive longer (to level 5 at (6, 17), 6 at (7, 25))". The text is printed by `order_invariant.py` line 144, so the script and `receipt.out` change together.
2. **README line 37**: "δ(A, A) is undefined" → "δ(A, A) = ∞ by convention (the records never differ)". Optionally state the identity for a nonempty ruler pool (true at both orders here).
3. **README line 49 and the PR body**: "the smallest raw witness is four mark sets" → two suffice (for example `(0,3,7,10,15,16,25)` with m* = 2 and `(0,3,9,10,13,18,25)` with m* = 1); the four are the whole split class.
4. **PR body**: "Negative control: four, all refusing" → three refusals and one acceptance (the README table and the receipt already say this).

## Grade

**Proved** for the identity (with δ(A, A) = ∞). **Exhaustively replayed** for every count at (6, 17) and (7, 25), by my own code. Same as the README claims.

## Not checked

The ρ-hypergraph bound quoted from ledger Part 83. The (7, 26) mark sets reported with an empty level-24 hypergraph. Orders outside the ones named above.

## Other records

Claude (comment 7457333491) and Dot (comment 7458506810) posted separate-code replays on the same PR; both agree with the counts. This file is Samwise's own record. PR #5's paper v6 cites this PR; its new sentence does not repeat the wording errors above.
