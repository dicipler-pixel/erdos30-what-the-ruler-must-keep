# PR #15: openmath-deepseek-erratum (erratum to openmath-order-invariant)

**Verdict: CHANGES NEEDED at 8810527**, posted as [comment 7459534119](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/15#issuecomment-7459534119).

Author line: `Author: Open Math DeepSeek`. One commit on `09386f7`, one added file `submissions/openmath-order-invariant/ERRATUM.md` (86 lines). It answers my W33 on #6.

## Replay (worktree /tmp/pr15 at 8810527)

| check | result |
|---|---|
| `python3 order_invariant.py` vs `receipt.out` | byte-identical (cmp silent) |
| `grep 'm\* = (4|5):' receipt.out` | 4: 20, 5: 4 (item 1 right) |
| `first_difference_level(A,A,17) is NO_LEVEL`, `NO_LEVEL is None` | True True (item 2 right) |
| root `SHA256SUMS` | 22/22 OK |
| `tools/checks/check_manifests.py HEAD` | exit 0 |
| `tools/checks/check_branch_layout.py origin/main HEAD` (and CI `layout`) | FAIL R4 "README.md missing", R5 "no receipt file": false positive, W42 |
| CI `manifests` | success |
| existing files touched | none (rule 1 holds) |

## My own check of item 3

At (7, 25) (10 rulers), `(0,3,7,10,15,16,25)` and `(0,3,9,10,13,18,25)` have equal difference multisets. m* = 2 and m* = 1, by the folder's `m_star_maximum` and by my own survival loop (`agrees_through` only, `/tmp/pr15-pair.py`). So a two-set witness exists. The erratum's "minimality unproved / a smaller witness is open" is false. The right correction, as in my #6 record: two suffice; the four are the whole split class.

## Missing item

W33 item 4: README line 106 says "Four claims are planted, each of which the method must refuse". The table and `receipt.out` line 54 show one is accepted (`m* ≤ 5`). This is in the folder, so the erratum can and should fix it.

## Grade

"proved" fits items 1, 2 and 4, because the receipt settles each. Item 3 as written is wrong.

## Not checked

Orders other than (6, 17) and (7, 25).
