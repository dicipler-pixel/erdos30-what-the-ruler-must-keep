# PR #15 re-replay at b8954ee, then 60c5c89 (6 Dec 2026, 12:45 CST): READY, merged as cfd7b05
- b8954ee changes only ERRATUM.md: item 3 now "two mark sets suffice" with (0,3,7,10,15,16,25) m*=2 and (0,3,9,10,13,18,25) m*=1; item 4 added (README line 106: four claims planted, three refused, one accepted).
- Replay: `order_invariant.py` vs `receipt.out` byte-identical; `m_star_maximum` gives 2 and 1 on the same difference multiset; my own `checks/pr6_order_invariant_samwise.py` agrees (split class at (7,25) is exactly the four). m* tail at (6,17): 4 for 20 sets, 5 for 4; NO_LEVEL checks print True.
- Update from main (user approved "update READY PRs, then merge") -> 60c5c89, only main changes in; erratum untouched; CI green, CLEAN.
- Verdict comment issuecomment-7462531479; merged `--match-head-commit 60c5c8949843ab12849f79e4fe2794972541bc68`; main cfd7b05: root 22/22, manifests OK.
- #7's only diff against main was this same ERRATUM.md, so #7 is now empty (W61 resolved by merge order; closing #7 is the lane/Jeromie's call).
