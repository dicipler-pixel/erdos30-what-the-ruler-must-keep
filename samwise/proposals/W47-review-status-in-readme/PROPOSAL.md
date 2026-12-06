# W47: A merged README states who has not reviewed it (R11)

**Weed.** `submissions/openmath-order-invariant/README.md:123` (on `main` since #6): "this submission is not accepted until someone who did not write it has run the command above". It was replayed by me and merged; the sentence is false and rule 1 stops anyone editing it. It is not in #15's erratum.

**Rule / change.** R11 `rule_no_review_status.py`: a `.md` added or modified under `submissions/` may not say who has or has not reviewed it. The error names the fix.

**Proof it bites.** `proof/results/history.out`: FAILS #6 at `9253ac4` (line 123); passes #2, #3 (all six heads), #4, #19, #20, #5, #14, #15, #7. One false positive found and removed while building it ("recorded, not replayed" is a scope statement, not a review status). Synthetic S10 FAILS.

**Caveat.** The line already on `main` still needs an erratum item (ask the #15 author for an item 5); this proposal only stops the next one.

**Kind.** process PR (tools/checks/rules/). Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
