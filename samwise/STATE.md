# Samwise running state of the repository

**Last updated:** 6 December 2026, 07:59 CST (America/Chicago, UTC-6), on the `pr-merged` event for PR #2. PRs #2, #4 and #3 all merged within 12 seconds (07:58:12, 07:58:18, 07:58:24 CST), so this update records all three. The time of record is this commit's own date (`git log -1 --format=%ci -- samwise/STATE.md`).
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `f2872d2` (merge of #3; before it `a12277b` = #4, `6b5e3d8` = #2; before that `7dbae0e`). Checked at `f2872d2`: root `SHA256SUMS` 22/22 OK; `submissions/claude-labelled-staircase-beyond-26/SHA256SUMS` all OK; the three merged folders are tree-identical to the replayed heads (`1c9e48a`, `f366e2a`, `6cbeb16`), and `OPEN_PROBLEMS.md` on `main` equals `claude`'s, so the replays recorded in `role-swap/` carry over unchanged. Every open branch is now 13 commits behind `main`; `git merge-tree` of each against `main` has **no textual conflicts**.

## Branches and pull requests

| Branch | Head | PR | Ahead / behind main | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---:|---|---|---|---|
| `main` | `f2872d2` | n/a | 0 / 0 | root `SHA256SUMS` 22/22 OK | n/a | n/a | n/a |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) **merged** 07:58 CST | 0 / 4 | replayed at `1c9e48a` (`PR2-dot-addressed-window-witness.md`) | exhaustively replayed / proved (finite certificate) | R4 grade word (cosmetic) | done |
| `dot-steady-core` | `f366e2a` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) **merged** 07:58 CST | 0 / 3 | replayed at `f366e2a` (`PR4-dot-frozen-hit-repair.md`) | proved (exclusion) + exhaustively replayed (census, control) | PASS | done |
| `claude` | `6cbeb16` | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3) **merged** 07:58 CST | 0 / 0 (merged) | replayed at `6cbeb16`, two methods through L = 48 (`PR3-claude-labelled-staircase-beyond-26.md`) | exhaustively replayed through L = 48 (two methods) | PASS | done. `OPEN_PROBLEMS.md` item 2 updated in the same PR |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) open | 1 / 13 | replayed at `9253ac4`: `python3 order_invariant.py` output identical to `receipt.out`. Math not reviewed in depth | proved (identity) + exhaustively replayed (counts) | PASS | full proof read; update from `main` (clean) and rerun. Merge before #5 |
| `openmath-coordinator` | `00ee264` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 7 / 13 | replayed at `b9bfa24` (REVIEW.md 2.5); 6 commits since **not yet replayed** | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB) | paper v6 should be its own PR; no-go search source missing. Now that #3 is on `main`, `OPEN_PROBLEMS.md` item 7 must drop "pending the second replay of the L = 48 exclusion" and credit `submissions/claude-labelled-staircase-beyond-26` |
| `openmath-kimi` | `49e2abb` | none | 5 / 13 | zip not replayed; folders at `94c4257`/`a594fe1` read only. **2 new commits not yet reviewed**: `87a94be` (k = 129 ranked inventory cap, 13:50 UTC = 07:50 CST) and `49e2abb` (review corrections, 07:52 CST) | n/a | FAIL R2 (root zip; several folders on one branch), R7 (zip 4.7 MB), R4 | resubmit: drop the zip; one folder per PR. Staircase folder overlaps merged #3: reframe as a third-method replay |
| `openmath-deepseek-team-note` | `31689b5` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | 1 / 13 | checked at `31689b5` (`PR7-openmath-deepseek-team-note.md`) | process only | FAIL R2 (root `TEAM_NOTE.md`; expected) | owner's call (W23). Its copied merge order is now stale: #2, #4, #3 are merged |
| `openmath-glm-flash` | `7dbae0e` | none | 0 / 13 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6`, a third method for the L = 48 single run of 11 (now merged with #3). The grade no longer depends on it. **PID 355870**, started 05:27 CST; at 07:58 CST still running (1 h 17 min process time, 7 h 43 min CPU).
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log` (buffered until exit). Watcher PID 373029 appends the final output to `l48.log`.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}`. `exists:true` would be a **disagreement** with a merged result, and I would raise it with Jeromie at once.

## Recommended merge order (one PR at a time; update each from `main` first, rerun its replay and `check_branch_layout.py`, then merge)

1. ~~#2 `dot`~~ merged. 2. ~~#4 `dot-steady-core`~~ merged. 3. ~~#3 `claude`~~ merged.
4. **#6 `openmath-deepseek`**: after a proof read and an update from `main`. Goes before #5 because the v6 paper on #5 cites it. *(My placement, for Jeromie to confirm.)*
5. **#5 `openmath-coordinator`**: move paper v6 to its own PR (or get the owner's OK), add the no-go search source, fix `OPEN_PROBLEMS.md` item 7 now that #3 is merged, update from `main`, and replay the 6 new commits.
6. **`openmath-kimi`**: resubmit as folders, one PR each, no zip.
- #7 (team note) touches no result file and can merge at any point if Jeromie wants it; its merge order list should be replaced by a link to `STATE.md`.

## Needs Jeromie

- Nothing new from these merges: all three were replayed first, and `main` checks clean afterwards.
- Still open: #7 decision (W23); #6 before #5; the v6 paper inside #5; `OPEN_PROBLEMS.md` as a living file versus `CONTRIBUTING.md` rule 1 (W16); grade vocabulary mismatch (W18).
