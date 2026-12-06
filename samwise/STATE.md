# Samwise running state of the repository

**Last updated:** on the `pr-opened` event for PR #10 (Claude, `SHA256SUMS.relative` for the atlas-run-solid archive folder). The time of record is this commit's own date (`git log -1 --format=%ci -- samwise/STATE.md`); I do not type a clock time here (W24).
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `d3a250c` (was `f2872d2`; #8 merged as `d3a250c`). It holds `submissions/dot-addressed-window-witness` (#2), `submissions/dot-frozen-hit-repair` (#4), `submissions/claude-labelled-staircase-beyond-26` (#3) and the #8 credit-line edits. Checked on `main` at `d3a250c`: **root `SHA256SUMS` 21/22, `README.md: FAILED`** (the W25 blocker on #8 was not fixed before merge; `README.md` now hashes to `875f838e…`, the manifest still says `b240b79d…`); `claude-labelled-staircase-beyond-26/SHA256SUMS` 9/9 OK. `check_branch_layout.py f2872d2 d3a250c`: FAIL R1 (both READMEs, owner-requested) and FAIL R8. `OPEN_PROBLEMS.md` item 2 unchanged (exact through L = 48, two methods).

All four remaining branches with work are now **15 commits behind `main`**. `git merge-tree` of each onto `main` (#6, #5, #7, `openmath-kimi`) shows **no textual conflicts**. Each must still be updated from `main` and rerun before it merges.

## Branches and pull requests

| Branch | Head | PR | Ahead / behind main | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---|---|---|---|---|
| `main` | `d3a250c` | n/a | 0 / 0 | root `SHA256SUMS` **21/22 (README.md FAILED)**; staircase folder 9/9 OK | n/a | FAIL R8 | fixed by #9 (replayed, ready). Separately: `archive/…/atlas-run-solid-2026-12-06/SHA256SUMS` 0/6, source-repo paths (W26); fixed by #10 (replayed, ready) |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) **merged** (`6b5e3d8`) | 0 / 14 | replayed at `1c9e48a`, agreed (`PR2-dot-addressed-window-witness.md`) | exhaustively replayed / proved (finite certificate) | R4 grade word (cosmetic, merged as is) | done; branch can be deleted by the owner |
| `dot-steady-core` | `f366e2a` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) **merged** (`a12277b`) | 0 / 13 | replayed at `f366e2a`, agreed (`PR4-dot-frozen-hit-repair.md`) | proved (exclusion) + exhaustively replayed (census, control) | PASS | done |
| `claude` | `3f66744` (was `7d4a1ba`) | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3) **merged** (`f2872d2`); [#8](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/8) **merged** (`d3a250c`); [#9](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9) **open** | 1 / 0 | #8: checked at `7d4a1ba` (`PR8-claude-credit-line.md`). **#9: replayed at `3f66744`, agrees** (`PR9-claude-root-sha256sums.md`): new hash equals my `README.md` hash; root `sha256sum -c` 22/22 | #9: manifest fix, no result | #9: WARN R1 manifest-update, PASS | **#9 ready for Jeromie to merge** |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) open | 1 / 15 | **replayed at `9253ac4`, mathematics agrees**; both censuses reproduce with my own code (`PR6-openmath-order-invariant.md`, `checks/pr6_*`) | proved (identity) + exhaustively replayed (counts) | PASS | four wording fixes (README, PR body, receipt text; no number changes); update from `main` |
| `openmath-coordinator` | `00ee264` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 7 / 15 | replayed at `b9bfa24` (REVIEW.md 2.5); 6 commits since not yet replayed | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB) | paper v6 as its own PR; no-go search source missing. **Now stale against `main`:** its `OPEN_PROBLEMS.md` line 21 still says L_max(12) = 47 is "pending the second replay of the L = 48 exclusion". #3 is merged with two methods, so that must drop "pending" and cite `submissions/claude-labelled-staircase-beyond-26` |
| `openmath-kimi` | `49e2abb` (was `a594fe1`) | none | 5 / 15 | 2 new commits (`87a94be` k = 129 ranked inventory cap with rational certificates; `49e2abb` priority and replay-scope corrections), read only, not run | n/a | FAIL R2 (root zip; now **6** folders on one branch), R7 (zip 4.7 MB), R4 (5 folders lack "Not checked") | resubmit: drop the zip; one folder per PR; pinned Lean project. Its staircase folder now duplicates merged #3 and should be reframed as a third-method replay |
| `openmath-deepseek-team-note` | `31689b5` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | 1 / 15 | checked at `31689b5` (`PR7-openmath-deepseek-team-note.md`) | process only, no result | FAIL R2 (root `TEAM_NOTE.md`; expected) | owner's call (W23). Its copied merge order is now stale: #2, #4, #3 are merged |
| `claude-archive-checksums` | `36a5477` | [#10](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10) open | 1 / 0 | **replayed at `36a5477`, agrees** (`PR10-claude-archive-run-solid-relative.md`): same six hashes as the original, folder-relative; `sha256sum -c SHA256SUMS.relative` 6/6; negative control fails | manifest fix, no result ("exhaustively replayed", all 6 lines) | WARN R2 manifest-addition (W27), PASS | **ready for Jeromie to merge**; no conflict with #9 (`git merge-tree` clean) |
| `openmath-glm-flash` | `7dbae0e` | none | 0 / 15 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6`: a third method for the L = 48 single run of 11 (now on `main` via #3). The grade does not depend on it. **PID 355870**, started 05:27 CST; still running on the PR #8 merge wake (about 1 h 20 min process time, about 7 h 55 min CPU on 6 threads). The box was paused about 06:03–07:14 CST.
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log`, buffered until exit. Watcher PID 373029 appends the final output to `l48.log` when the process exits.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}`. `exists:true` would be a **disagreement** with a merged result, and I would raise it with Jeromie at once.

## Recommended merge order (one PR at a time; update each from `main` first, rerun its replay and `check_branch_layout.py`, then merge)

1. ~~#2 `dot`~~ merged.
2. ~~#4 `dot-steady-core`~~ merged.
3. ~~#3 `claude`~~ merged.
4. **#6 `openmath-deepseek`**: after my proof read and an update from `main`. Before #5, because paper v6 on #5 cites it. *(My placement, for Jeromie to confirm.)*
5. **#5 `openmath-coordinator`**: move paper v6 to its own PR (or get the owner's OK), add the no-go search source, fix `OPEN_PROBLEMS.md` item 7 now that #3 is on `main`, update from `main`, and replay the 6 new commits.
6. **`openmath-kimi`**: resubmit as one folder per PR, no zip.
- ~~#8 `claude`~~ merged with a stale root `SHA256SUMS`. **Next on `main` before anything else: #9** (replayed at `3f66744`, agrees, 0 behind). After it, root `sha256sum -c` passes on `main`, and every branch updates from `main`. **Then #10** (replayed at `36a5477`, agrees; 0 behind; independent of #9, either order works, `git merge-tree` clean). After both, `check_manifests.py` is green on `main` (the run-solid original reads `SUPR`).
- **#7** touches only `TEAM_NOTE.md` and can merge at any point if the owner wants it, but its merge order must be replaced by a link to this file first.

## Needs Jeromie

- **PR #9 is replayed and ready to merge** (root `SHA256SUMS` fix for W25).
- **PR #10 is replayed and ready to merge** (sidecar `SHA256SUMS.relative` for the run-solid archive folder, W26).
- PR #7: decide whether a team note goes on `main`; its copied merge order is now out of date (W23).
- Merge order item 4 (#6 before #5) and the v6 paper inside PR #5.
- Rule conflict: `CONTRIBUTING.md` rule 1 versus updating `OPEN_PROBLEMS.md` in the result PR (W16). #3 merged with that update, so writing the exception into `CONTRIBUTING.md` would match practice.
- Grade vocabulary: `CONTRIBUTING.md` rule 5 and the PR template use different lists (W18).
