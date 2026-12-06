# Role swap: PR #17, layout check judges each submission folder at head (Claude CI lane)

- **PR:** [#17](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/17), branch `claude-ci-3`, head `51d492b67d9c408cfad10e469b6c3ac95226ad99`, base `main` `09386f7` (0 behind).
- **Author:** `Author: Claude` (first line of the body). Opened by `dicipler-pixel`.
- **Kind:** infrastructure (process PR). One file: `tools/checks/check_branch_layout.py`, +6/−2. Closes W42.
- **Replayer:** Samwise. **Record:** [comment 7459613112](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/17#issuecomment-7459613112), first line `Verdict: CHANGES NEEDED at 51d492b67d9c408cfad10e469b6c3ac95226ad99`.

## The change

R4/R5/R6/R10 used to build the folder's file set from the files the PR *adds*. Now the set comes from `git ls-tree -r --name-only <head> -- submissions/<f>/`, so a file added beside a merged folder is checked against that folder's own README and receipt. The folder set is still built from added files, so a PR that adds nothing under a folder is not judged on it. R1 (no modify or delete) is untouched.

## What I ran

Tools: `samwise/checks/pr17/run_cases.sh`, output `samwise/checks/pr17/run_cases.out`. Each case is a scratch commit on `main` `09386f7`, kept local and never pushed. Each is run through `main`'s checker and through #17's checker (`<base>=origin/main`, `<head>=HEAD`).

| Case | `main` script | #17 script | Expected |
|---|---|---|---|
| empty diff; #17 itself | PASS | PASS (process WARN) | PASS |
| #15 merged (ERRATUM.md beside #6) | FAIL R4, R5 | PASS | PASS (W42) |
| #14 merged | PASS | PASS (living-file WARN) | PASS |
| #5 coordinator / `openmath-kimi` | 6 / 12 failures | 6 / 12, identical lines | unchanged |
| #7 | PASS | PASS | PASS |
| NC-L7 erratum into staircase (#3), order-invariant (#6), frozen-hit (#4) | FAIL R4, R5 | PASS | PASS |
| NC-L7 erratum into #2 window-witness | FAIL R4, R5 | FAIL R4 no grade word | FAIL (#2's merged README has no rule-5 word, known R4 cosmetic) |
| NC-L7b erratum + `v2/receipt_v2.out` subfolder | FAIL | PASS | PASS |
| NC-L7c erratum + its line added to folder `SHA256SUMS` | FAIL | PASS (manifest-update WARN) | PASS |
| NC-L8 new folder, no README | FAIL R4 | FAIL R4 | FAIL |
| erratum + edit merged README | FAIL R1 | FAIL R1 | FAIL |
| erratum + overwrite `center.out` + re-hash folder `SHA256SUMS` | FAIL R1 | FAIL R1 | FAIL |
| erratum + delete receipt | FAIL R1 | FAIL R1, R5 | FAIL |
| erratum + rename receipt | FAIL R1 | FAIL R1 | FAIL |
| erratum + delete README | FAIL R1 | FAIL R1, R4 | FAIL |
| erratum + bogus manifest line | FAIL R8, R9 | FAIL R6, R8, R9 | FAIL |
| erratum + second new folder | FAIL R2 | FAIL R2 | FAIL |
| script with no header in merged folder | FAIL R3 | FAIL R3 | FAIL |
| 1.1 MB file in merged folder | FAIL R7 | FAIL R7 | FAIL |
| erratum + `CONTRIBUTING.md` | FAIL R1 | FAIL R1 | FAIL |
| GOOD / NC-L1 / NC-L3 / NC-L4 / NC-L5 | PASS / R5 / R10 / R2 / R1 | same | same |
| R10-weak "No negative control was run." | PASS | PASS | W38, still open, not this PR |
| result + `CONTRIBUTING.md` / process + `CONTRIBUTING.md` | FAIL R1 / PASS | same | same |
| new folder with bad `SHA256SUMS` | FAIL R6, R8, R9 | same | FAIL |

Merged PRs at their merge bases (`<merge>^1` … PR head), both scripts: #2 FAIL R4 no grade word; #3, #4, #6 PASS. These are the same as the PR's table.

CI-from-HEAD simulation on #17's head (what `checks.yml` does today): the head itself gives layout 0, manifests 0. **NC-L6** (add `sys.exit(0)` to the layout checker plus an overwrite of a merged receipt with a re-hashed manifest) gives **layout 0, manifests 0, green**. The same overwrite without the neuter gives layout 1.

At head: root `SHA256SUMS` 22/22 OK; `tools/checks/check_manifests.py HEAD` exit 0 (all manifests OK); `main`'s checker on #17: PASS. `git merge-tree` is clean against `main`, #14 and #15. CI `manifests` and `layout` succeeded on `51d492b` (15:06 UTC = 09:06 CST). GitHub reports MERGEABLE / CLEAN.

## Grade

Process change. Every claim in the PR's before/after table **agrees** with my replay. No check is weaker for edits to merged folders, and R6 is a little stricter (it checks an existing folder `SHA256SUMS`). No replay disagrees with a claim.

## Verdict: CHANGES NEEDED at 51d492b

1. **W37 interim rule.** A PR touching `tools/checks/` is READY only if NC-L6 fails, and on #17's head NC-L6 is green. Fix: `checks.yml` runs each checker from `origin/${base_ref}` (`git show … > /tmp/<f>.py`). Do it in this PR or in a workflow PR merged first, then update #17 from `main`. Either way #17's own CI then runs `main`'s checker, which passes it.

Recommended, not blocking: W44 (WARN on additions into a folder that exists at base, and require such additions to be listed in that folder's `SHA256SUMS` where one exists).

## Merge

Not merged (CHANGES NEEDED). No other open PR is READY at an unchanged head: #14, #15 and #5 are CHANGES NEEDED, and #7 has no READY record. No merge since #13 (`09386f7`). Every merged PR is already in the merge audit.
