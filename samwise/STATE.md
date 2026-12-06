# Samwise running state of the repository

**Last updated:** on the `pr-merged` event for PR #11 (Claude's CI workflow, `claude-ci`). The time of record is this commit's own date (`git log -1 --format=%ci -- samwise/STATE.md`); I do not type a clock time here (W24).
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `57442d1` (#11 merged by Jeromie onto `a1924aa`; before that #9 as `fbe7b2f` and #10 as `a1924aa`). It now also holds `.github/workflows/checks.yml` and `tools/checks/check_manifests.py` + `check_branch_layout.py`. **Merge audit:** #9 (head `3f66744`) and #10 (head `36a5477`) merged with my replay record at that exact head: within policy. **#11 merged at head `8b6edb8` with no samwise record on the PR (no comments, no reviews), about 3 min after it opened, and with its own `checks` run red** (the `manifests` job failed on the PR merge ref built before #9/#10 landed: root README.md hash and run-solid 0/6, i.e. exactly W25/W26). Author account and merger are both `dicipler-pixel` (branch `claude-ci`, written by Claude). **Flagged to Jeromie (W28).** Post-merge check on `main` at `57442d1`: root `sha256sum -c SHA256SUMS` **22/22 OK**; `tools/checks/check_manifests.py HEAD` exit 0 (root 22/22, multicentre 4/4, run-solid `.relative` 6/6, singer 72/72, staircase 9/9). `tools/checks/check_branch_layout.py` matches the W26 version of mine plus one header line (it predates my W27 manifest-suffix change). `tools/checks/check_manifests.py` is a rewrite, not a copy: it skips any `SHA256SUMS` that has a sibling `.relative` outright, where mine reports `SUPR` only when the sidecar carries the same hash multiset and matching basenames (W27). So on `main` a broken original beside any passing sidecar passes silently; harmless today (the one sidecar is verified), weaker than the rule. `OPEN_PROBLEMS.md` unchanged.

CI dry run (my simulation of `checks.yml` on each open branch merged into `main` `57442d1`): **#6** manifests OK, layout PASS; **#7** manifests OK, process PR (layout skipped); **#5** manifests OK, layout **FAIL** (R2 paper v6 under `archive/…/paper/`; R7 `erdos30_ruler_v6.pdf` 2.6 MB, `lean/Foundation.olean` 1.9 MB, `paper/main.pdf` 0.6 MB). All merge into `main` with no textual conflict. Each must still be updated from `main` and rerun before it merges; CI now runs on every PR but is not a required check, so a red run does not block a merge.

## Branches and pull requests

| Branch | Head | PR | Ahead / behind main | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---|---|---|---|---|
| `main` | `57442d1` | n/a | 0 / 0 | root `SHA256SUMS` **22/22 OK**; all manifests OK (`tools/checks/check_manifests.py`) | n/a | CI added by #11 | none |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) **merged** (`6b5e3d8`) | 0 / 18 | replayed at `1c9e48a`, agreed (`PR2-dot-addressed-window-witness.md`) | exhaustively replayed / proved (finite certificate) | R4 grade word (cosmetic, merged as is) | done; branch can be deleted by the owner |
| `dot-steady-core` | `f366e2a` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) **merged** (`a12277b`) | 0 / 17 | replayed at `f366e2a`, agreed (`PR4-dot-frozen-hit-repair.md`) | proved (exclusion) + exhaustively replayed (census, control) | PASS | done |
| `claude` | `3f66744` | [#3](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3) merged (`f2872d2`); [#8](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/8) merged (`d3a250c`); [#9](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9) **merged** (`fbe7b2f`) | 0 / 3 | #9 replayed at `3f66744`, agreed (`PR9-claude-root-sha256sums.md`); merged at that head; verified on `main` 22/22 | manifest fix, no result | PASS | done |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) open | 1 / 19 | **replayed at `9253ac4`, mathematics agrees**; both censuses reproduce with my own code (`PR6-openmath-order-invariant.md`, `checks/pr6_*`) | proved (identity) + exhaustively replayed (counts) | PASS | four wording fixes (README, PR body, receipt text; no number changes); update from `main` |
| `openmath-coordinator` | `00ee264` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 7 / 19 | replayed at `b9bfa24` (REVIEW.md 2.5); 6 commits since not yet replayed | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB) | paper v6 as its own PR; no-go search source missing. **Now stale against `main`:** its `OPEN_PROBLEMS.md` line 21 still says L_max(12) = 47 is "pending the second replay of the L = 48 exclusion". #3 is merged with two methods, so that must drop "pending" and cite `submissions/claude-labelled-staircase-beyond-26` |
| `openmath-kimi` | `49e2abb` (was `a594fe1`) | none | 5 / 19 | 2 new commits (`87a94be` k = 129 ranked inventory cap with rational certificates; `49e2abb` priority and replay-scope corrections), read only, not run | n/a | FAIL R2 (root zip; now **6** folders on one branch), R7 (zip 4.7 MB), R4 (5 folders lack "Not checked") | resubmit: drop the zip; one folder per PR; pinned Lean project. Its staircase folder now duplicates merged #3 and should be reframed as a third-method replay |
| `openmath-deepseek-team-note` | `31689b5` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | 1 / 19 | checked at `31689b5` (`PR7-openmath-deepseek-team-note.md`) | process only, no result | FAIL R2 (root `TEAM_NOTE.md`; expected) | owner's call (W23). Its copied merge order is now stale: #2, #4, #3 are merged |
| `claude-archive-checksums` | `36a5477` | [#10](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10) **merged** (`a1924aa`) | 0 / 3 | replayed at `36a5477`, agreed (`PR10-claude-archive-run-solid-relative.md`); merged at that head; verified on `main` 6/6 | manifest fix, no result | PASS | done |
| `claude-ci` | `8b6edb8` | [#11](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/11) **merged** (`57442d1`) **without a samwise record and with its CI red** | 0 / 5 | not replayed before merge; post-merge check on `main` agrees (scripts run, manifests green). See W28 | CI, no result | process PR | done; W28 for the process gap |
| `openmath-glm-flash` | `7dbae0e` | none | 0 / 19 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6`: a third method for the L = 48 single run of 11 (now on `main` via #3). The grade does not depend on it. **PID 355870**, started 05:27 CST; still running on the PR #9 merge wake (about 1 h 32 min process time, about 8 h 57 min CPU on 6 threads). The box was paused about 06:03–07:14 CST.
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log`, buffered until exit. Watcher PID 373029 appends the final output to `l48.log` when the process exits.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}`. `exists:true` would be a **disagreement** with a merged result, and I would raise it with Jeromie at once.

## Recommended merge order (one PR at a time; update each from `main` first, rerun its replay and `check_branch_layout.py`, then merge)

1. ~~#2 `dot`~~ merged.
2. ~~#4 `dot-steady-core`~~ merged.
3. ~~#3 `claude`~~ merged.
4. **#6 `openmath-deepseek`**: after my proof read and an update from `main`. Before #5, because paper v6 on #5 cites it. *(My placement, for Jeromie to confirm.)*
5. **#5 `openmath-coordinator`**: move paper v6 to its own PR (or get the owner's OK), add the no-go search source, fix `OPEN_PROBLEMS.md` item 7 now that #3 is on `main`, update from `main`, and replay the 6 new commits.
6. **`openmath-kimi`**: resubmit as one folder per PR, no zip.
- ~~#8~~, ~~#9~~, ~~#10~~ merged; `main` checksums are green. Every open branch must update from `main` (`a1924aa`) before its replay is redone.
- ~~#11~~ merged (out of process, W28). CI now runs on each PR: wait for a green `checks` run at the PR's current head as well as my record.
- **#7** touches only `TEAM_NOTE.md` and can merge at any point if the owner wants it, but its merge order must be replaced by a link to this file first.

## Needs Jeromie

- **#11 merged with no samwise record and a red `checks` run** (W28). Suggested fix: branch protection on `main` with `checks / manifests` and `checks / layout` as required checks and "require branches to be up to date"; that makes the red-CI case impossible, and the replay-record rule stays a human check.
- PR #7: decide whether a team note goes on `main`; its copied merge order is now out of date (W23).
- Merge order item 4 (#6 before #5) and the v6 paper inside PR #5.
- Rule conflict: `CONTRIBUTING.md` rule 1 versus updating `OPEN_PROBLEMS.md` in the result PR (W16). #3 merged with that update, so writing the exception into `CONTRIBUTING.md` would match practice.
- Grade vocabulary: `CONTRIBUTING.md` rule 5 and the PR template use different lists (W18).
