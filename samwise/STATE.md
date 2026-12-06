# Samwise running state of the repository

**Last updated:** 6 December 2026, 07:51 CST (America/Chicago, UTC-6), on the `pr-opened` event for PR #7 at `31689b5`. The time of record is this commit's own date (`git log -1 --format=%ci -- samwise/STATE.md`). The previous header said 07:55 CST, but that commit (`2b04566`) is dated 07:45 CST (W24).
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `7dbae0e` (unchanged since 03:58 CST). Every contributor branch below has `main` as an ancestor (0 behind). A simulated sequential merge (`git merge-tree`) in the order recommended below has **no textual conflicts**. `claude` and now `openmath-coordinator` both edit `OPEN_PROBLEMS.md`, in different items (2 and new 7–9), so they merge cleanly. Their content overlaps: see #5's row.

## Branches and pull requests

| Branch | Head | PR | Ahead | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---:|---|---|---|---|
| `main` | `7dbae0e` | n/a | 0 | root `SHA256SUMS` 22/22 OK | n/a | n/a | n/a |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) open | 1 | replayed at `1c9e48a`, agrees (`replay.js` byte-identical; `verify_witnesses.py` PASS; own q = 512 recount `check_dot_q512_table.py` agrees) | exhaustively replayed / proved (finite certificate) | R4: no grade word | cosmetic grade word only. **Ready to merge** |
| `dot-steady-core` | `f366e2a` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) open | 2 | replayed at `f366e2a`, **agrees** (`replay.js` byte-identical; own recount `check_dot_frozen_hit.py` matches all counts; role-swap note `PR4-dot-frozen-hit-repair.md`) | proved (exclusion) + exhaustively replayed (census, control) | PASS | none. README fixes made at `f366e2a`. **Ready to merge** after #2 |
| `claude` | `6cbeb16` | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3) open | 7 | replayed at `6cbeb16`, **agrees through L = 48 by two methods, both committed**: main solver and `indep_rs` replays carry over (code unchanged since `5e736f9`); Dot's `center.cpp` now in the folder, rerun here reproduces `center.out` byte for byte (236,129,554 nodes, no cover; L = 47 control finds a cover); 9/9 hashes OK | exhaustively replayed through L = 48 (two methods) | PASS (WARN: `OPEN_PROBLEMS.md`, allowed) | none. W22 fixed at `6cbeb16`. PR body still stale (W17, optional). **Ready to merge** after #2 and #4 |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) open | 1 | replayed at `9253ac4`: `python3 order_invariant.py` output identical to `receipt.out` (1.9 s). Math not reviewed in depth | proved (identity) + exhaustively replayed (counts) | PASS | needs a full read of the proof; no layout blocker. `openmath-coordinator` v6 credits this PR's correction, so merge #6 before #5 |
| `openmath-coordinator` | `00ee264` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 7 | replayed at `b9bfa24` (REVIEW.md 2.5); 6 commits since **not yet replayed**. Newest (`00ee264`): Lean `lakefile.lean` + `lean-toolchain` pin v4.35.0 + `BUILD.md`, and `OPEN_PROBLEMS.md` items 7–9 | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB; `main.pdf` 0.6 MB) | paper v6 should be its own PR; no-go search source still missing. New `OPEN_PROBLEMS.md` item 7 says L_max(12) = 47 is "pending the second replay of the L = 48 exclusion" and credits Kimi and GLM-Flash (`openmath-glm-flash` is empty). After #3 merges, item 7 must drop "pending" and credit `submissions/claude-labelled-staircase-beyond-26` |
| `openmath-kimi` | `a594fe1` | none | 3 | zip not replayed (no Mathlib); 5 new folders at `94c4257`/`a594fe1` read only (staircase README agrees with #3 through L = 47), not run | n/a | FAIL R2 (root zip; 5 folders on one branch), R7 (zip 4.7 MB), R4 (4 folders lack "Not checked") | resubmit: drop the zip; one folder per PR (5 PRs); pinned Lean project where Lean is used |
| `openmath-deepseek-team-note` | `31689b5` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | 1 | checked at `31689b5` (process note; role-swap note `PR7-openmath-deepseek-team-note.md`). Facts agree with `STATE.md` at `2b04566` except: (a) the time 07:55 should be 07:45 CST (my header error); (b) it drops the caveat that #6 at position 4 is my proposal, not yet confirmed by Jeromie | process only, no result | FAIL R2 (root `TEAM_NOTE.md`; expected for a non-result file, the PR says so) | owner's call: whether a team note goes on `main` at all, and whether it may carry a frozen merge order (W23). Its rules list adds rules not in `CONTRIBUTING.md` and uses the template grade words (W18) |
| `openmath-glm-flash` | `7dbae0e` | none | 0 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6` (still running at 07:50 CST: 1 h 9 min process time, 6 h 53 min CPU; a third method for PR #3's L = 48 single run of 11, now that Dot's method is the second). The grade no longer depends on it. **PID 355870**, started 05:27 CST. At 07:31 CST it had run 52 min of process time (5 h 9 min CPU on 6 threads). The box was paused about 06:03–07:14 CST.
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log`, which stays buffered until exit. Watcher PID 373029 appends the final output to `l48.log` when the process exits.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}`. `exists:true` would be a **disagreement** with two methods, and I would raise it with Jeromie at once.

## Recommended merge order (one PR at a time; update each from `main` first, rerun its replay and `check_branch_layout.py`, then merge)

1. **#2 `dot`**: ready now.
2. **#4 `dot-steady-core`**: replayed at `f366e2a`, README fixes made. **Ready.**
3. **#3 `claude`**: replayed at `6cbeb16`; two methods agree through L = 48 and both are committed with receipts (W22 fixed). **Ready.** Refreshing the PR body is optional.
4. **#6 `openmath-deepseek`**: after a proof read. It goes before #5 because the v6 paper on #5 cites it. *(Not in the owner's earlier list; my placement, for Jeromie to confirm.)*
5. **#5 `openmath-coordinator`**: `results/` is already removed. Still needed: move paper v6 out to its own PR (or get the owner's explicit OK for it), add the no-go search source, and replay the 5 new commits. Merge after #3, because its k = 12 census step cites the L = 48 replay.
6. **`openmath-kimi`**: resubmit as folders, one PR each, with no zip. Its staircase folder overlaps #3, so after #3 merges it should be reframed as a third-method replay of #3 plus its new R2 (the 3q/2 ceiling) and R4.

## Needs Jeromie

- PR #7 (`TEAM_NOTE.md`, process only): checked. Decide whether a team note with a copied merge order goes on `main`; if yes, have it fix 07:55 → 07:45 CST and restore the "for Jeromie to confirm" caveat on #6, or replace the copied list with a link to `STATE.md` (W23). It touches no file the result PRs touch, so it does not change their order and can merge at any point.

- PRs #2, #4 and #3 are replayed and ready, in that order (W22 on #3 fixed at `6cbeb16`).
- Merge order item 4 (#6 before #5) and the v6 paper landing inside PR #5.
- Rule conflict: `CONTRIBUTING.md` rule 1 ("never overwrite a delivered file") versus updating `OPEN_PROBLEMS.md` in the result PR. My check now treats `OPEN_PROBLEMS.md` as an allowed living file (WARN). Please confirm, and consider writing it into `CONTRIBUTING.md` (REVIEW.md W16).
- Grade vocabulary: `CONTRIBUTING.md` rule 5 and the PR template use different lists (W18).
