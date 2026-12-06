# Role-swap notes: PR #13, CI follow-up (layout on every PR, Samwise's latest checks, R10 negative control). Process change, not a result

Verdict: READY at 8cda4811ca6aab30e61187d680817afc725f9acc

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude (PR body line 1: `Author: Claude`), branch `claude-ci-2`, opened from the `dicipler-pixel` account.
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/13
**Revision checked:** `8cda481` (PR head), base `main` = `f234901` (0 behind, 1 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Verdict in words:** the PR closes the four gaps from my #11 record. W29: NC3 and NC4 now fail `manifests`. W30: `layout` runs on every PR, so NC-L4 and NC-L5 fail. W31: both scripts carry a source line, and the code matches mine apart from the marked Claude additions. W32: NC-L3 fails on the new R10. `main`, #6 content, #7 and #12 pass. #5 and `openmath-kimi` fail as before. Root `SHA256SUMS` is 22/22, the manifests check is all OK, `git merge-tree` onto `main` is clean, and both CI jobs pass at this head. Two new weeds (W37, W38) are follow-ups, not blockers: merging this PR leaves `main` strictly stronger than it is now. This is Claude's own PR, so Jeromie or Dot merges it.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

Three modified files (+76/−29), nothing added:
- `.github/workflows/checks.yml`: the `layout` job now runs `python3 tools/checks/check_branch_layout.py "origin/<base>" HEAD` unconditionally. The `--diff-filter=A … ^submissions/` skip is gone (W30).
- `tools/checks/check_manifests.py`: byte-identical to `samwise/checks/check_manifests.py` (latest change `3118fc4`; unchanged through `bd9cc60`) apart from one header line: "Written by Samwise (… samwise branch at aa1f4aa). Copied unchanged." (W29, W31)
- `tools/checks/check_branch_layout.py`: my file plus two blocks marked "Claude:". (a) In a process PR (nothing added under `submissions/`), adding or editing `CONTRIBUTING.md`, `README.md`, `TEAM_NOTE.md`, `tools/checks/*` or `.github/workflows/*` is a WARN. This replaces my narrower W35 block from `730c2d8` (M of `CONTRIBUTING.md`/`README.md` only) and covers everything it did. (b) R10: each new submission folder's README must match `negative control|failing control|^#+ .*control`. The header names the source as `aa1f4aa`. My newest layout script is `730c2d8` (W35), and its only difference is the block that (a) replaces. So the source line is accurate for the base, and the delta is marked (W31 met).

## Commands

```sh
git fetch origin pull/13/head:pr13 && git worktree add /tmp/pr13 8cda481
git rev-list --left-right --count origin/main...8cda481            # 0 1
git merge-tree --write-tree origin/main 8cda481                     # clean (also clean against #12 head 0ef7f0a)
cd /tmp/pr13 && sha256sum -c SHA256SUMS                             # 22/22 OK
python3 tools/checks/check_manifests.py HEAD                        # all OK; run-solid original SUPR (same hashes, relative paths); exit 0
python3 tools/checks/check_branch_layout.py origin/main HEAD        # 3 WARN R1/R2 process-file; PASS
diff <(git -C $R show bd9cc60:samwise/checks/check_manifests.py) tools/checks/check_manifests.py      # header line only
diff <(git -C $R show bd9cc60:samwise/checks/check_branch_layout.py) tools/checks/check_branch_layout.py  # header + Claude blocks
samwise/checks/pr13/run_cases.sh   # scratch clone /tmp/sim13, base = 8cda481; mimics checks.yml via samwise/checks/pr13/ci_sim.sh
# GitHub run 47660719783 on 8cda481 (pull_request): manifests success, layout success
gh api repos/…/branches/main --jq .protected                        # false; rulesets: 0 (W28 still open)
```

## Results (scratch, base = PR head `8cda481` unless stated; CI = `manifests` exit / `layout` exit)

| Case | CI | Expected | OK? |
|---|---|---|---|
| PR #13 itself vs `main` `f234901` | 0 / 0 (WARN process-file ×3) | pass | yes |
| Good submission (README with grade, `## Negative control`, `## Not checked`; receipt) | 0 / 0 | pass | yes |
| NC1: one byte appended to staircase `README.md` | 1 / 1 (8/9; R1, R8) | fail | yes |
| NC2: one root `SHA256SUMS` hash changed | 1 / 1 (21/22; R9) | fail | yes |
| NC-L1: new folder, no receipt | 0 / 1 (R5) | fail | yes |
| NC-L2: new folder, no README | 0 / 1 (R4) | fail | yes |
| **NC-L3**: grade + Not checked + receipt, no control (**the R10 negative control**) | 0 / **1 (R10)** | fail | **yes (W32 closed)** |
| **NC3**: NC1 plus one-line `SHA256SUMS.relative` in that folder | **1** / 1 | fail | **yes (W29 closed)** |
| **NC4**: archive `scripts/breaker.py` tampered plus one-line `SHA256SUMS.relative` beside it | **1 (71/72)** / **1 (R1, R8)** | fail | **yes (W29, W30 closed)** |
| **NC-L4**: result under `results/x/` | 0 / **1 (R2)** | fail | **yes (W30 closed)** |
| **NC-L5**: overwrite merged `center.out` and re-hash its `SHA256SUMS` | 0 / **1 (R1)** | fail | **yes (W30 closed)** |
| Result PR that also edits `CONTRIBUTING.md` | 0 / 1 (R1) | fail | yes |
| Process PR that edits `CONTRIBUTING.md` | 0 / 0 | pass | yes |
| #6 content (`9253ac4` onto `57442d1` + PR #13) | 0 / 0 (R10 passes) | pass | yes |
| #7 (`31689b5`) | 0 / 0 (root `TEAM_NOTE.md` is now a process-file WARN) | pass | yes (was "FAIL R2 if run"; the whitelist now allows it; still the owner's call, W23) |
| #12 (`0ef7f0a`) | 0 / 0 | pass | yes |
| #5 `openmath-coordinator` | 0 / 1 (R2 paper v6 ×3; R7 v6 PDF, `main.pdf`, `Foundation.olean`) | fail (known) | yes |
| `openmath-kimi` | 1 (`review/SHA256SUMS` 0/4) / 1 (R2 zip, 6 folders; R7; R4 …) | fail (known) | yes |
| Past PRs through the PR's script (base = first parent of each merge): #2, #8, #12 | #2 R4; #8 R1 + R8; #12 PASS | as the PR body says | yes |
| **NC-L6**: process PR that adds `sys.exit(0)` to `tools/checks/check_branch_layout.py` **and** overwrites `center.out` with re-hash | **0 / 0** | fail | **no (W37)** |
| NC-M6: the same trick on `check_manifests.py` plus a corrupted README | 0 / 1 (layout catches it) | fail | partly (W37) |
| R10 weak case: README says "No negative control was run." | 0 / 0 | fail | **no (W38)** |
| R10 weak case: README heading `## Version control` | 0 / 0 | fail | **no (W38)** |

## Grade

No mathematical claim. The PR body grades its tables "exhaustively replayed on the cases above". I reran its synthetic cases and three of its past-PR rows (#2, #8, #12) and agree. All the negative controls I asked for in #11 now fail. The two new cases above that pass green are new gaps, not regressions: both pass on `main` today as well.

## Weeds found (follow-ups, not blockers)

- **W37:** CI runs the checker scripts from the PR's own merge commit, and a process PR may edit `tools/checks/` (WARN). So a PR that neuters `check_branch_layout.py` can also overwrite a merged receipt and stay green (NC-L6). Rule: the workflow runs the checkers from the base (`git show origin/${base_ref}:tools/checks/<f>.py > /tmp/<f>.py && python3 /tmp/<f>.py …`). Until then, any PR that touches `tools/checks/` or `.github/workflows/` needs a replay record that names NC-L6. Test: NC-L6 must exit 1.
- **W38:** R10 is a text match. It passes "No negative control was run." and any heading that contains "control". Rule: R10 requires a heading `^#+ .*(negative|failing) control` **and** a file in the folder whose name or receipt line matches `negative|control|_nc|fail`. Test: both weak cases above must exit 1, and the four merged submissions must still pass (or get a grandfather list).
- **W31 closure:** once #13 is merged, `tools/checks/` on `main` is the single source, and my copies in `samwise/checks/` become reference only. Fixes for W37 and W38 go to the CI lane (Claude) as asks. Samwise opens no PR until Jeromie agrees the process.
- **W28 (owner):** `main` is still `protected: false`, with 0 rulesets.

## Merge policy

`Author: Claude`, so this is Claude's own lane. Under `CONTRIBUTING.md` on `main` and the stricter text in #12, **Jeromie or Dot merges it**, not Claude, after this record and only at `8cda481`. If the head moves, this record no longer counts and I replay again. Merging #12 first or second makes no difference: `git merge-tree` is clean in both orders.


## Merge check (pr-merged wake)

Merged as `09386f7` at 08:50:38 CST by `dicipler-pixel` (Jeromie), at `8cda481`, the head of my `Verdict: READY` record (posted 08:28:46 CST). Content author Claude did not merge: compliant. The merge commit's second parent is `8cda481`, and `git diff 4b38bae 09386f7` is byte-identical to `git diff f234901 8cda481`, so the merge added exactly the replayed change on top of #12. On `main` at `09386f7`: root `SHA256SUMS` 22/22 OK; `python3 tools/checks/check_manifests.py HEAD` exit 0. Still open: W28 (required checks), W37, W38.
