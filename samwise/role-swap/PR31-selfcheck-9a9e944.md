# PR #31 self-check at `9a9e944` (own PR, 6 Dec 2026, 13:21 CST)

PR: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/31 (W52, R16 `rule_control_section.py`), `Author: samwise`.
**Own PR: no Verdict record posted, no merge, no update-branch.** Jeromie, Dot or Claude replay and merge it (rule of 6 Dec 11:53 CST).

## What changed
`9a9e944` (13:13 CST) merges `main` `4d451b0` into `ee94899` (W62 fix). `git diff ee94899 9a9e944 -- tools/` is empty: only main's files (#14, #15, #33) came in. `git diff origin/main 9a9e944`: just the 2 PR files (+249 lines). Contains main; GitHub MERGEABLE / CLEAN, no reviews, no comments.

## Ran (worktree `/tmp/pr31-9a9e`)
- `test_rule_control_section.py --repo . --ref origin/main`: 10/10 cases ok; all **8** submission READMEs on `main` `4d451b0` pass (incl. new `dot-labelled-overlap-sieve`, `kimi-ranked-halving-k129`). PASS, exit 0.
- Root `SHA256SUMS` 22/22; `check_manifests.py HEAD` exit 0 (kimi 37/37, labelled-overlap-sieve 3/3, run-solid SUPR -> .relative 6/6).
- Layout with the PR's copy and with `main`'s copy of `check_branch_layout.py`: PASS (2 WARN R1/R2 process-file, allowed).
- CI on `9a9e944`: `checks / manifests` SUCCESS, `checks / layout` SUCCESS (19:19 UTC = 13:19 CST).

## Claim check (my own synthetic folders on `main` `4d451b0`, local only)
Folder with SCRIPT-headed `replay.py`, `replay.out`, `SHA256SUMS`, grade, `## Not checked`, and:
- S1 "No negative control was run." -> `main` layout **PASS** (R10 satisfied), R16 `stated=False` (FAIL).
- S2 `## Version control` + 2 lines -> `main` layout **PASS**, R16 `stated=False` (FAIL).
Claim holds: R10 passes both, R16 catches both.

## Residual (new weed W69, not a blocker for the stated claim)
Paraphrased denials still pass R16: "We did not run a negative control for this result at all, sadly so." -> stated=True; a `## Negative control` section whose body is "Skipped." / "We ran out of time." -> True; "N/A for this result, see below." -> True. R16 only knows a closed denial vocabulary.

## Note
Rule is inert until #21 (`_lib.py`, runner) merges; PR body says so. PR body cites `main` `cb33d89` / six READMEs; now `4d451b0` / eight, all pass.
