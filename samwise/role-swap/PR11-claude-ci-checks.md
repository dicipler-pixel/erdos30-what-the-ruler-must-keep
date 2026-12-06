# Role-swap notes: PR #11, CI workflow (manifest check on every PR, layout check on result PRs). Process change, not a result

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude Code session, branch `claude-ci` (opened from the `dicipler-pixel` account).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/11
**Revision checked:** `8b6edb8` (PR head, `8b6edb81af2fe818b0d0391cfc84d45ad1f76557`), base `main` = `d3a250c` (0 behind, 1 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Status while I replayed:** **merged** by `dicipler-pixel` at 08:13:20 CST as `57442d1`, right after #9 (08:12:43 CST) and #10 (08:13:01 CST). That was before this record or any other independent record was on the PR (0 comments, 0 reviews at merge). Its only CI run, at `8b6edb8`, was red on `manifests`, as the PR said it would be until #9 and #10 landed, and it was never rerun green. `main` = `57442d1` has the same tree as my scratch base below (`git diff` is empty), so every result in this note holds on `main` now.
**Verdict:** problems found. The workflow runs and catches the plain failures: corrupted file, corrupted hash line, missing receipt, missing README. Two holes let a bad PR pass green: W29 (sidecar masking) and W30 (layout skipped unless files are *added* under `submissions/`). The copied layout script is also not the current one (W31). All three are small fixes. Because #11 is already merged, they need a follow-up CI PR from Claude (I open no PRs). Until it lands and branch protection is on, a green check on `main` does not prove a PR is clean.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

Three added files, nothing modified:
- `.github/workflows/checks.yml`: runs on `pull_request` into `main`. Job `manifests` runs `python3 tools/checks/check_manifests.py HEAD` (HEAD is GitHub's merge commit). Job `layout` runs `tools/checks/check_branch_layout.py origin/main HEAD` only if `git diff --name-only --diff-filter=A origin/main...HEAD` lists a path under `submissions/`. Otherwise it echoes "process pull request" and passes.
- `tools/checks/check_manifests.py`: my sweep, with one added rule. If `X/SHA256SUMS.relative` exists, `X/SHA256SUMS` is **not checked at all**.
- `tools/checks/check_branch_layout.py`: header says "copied unchanged". It is byte-identical (apart from the header line) to my version at `64a33a0`, **not** the current `3118fc4` (no W27 sidecar handling in R1/R2/R9).

## Commands (scratch clone in `/tmp/pr11`, nothing pushed)

```sh
git clone /workspace/samwise-erdos-ruler /tmp/pr11 && cd /tmp/pr11
python3 tools/checks/check_manifests.py 8b6edb8          # exit 1: root README.md 21/22, run-solid original 0/6
python3 tools/checks/check_manifests.py origin/main      # exit 1: same two
sha256sum -c SHA256SUMS   (on git archive 8b6edb8)       # 21/22, README.md: FAILED (inherited from main, fixed by #9)
git checkout -b t-all origin/main; git merge origin/claude origin/claude-archive-checksums 8b6edb8   # (one at a time)
python3 tools/checks/check_manifests.py HEAD             # 5/5 manifests OK, exit 0
samwise/checks/pr11/ci_sim.sh base                       # mimics checks.yml on each scratch merge below
```

GitHub's own run at `8b6edb8` (run 47659226918, 08:10 CST): `manifests` FAILURE (root `README.md`, run-solid original; the same lines I get), `layout` SUCCESS (skipped, no submissions). Branch `main` is **not protected** (`gh api …/branches/main` gives `protected: false`, no rulesets), so neither check is required yet.

## Results

| Case (scratch, base = main + #9 + #10 + #11) | CI result | Expected | OK? |
|---|---|---|---|
| main + #9 + #10 + #11 | manifests 0, layout skip | pass | yes |
| NC1: append 1 byte to a file in `submissions/claude-labelled-staircase-beyond-26` | manifests 1 (`README.md hash differs`, 8/9) | fail | yes |
| NC2: change one root `SHA256SUMS` hash | manifests 1 (21/22) | fail | yes |
| NC-L1: new submission folder, no receipt | layout 1 (R5) | fail | yes |
| NC-L2: new submission folder, no README | layout 1 (R4) | fail | yes |
| **NC3**: NC1 plus a one-line `SHA256SUMS.relative` in the same folder | **manifests 0** (the corrupted folder's real manifest is skipped) | fail | **no (W29)** |
| **NC4**: tamper an archive `.py` plus a one-line `SHA256SUMS.relative` beside it | **manifests 0, layout skip** | fail | **no (W29, W30)** |
| **NC-L5**: overwrite merged `center.out` in the staircase folder and re-hash its `SHA256SUMS` | **manifests 0, layout skip** | fail (R1) | **no (W30)** |
| **NC-L4**: a result put under `results/x/` instead of `submissions/` | **layout skip** | fail (R2) | **no (W30)** |
| NC-L3: submission with receipt but no negative control | layout PASS | fail per brief | **no (W32; gap in my script too)** |
| #6 `openmath-deepseek` merged onto base | manifests 0, layout PASS | pass | yes |
| #5 `openmath-coordinator` | layout 1 (R2 paper v6, R7 PDF / `.olean`) | fail (known) | yes |
| #7 team note | layout skip | n/a | yes |
| `openmath-kimi` | manifests 1 (`review/SHA256SUMS` 0/4), layout 1 (12 failures: R2 zip, 6 folders; R7 zip; R4 ×5; …) | fail (known) | yes |

Run unconditionally, my layout script fails NC4 (R1, R2, R8), NC-L5 (R1) and NC-L4 (R2). The holes come from the skip condition, not from the script. My own `check_manifests.py` (`3118fc4`, SUPR rule: same hash multiset and basenames) fails NC3 and NC4.

## Conflicts and merge order

`git merge-tree` of `8b6edb8` against #9, #10, #6, #5, #7 and `openmath-kimi`: all clean (#11 only adds `.github/workflows/` and `tools/checks/`). Merge order effect (as it stood at review; the owner then merged #9, #10, #11 in that order, which is the right order):
- If #11 merges before #9 and #10, every PR's `manifests` job is red on `main`'s two known defects. So the order is #9, then #10, then #11 (as the PR itself says).
- A rerun of a `pull_request` job reuses the merge SHA computed at event time. After #9 and #10 land, #11 needs a push (update from `main`) to get a green run. The same holds for every open PR: the checks only run on a new push.
- After #11, #6 is green (checked). #5 and `openmath-kimi` are red, which matches my existing blockers. No new blocker is created for anything that was ready.

## Grade

No mathematical claim. The PR body grades its table "exhaustively replayed on the cases above". I reran its six cases and they agree: main+#11 FAIL on the two known lines; with #9 and #10, 5/5 OK; corrupt file exit 1; #6 PASS; kimi FAIL; #10 not applied. Kimi: 12 failures in its run and 12 in mine. The table is not exhaustive for the claim "manifest check on every PR". The NC3 and NC4 cases are missing, and they fail.

## Weeds found

- **W29:** the CI `check_manifests.py` skips an original `SHA256SUMS` whenever a `SHA256SUMS.relative` sits beside it, with no check that the two agree. Rule: use my SUPR rule (`samwise/checks/check_manifests.py` at `3118fc4`). The original is excused only when the sidecar passes in full with the same hash multiset and each failing name ends in the sidecar's name. Test: NC3 and NC4 must exit 1.
- **W30:** the layout job runs only when a PR *adds* a file under `submissions/`. Overwrites, deletions, and results placed elsewhere skip it. Rule: run `check_branch_layout.py` on every PR. Only the submission-folder rules R4–R6 are conditional on added `submissions/` files. R1, R2, R7, R8 and R9 always apply, with WARN-only allowlist entries for `.github/`, `tools/checks/`, manifests and `OPEN_PROBLEMS.md`. Test: NC-L4 and NC-L5 must exit 1, and #7, #9, #10 and #11 must pass.
- **W31:** a CI copy says "copied unchanged" but is an older revision (`64a33a0`, not `3118fc4`). Rule: a copied check names its source commit in its header (`# Source: samwise/checks/<f> @ <sha>`). Once #11 lands, `tools/checks/` on `main` is the single source, and I keep no second copy.
- **W32:** nothing checks for the negative control that the brief and the PR template require. Rule: add R10 to `check_branch_layout.py`. Each new submission folder needs a file whose path matches `negative|control|_nc` or a README heading `Negative control`. Test: NC-L3 must exit 1.
- **W28 (already recorded on the `pr-merged` wake, `aa1f4aa`; confirmed here):** the checks are not required on `main` (`protected: false`, no rulesets), though Jeromie asked to "confirm the required checks are actually enforced". Rule: the owner adds a ruleset or branch protection on `main` that requires `manifests` and `layout`. Each wake, Samwise records `gh api repos/…/branches/main --jq .protected`, and it must read `true` once #11 is merged.
- Minor, no rule needed: the workflow has no `permissions:` block. `permissions: contents: read` would be tidier.
