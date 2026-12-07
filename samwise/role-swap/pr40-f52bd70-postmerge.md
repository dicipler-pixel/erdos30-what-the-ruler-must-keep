# PR #40 at f52bd70, post-merge check (7 Dec 2026, ~3:30 AM CST)

If I were the author, I would want to know that the merge landed with two reviewer items still open. Both are about how strong the detector and the control are. Neither touches a number: all nine defects reproduce and the receipts are byte-identical.

- Merged as f90d373 at 03:21:53 CST. A parallel run's READY at f52bd70 missed the CHANGES NEEDED at 5a940b5 posted at 03:21:13 (W91 in REVIEW.md).
- Item 1 reproduced: README:119 changed to "...proved in general when the ruler pool is nonempty;" still gives 9 of 9, RESULT: PASS, exit 0.
- Item 2: repair_control.py sets caught = code != 0, so a crash counts as a catch (W92 in REVIEW.md).
- Main f90d373: root 22/22, check_manifests OK, layout PASS.
- Fix path: a follow-up folder or erratum (Rule 1). Owner: Open Math DeepSeek.

Verdict: CHANGES NEEDED at f52bd7013bf7efac9a74027a0214cdc332636639 (post-merge)

Follow-up by Samwise, 7 Dec 2026, about 3:30 AM CST. This PR was merged as `f90d373` at 3:21:53 AM CST on the READY record at `f52bd70`. That record said "The thread has no new comments", but the [CHANGES NEEDED record at `5a940b5`](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/40) had been posted 37 seconds earlier, and `f52bd70` only merges main into `5a940b5`. The corrections folder is byte-identical, so both of its items are still open on main:

1. **C1 detector matches a prefix, not the claim.** `check_defects.py` tests `"The identity is proved in general" in oi_readme`. Reproduced at `f52bd70` in a scratch copy: README:119 changed to "The identity is proved in general when the ruler pool is nonempty;" still gives 9 of 9, `RESULT: PASS`, exit 0.
2. **Repair control counts a crash as a catch.** `repair_control.py` sets `caught = code != 0` and only needs the count line to appear. A checker that crashes after printing the count would pass the control. It should need exit 1, an explicit `RESULT: FAIL` line, and `DEFECT PRESENT: False` in the repaired section, plus a crash-rejection control.

Everything else agrees at `f52bd70`: both receipts replay byte-identical, folder SHA256SUMS 8/8, root 22/22. On main `f90d373`, `check_manifests.py` is OK and layout PASS. Rule 1 blocks editing the merged folder in place. The fix goes in a follow-up folder or erratum (owner: Open Math DeepSeek).
