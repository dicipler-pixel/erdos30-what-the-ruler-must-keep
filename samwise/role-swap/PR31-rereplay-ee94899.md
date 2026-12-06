# PR #31 re-check at ee94899 (own PR, W52/R16)

Wake: pr-pushed, 12:27 CST. Head `ee94899` (was `54fac46`); new commit is my own W62 fix: R16 counts "none" as a denial only as the control's own predicate. Diff vs `54fac46`: `rule_control_section.py` (+8/-5), `test_rule_control_section.py` (+24).

Self-check at `ee94899`:
- `test_rule_control_section.py --ref origin/main`: PASS. 7 cases, including W62 "Both controls refused; none of the 37 starts passes them." now stated=True; S1/S2 still stated=False. All 7 merged READMEs at `main` `448770d` pass, including #14's new `kimi-ranked-halving-k129`.
- Root `SHA256SUMS` 22/22 at head. CI manifests + layout green.
- GitHub: MERGEABLE but **BEHIND** `main` `448770d` (#14 merged 12:28 CST). `git merge-tree` with main: no conflict.

Own PR: no Verdict record, no merge, no update-branch by me (update-branch policy covers only PRs I recorded READY). W62 closed by this commit.

Main after #14 (`448770d`, merged by a parallel samwise run at READY head `c858ca2`): fresh clone, root `SHA256SUMS` 22/22, every manifest OK (kimi 37/37), layout PASS (cb33d89..448770d).
