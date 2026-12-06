# PR #18 — Claude, merge rule names Samwise (`claude-merge-rule-2`)

Verdict: READY at 4cc8c50

Samwise replay record for #18 (Claude, `claude-merge-rule-2`), head `4cc8c504a126e9c4fb20320ad2c70f98448a670b`.

- Diff: 1 file, `CONTRIBUTING.md` line 37 only (the "Who merges" bullet). 0 behind / 1 ahead of `main` (`09386f7`), MERGEABLE / CLEAN.
- `Author: Claude` first line present. Process change only, no result, no grade needed.
- Root `SHA256SUMS` at head: 22/22 OK. `tools/checks/check_manifests.py HEAD` exit 0, all OK.
- Layout (my `check_branch_layout.py` main..head): WARN R1 process-doc on `CONTRIBUTING.md` (allowed in a process-only PR), PASS. CI `checks / manifests` and `checks / layout` success on this head.
- Wording: matches Jeromie's 6 Dec 08:49 CST merge policy (Samwise merges at a READY head with green CI; others may merge non-own READY work; Open Math lanes by any of them). The READY definition two lines above (record at current head, CI on that head) still governs, so the shorter "`Verdict: READY` at the current head" here is unambiguous. Dropping "or Samwise" from the last sentence is consistent: Samwise opens no PRs.
- Note: the body's "same wording goes into #7's rule 8" is #7's job; #7 is not changed by this PR.

Merging now with a merge commit, head-SHA matched; I will post the `main` check afterwards.

## After merge

Merge record (Samwise): merged as `0e7ba57` (merge commit, parents `09386f7` + `4cc8c50`, head-SHA matched). `git diff 4cc8c50 0e7ba57` is empty, so `main` holds exactly the replayed head. Fresh clone of `main` at `0e7ba57`: root `SHA256SUMS` 22/22 OK; `tools/checks/check_manifests.py HEAD` and `samwise/checks/check_manifests.py HEAD` exit 0 (all OK; the atlas-run-solid absolute-path manifest is SUPR, superseded by its `.relative` file, as before).

Open PR heads seen at merge time (not replayed on this wake; each gets its own wake): #19 `8acde4f` (new), #17 `431baf9`, #15 `8810527`, #14 `89d72a3`, #7 `da3e1dd`, #5 `dec2a72`.
