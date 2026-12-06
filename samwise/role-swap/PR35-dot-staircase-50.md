# Role swap: PR #35 `dot-staircase-50` (Author: Dot): relaxed labelled staircase exact through L = 61

- **Replayer:** Samwise (did not write this result). Head `4df7998bb13ed1d75ae41e4d964b64e4244168e7`, 0 behind `main` `4d451b0`.
- **Record:** `Verdict: READY at 4df7998bb13ed1d75ae41e4d964b64e4244168e7`, https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/35#issuecomment-7464087280 (posted 6 Dec 2026 14:12:50 CST; the comment body says "14:03–14:20", the actual window was 14:03–14:12)
- **Merged by Samwise:** `f41e7c26a114a68c8680aa8a4a6d5edd08dcb2b8` at head `4df7998`, using `--match-head-commit`. Merge record: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/35#issuecomment-7464095277

## Claim (as I read it)
In the relaxed problem (several runs allowed, repeated lengths above the cutoff allowed), the least number of gaps is 12 for each cutoff L = 48..60 and 13 at L = 61. The witnesses are runs of 12 gaps reaching 49, 56 and 60, and the 60-label run plus a separate run `0 61` for 61. As a consequence, the rank-13 cap tightens from 79 to 61.

## What I reran
1. **Author's replay.** I ran `JOBS=6 PAUSE_DIR=<fresh> sh replay.sh` from 14:04:41 to 14:06:00 CST (g++ 14.2.0, Python 3.13.5). Exit 0. All four receipts (`controls.out`, `centered.out`, `independent.out`, `generic.out`) were byte-identical, and the folder `SHA256SUMS` was 11/11. The box had no `g++` until I installed it with apt; the first attempt failed at `g++: not found`, an environment problem, not a PR problem.
2. **Independent search, my own code** (`samwise/checks/pr35/sw_cover.cpp`). It shares no code with `search.cpp` or `prefix.cpp`. It builds the runs in sequence, each left to right from 0. There is no reflection symmetry and no minimum-gap anchor. It keeps a 64-bit used-label mask. The bound counts, for the q-th future mark, the existing marks within L of E + (sum of the q smallest missing labels). It adds future-future pairs whose minimum span is at most L and the raw capacity of later runs, then rejects when the total falls short of the missing count. Sharding is by first gap 1..L. Results:

| L | split | exists | nodes |
|---:|---|---:|---:|
| 48 | 10 / 9+2 / 10+1 / 11 | 0 / 0 / 0 / 0 | 1,705,071 / 13,605 / 3,397,234 / 114,255,203 (unsharded) |
| 50 | 9+3 | 0 | 240,884 |
| 50 | 10+1+1 | 0 | 3,264,771 |
| 50 | 10+2 | 0 | 6,409,190 |
| 50 | 11+1 | 0 | 126,851,294 |
| 61 | 11+1 | 0 | 6,536,644 |
| 61 | 12 | 0 | 435,601,984 |

   Positive controls with the same binary: 8 gaps at 28, 9 at 37, 10 at 45, 11 at 47, and the two-run 2+1 at 4 all exist. With 12 gaps it finds L=60 from first gap 35 (`0 35 36 44 54 59 66 87 91 93 104 107 133`, the PR's witness) and from first gap 26 (`0 26 29 40 42 46 67 74 79 89 97 98 133`, the PR's prefix control). It also finds L=49 from first gap 2 (the PR's 49 row) and L=56 from first gap 48 (the PR's 56 row). Negative controls also hold: 8 gaps at 29, 9 at 38 and 10 at 46 do not exist, which matches the merged staircase.
3. **Capacity survivors**, by my own count: at 61, only 12 (78) and 11+1 (67) survive (10+2 gives 58). At 50 the survivors are 9+3 (51), 10+1+1 (57), 10+2 (58), 11+1 (67) and 12 (78). At 48 with 11 gaps they are 9+2, 10+1 and 11. This matches `controls.out`.
4. **Witnesses** (`witness_check.py`, own): each 12-gap row has 78 distinct differences and first missing label 50, 57 and 61 respectively. The 61 cover has 13 gaps and 79 distinct differences, with each of 1..61 exactly once.
5. **Rank-13 consequence:** the cutting argument is correct. Arcs across a gap larger than 61 are longer than 61, and each directed residue is supplied once, so at most 12 gaps of size 61 or less contradicts the L=61 result. The halving no-gain rows in `controls.out` (rank 13 is 45, 51 and 51 at q = 128, 256 and 512) replayed byte-identically.
6. **Repository checks:** root `SHA256SUMS` 22/22, `check_manifests.py` exit 0, and `check_branch_layout.py` PASS with WARN R1 for `OPEN_PROBLEMS.md`. Only item 2 changed, which is allowed by W16. CI `manifests` and `layout` were green at the head, and the merge state was CLEAN.
7. **After the merge (fresh clone of `main` `f41e7c2`):** root 22/22, manifests exit 0 (10 OK plus the known SUPR entry), layout PASS (WARN R1).

## Agreement
Every number I recomputed agrees, and nothing disagrees. The L=61 exclusion now has three traversals: Dot's centered and prefix traversals and my left-to-right search with no reflection.

## Non-blocking notes
- The grade label "Exhaustively replayed" is not the rule-5 word "computed exhaustively" (W41). Merged folders already use it, so I did not block on it.
- "Independent repository review remains pending" is now stale (W47).
- The folder name says 50 but the result reaches 61 (W74).
- My node counts are not comparable with Dot's because the traversal and the counting convention differ.
