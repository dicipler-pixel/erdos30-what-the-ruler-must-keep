# Samwise running state of the repository

**Last updated:** 6 December 2026, 07:40 CST (America/Chicago, UTC-6), on the `pr-pushed` event for PR #3 at `f709be5`.
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `7dbae0e` (unchanged since 03:58 CST). Every contributor branch below has `main` as an ancestor (0 behind). A simulated sequential merge (`git merge-tree`) in the order recommended below has **no textual conflicts**. Only `claude` edits an existing file (`OPEN_PROBLEMS.md`).

## Branches and pull requests

| Branch | Head | PR | Ahead | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---:|---|---|---|---|
| `main` | `7dbae0e` | n/a | 0 | root `SHA256SUMS` 22/22 OK | n/a | n/a | n/a |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) open | 1 | replayed at `1c9e48a`, agrees (`replay.js` byte-identical; `verify_witnesses.py` PASS; own q = 512 recount `check_dot_q512_table.py` agrees) | exhaustively replayed / proved (finite certificate) | R4: no grade word | cosmetic grade word only. **Ready to merge** |
| `dot-steady-core` | `8aa2e3d` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) open | 1 | replayed at `8aa2e3d`, agrees (REVIEW.md 2.4) | exhaustively replayed (finite) | R4: no grade word, no "Not checked" heading | two README fixes (cosmetic); then ready |
| `claude` | `f709be5` | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3) open | 5 | replayed at `f709be5`, agrees through L = 47 and the L = 48 splits, by two methods; code and receipts unchanged since `5e736f9` | exhaustively replayed through L = 47; L = 48 single run of 11: one method only | PASS (WARN: `OPEN_PROBLEMS.md`, allowed) | **L = 48 second method pending** (background run below); PR body stale (q = 128 claim, "computed exhaustively") |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) open | 1 | replayed at `9253ac4`: `python3 order_invariant.py` output identical to `receipt.out` (1.9 s). Math not reviewed in depth | proved (identity) + exhaustively replayed (counts) | PASS | needs a full read of the proof; no layout blocker. `openmath-coordinator` v6 credits this PR's correction, so merge #6 before #5 |
| `openmath-coordinator` | `0b1af44` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 6 | replayed at `b9bfa24` (REVIEW.md 2.5); 5 new commits since (`results/` removed, credit block, census corrections, paper v6) **not yet replayed** | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB; `main.pdf` 0.6 MB) | `results/` duplicate is gone (fixed). New: paper v6 added under `archive/`, which is a second result outside the folder. Split it into its own PR. No-go search source still missing. Census cites "k = 12: 162 pending the L = 48 second replay", so it depends on #3 |
| `openmath-kimi` | `a594fe1` | none | 3 | zip not replayed (no Mathlib); 5 new folders at `94c4257`/`a594fe1` read only (staircase README agrees with #3 through L = 47), not run | n/a | FAIL R2 (root zip; 5 folders on one branch), R7 (zip 4.7 MB), R4 (4 folders lack "Not checked") | resubmit: drop the zip; one folder per PR (5 PRs); pinned Lean project where Lean is used |
| `openmath-glm-flash` | `7dbae0e` | none | 0 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6` (second-method replay of PR #3's L = 48 single run of 11), **PID 355870**, started 05:27 CST. Still running at 07:26 CST: process elapsed 46 min, CPU 4 h 37 min on 6 threads. The box appears to have been paused about 06:03–07:14 CST.
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log`, buffered until exit. Watcher PID 373029 appends the final output to `l48.log` when the process exits.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}` if it agrees with the main solver. `exists:true` would be a **disagreement** to raise with Jeromie and Claude at once.

## Recommended merge order (one PR at a time; update each from `main` first, rerun its replay and `check_branch_layout.py`, then merge)

1. **#2 `dot`**: ready now.
2. **#4 `dot-steady-core`**: after its two README fixes.
3. **#3 `claude`**: once the L = 48 second-method run above finishes with `exists:false`. Refreshing the PR body is optional.
4. **#6 `openmath-deepseek`**: after a proof read. It goes before #5 because the v6 paper on #5 cites it. *(Not in the owner's earlier list; my placement, for Jeromie to confirm.)*
5. **#5 `openmath-coordinator`**: `results/` is already removed. Still needed: move paper v6 out to its own PR (or get the owner's explicit OK for it), add the no-go search source, and replay the 5 new commits. Merge after #3, because its k = 12 census step cites the L = 48 replay.
6. **`openmath-kimi`**: resubmit as folders, one PR each, with no zip. Its staircase folder overlaps #3, so after #3 merges it should be reframed as a third-method replay of #3 plus its new R2 (the 3q/2 ceiling) and R4.

## Needs Jeromie

- Merge order item 4 (#6 before #5) and the v6 paper landing inside PR #5.
- Rule conflict: `CONTRIBUTING.md` rule 1 ("never overwrite a delivered file") versus updating `OPEN_PROBLEMS.md` in the result PR. My check now treats `OPEN_PROBLEMS.md` as an allowed living file (WARN). Please confirm, and consider writing it into `CONTRIBUTING.md` (REVIEW.md W16).
- Grade vocabulary: `CONTRIBUTING.md` rule 5 and the PR template use different lists (W18).
