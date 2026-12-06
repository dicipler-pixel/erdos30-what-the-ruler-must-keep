# W51: Three grade vocabularies; R4 matches substrings (R15)

**Weed.** `CONTRIBUTING.md` rule 5 lists five words (proved, computed exhaustively, measured, recorded from another run, conjectured); the PR template, root `README.md`, `submissions/README.md` and `TEAM_NOTE.md` list four (proved / exhaustively replayed / measured / open); `check_branch_layout.py` R4 accepts a regex of both and `open` or `proved` **anywhere** in the README (so "improved" or "open problems" satisfies it). W18 has been open since 07:40.

**Rule / change.** R15 `rule_grade_line.py`: a README has a block opening with Grade / Scope and grade / Kind of claim that uses a label from the template's `Grade:` line (the single source) and none of the retired words.

**Proof it bites.** `proof/results/history.out`: FAILS `9eac104` and `5e736f9` ("Kind of claim: computed exhaustively"; the current R4 passes both) and #2 (R4 already failed it). Passes the other heads including #14 ("Scope / grade" block). Synthetic S9 FAILS while the current check PASSES it. The CONTRIBUTING wording itself is fixed by W56.

**Caveat.** Merge W56 first so the documents agree, then this rule.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
