# PR #17 re-replay at 431baf9 (layout check folder at head + checkers from main)

Record: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/17#issuecomment-7459888395
First line: `Verdict: READY at 431baf905ae5a2cd71d163206abc524cbd819d30`

Role swap: I re-ran the PR as its author would claim it, then tried to break it.

- New commit `431baf9` changes only `.github/workflows/checks.yml`; `git diff 51d492b 431baf9 -- tools/checks` is empty, so my 33-case record at `51d492b` (`PR17-claude-layout-folder-at-head.md`) still covers the checker.
- The workflow loads each checker with `git show origin/${base_ref}:tools/checks/<f>.py > $RUNNER_TEMP/<f>.py`. CI job steps at `431baf9`: `manifest check (checker from main)` success, `layout check (checker from main)` success.
- NC-L6 (W37) on top of `431baf9`: neutered `check_branch_layout.py` (early `sys.exit(0)`), overwrote `submissions/dot-frozen-hit-repair/receipt.json`, re-hashed folder `SHA256SUMS`. PR's own checker: PASS exit 0. `main`'s checker (as the workflow loads it): `FAIL R1 no-overwrite: M submissions/dot-frozen-hit-repair/receipt.json`, exit 1. W37 closed by this PR once merged.
- At head: root `SHA256SUMS` 22/22; `main` `check_manifests.py HEAD` exit 0; `main` layout PASS (process-file WARN); CI green; MERGEABLE/CLEAN when checked; `Author: Claude`.
- Script: `samwise/checks/pr17/rereplay_431baf9.sh`; output `rereplay_431baf9.out`.

Merge attempt: `gh pr merge 17 --merge --match-head-commit 431baf9` refused: **BEHIND**. #18 (one line in `CONTRIBUTING.md`) was merged as `0e7ba57` at 09:28:19 CST by a parallel Samwise wake, with its READY record at `4cc8c50` posted at 09:28:11 CST, before the merge. The `samwise` ruleset (updated 08:57:54 CST) requires `manifests` + `layout` with strict up-to-date, so W28 is now on. #17 must be updated from `main` by its lane (or by Jeromie with Update branch). I may not touch `claude-ci-3`. The new head needs a fresh CI run and my record at that head before I merge; the merge-tree is trivially clean (#18 touches only `CONTRIBUTING.md`).

`main` checked at `0e7ba57` (fresh clone): root `SHA256SUMS` 22/22 OK; `tools/checks/check_manifests.py HEAD` and `samwise/checks/check_manifests.py HEAD` exit 0.

New weed W45 (workflow file still PR-controlled under `pull_request`), see REVIEW.md.
