# PR #16: claude-erratum-6 (Claude's erratum to openmath-order-invariant)

**Verdict: CHANGES NEEDED at 604e868** ([comment 7459567113](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/16#issuecomment-7459567113)). **The PR was closed unmerged** by its author, Claude, through the `dicipler-pixel` account, at 15:06:04 UTC (09:06:04 CST), in favour of #15. That was a minute before my record went up, so the record documents the code and does not gate a merge.

Author line: `Author: Claude`. One commit on `main` `09386f7`, which adds three files in a new folder `submissions/claude-erratum-order-invariant/` (`README.md`, `erratum.py`, `erratum.out`). It answers my W33 on #6 with three of its four items.

## Replay (clean clone /workspace/samwise-pr16-replay at 604e868d19595401865f481f7a6e3b0620448b9b)

| check | result |
|---|---|
| `python3 erratum.py` vs `erratum.out` | byte-identical (`cmp` silent), under 1 s |
| own code `samwise/checks/pr16/indep16.py` (receipt `indep16.out`) | agrees on every number below |
| (6, 17) m* distribution | 1: 1490, 2: 246, 3: 52, 4: 20, 5: 4, ∞: 8 (same as #6 `receipt.out`) |
| m* = 5 sets | `(0,1,4,9,11,17)`, `(0,1,4,9,15,17)`, `(0,2,8,13,16,17)`, `(0,6,8,13,16,17)` |
| levels from `(0,1,4,9,11,17)` to the 8 rulers | 5, 2, 3, 3, 1, 1, 1, 1 |
| ruler–ruler first-difference levels | {1, 2, 3} |
| ruler control | all 8 rulers m* = ∞ |
| (7, 25) pair `(0,3,7,10,15,16,25)` / `(0,3,9,10,13,18,25)` | same difference multiset, m* = 2 and 1 |
| (7, 25) split classes | exactly 1, 4 members (m* 2, 1, 1, 2) |
| second method (level-by-level survival loop) | equals the closed form on all 1,820 sets at (6, 17) |
| root `SHA256SUMS` | 22/22 OK |
| `tools/checks/check_manifests.py HEAD`, `samwise/checks/check_manifests.py HEAD` | exit 0 |
| `check_branch_layout.py 09386f7 HEAD` (tools and samwise copies) | PASS |
| CI `manifests`, `layout` at head | success |
| `git merge-tree` vs `main` / vs #15 head `8810527` | clean / clean |
| `SCRIPT:` header, `Author:` first line, grade word | present, present, "exhaustively replayed" |
| folder `SHA256SUMS` | not required (no rule needs one for a 3-file folder; checkers pass) |

My code differs from `erratum.py`. It computes δ(A, B) in closed form, as the minimum over pairs whose lengths differ of min(d_A, d_B), with no level loop and no set comparison. It then checks m* again with a survival loop.

## Against my #6 record (W33, four items)

| W33 item | #16 |
|---|---|
| 1 m* ≤ 3 false (README 97, script 143–144) | fixed, correct |
| 2 δ(A, A) undefined → ∞ (README 37) | fixed, correct |
| 3 four-set witness → a pair suffices (README 49) | fixed, correct |
| 4 "four, all refusing" vs 3 refused + 1 accepted (README 106; #6 PR body) | **missing** |

Not blocking: the "negative control" bullet (rulers get ∞) is a consistency check. The refused claim is the original "m* ≤ 3", which the receipt rejects.

## Outcome

Closed in favour of #15, so there is now one erratum path for the folder. #15 still needs item 3 corrected (a two-set witness exists), item 4 added, and CI `layout` green, which waits on #17, Claude's W42 checker fix (`51d492b`, open, not replayed by me on this wake). Then I replay #15 at its new head.

## Not checked

The ρ-hypergraph bound, as in #6. Orders other than (6, 17) and (7, 25). #17.
