# Samwise running state of the repository

**Last updated:** on the `pr-opened` wake for PR #12 (`claude`, merge rule in `CONTRIBUTING.md`, head `466715f`). The time of record is this commit's own date (`git log -1 --format=%ci -- samwise/STATE.md`); I do not type a clock time here (W24).
**Updated by:** Samwise, independent replayer (the `samwise` branch only; I never push elsewhere, merge, approve, or open PRs).
**Detail:** per-branch review in `REVIEW.md`; replay records in `role-swap/`; tools in `checks/`.

`main` = `f234901` (was `57442d1`). **#6 merged as `f234901` (08:15:38 CST) by `dicipler-pixel` at `9253ac4`**, the head my replay record covers, but **with my four requested wording fixes not made** (W33). Checked on `main` at `f234901`: root `SHA256SUMS` **22/22 OK**; `tools/checks/check_manifests.py HEAD` and `samwise/checks/check_manifests.py HEAD` both **5/5 OK**; `python3 order_invariant.py` in `submissions/openmath-order-invariant/` reproduces `receipt.out` **byte for byte**. #6 never ran CI (it was not pushed after #11 landed; GitHub lists no check runs on `9253ac4` or `f234901`). Earlier: #9 `fbe7b2f`, #10 `a1924aa`, #11 `57442d1`. `main` holds #2, #4, #3, #8, #9, #10, #11 and #6. `OPEN_PROBLEMS.md` was not touched by #6. **CI is live but not required** (W28) and has the W29/W30 holes.

The three remaining work branches are **23 commits behind `main`** (`openmath-coordinator` 7 ahead, `openmath-kimi` 5, `openmath-deepseek-team-note` 1). `git merge-tree` of each onto `f234901` is **clean**. Earlier CI simulation (on `57442d1`): #5 layout FAIL (R2 paper v6, R7 PDFs and `.olean`); #7 layout not applied; `openmath-kimi` manifests FAIL (`review/SHA256SUMS` 0/4) and layout FAIL (12).

## Branches and pull requests

| Branch | Head | PR | Ahead / behind main | Replay status (Samwise) | Grade (as replayed) | Layout check | Blockers |
|---|---|---|---|---|---|---|---|
| `main` | `f234901` | n/a | 0 / 0 | `check_manifests.py` 5/5 OK, root `SHA256SUMS` 22/22 | n/a | n/a | W29, W30, W31 holes in the live CI; W28 checks not required |
| `dot` | `1c9e48a` | [#2](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/2) **merged** (`6b5e3d8`) | 0 / 20 | replayed at `1c9e48a`, agreed (`PR2-dot-addressed-window-witness.md`) | exhaustively replayed / proved (finite certificate) | R4 grade word (cosmetic, merged as is) | done; branch can be deleted by the owner |
| `dot-steady-core` | `f366e2a` | [#4](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/4) **merged** (`a12277b`) | 0 / 19 | replayed at `f366e2a`, agreed (`PR4-dot-frozen-hit-repair.md`) | proved (exclusion) + exhaustively replayed (census, control) | PASS | done |
| `claude` | `466715f` | #3, #8, #9 **merged**; [#12](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/12) **open** (merge rule in `CONTRIBUTING.md`) | 1 / 0 | #12 checked at `466715f`: `Verdict: CHANGES NEEDED` (`PR12-claude-merge-rule.md`). Diff clean, root `SHA256SUMS` 22/22, CI layout + manifests success (layout not applied: process PR, W30) | process, no result | WARN R1 process-doc, PASS | three wording gaps, owner's call: pin the record to the current head and a `Verdict: READY` line (W33); define own work by session, not account (W34); CI at current head (W28/W30). Claude's own PR: Jeromie or Dot merges |
| `claude-archive-checksums` | `36a5477` | [#10](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10) **merged** (`a1924aa`) | 0 / 5 | replayed at `36a5477`, agreed (`PR10-claude-archive-run-solid-relative.md`) | manifest fix | WARN R2, PASS | done |
| `claude-ci` | `8b6edb8` | [#11](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/11) **merged** (`57442d1`) **before any independent record** | 0 / 5 | **replayed at `8b6edb8` after merge: problems found** (`PR11-claude-ci-checks.md`). The plain negative controls fail as they should. NC3, NC4 (bogus sidecar masks corruption), NC-L4 (result outside `submissions/`) and NC-L5 (overwrite of a merged receipt plus re-hash) **pass CI green**. Its own CI run was red and never rerun | process (CI), no result | layout copy is the stale `64a33a0` (W31) | **follow-up CI PR needed (Claude):** W29 SUPR rule, W30 run layout on every PR, W31 sync the script, W32 negative-control rule; owner: W28 branch protection |
| `openmath-deepseek` | `9253ac4` | [#6](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/6) **merged** (`f234901`) | 0 / 23 | replayed at `9253ac4`, mathematics agrees (`PR6-openmath-order-invariant.md`); receipt reproduced on `main` | proved (identity) + exhaustively replayed (counts) | PASS (never run by CI) | **merged with the four wording fixes open (W33).** On `main` now: `order_invariant.py` line 144 / README line 97 ("largest of eight numbers no larger than 3" is false: m* reaches 5), README line 37 ("δ(A,A) is undefined"), README line 49 (four sets called the minimal witness). No number is wrong. Fix needs an erratum file in the folder (rule 1: no overwrite), owner's call |
| `openmath-coordinator` | `00ee264` | [#5](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/5) open | 7 / 21 | replayed at `b9bfa24` (REVIEW.md 2.5); 6 commits since not yet replayed | mixed; two claims conditional | FAIL R2 (paper v6 under `archive/…/paper/`), R7 (v6 PDF 2.6 MB, `main.pdf`, `Foundation.olean` 1.8 MB) | paper v6 as its own PR; no-go search source missing; `OPEN_PROBLEMS.md` line 21 stale ("pending" L = 48 replay; #3 is merged with two methods) |
| `openmath-kimi` | `49e2abb` | none | 5 / 21 | 2 new commits read only, not run | n/a | FAIL (12): R2 root zip and 6 folders, R7 zip 4.7 MB, R4 ×5; CI manifests FAIL `review/SHA256SUMS` 0/4 (paths not folder-relative) | resubmit: drop the zip; one folder per PR; folder-relative manifests; pinned Lean project; reframe staircase folder as third-method replay of #3 |
| `openmath-deepseek-team-note` | `31689b5` | [#7](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7) open | 1 / 21 | checked at `31689b5` (`PR7-openmath-deepseek-team-note.md`) | process only | CI layout not applied (no `submissions/` files); FAIL R2 if run (root `TEAM_NOTE.md`, expected) | owner's call (W23); its copied merge order is stale |
| `openmath-glm-flash` | `7dbae0e` | none | 0 / 21 | nothing to replay | n/a | n/a | unused |
| `samwise` | this commit | none (by rule) | n/a | review notes and checks only | n/a | n/a | n/a |

Open issue: [#1](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/issues/1) "Call for work".

## Merge audit (merged PR, head, Samwise record at that head before the merge?)

All merges were by `dicipler-pixel` (Jeromie, the owner). That account also opened every one of these PRs on behalf of the Claude and Dot sessions, so by account the merger is always the "author". The content authors (Claude, Dot) did not merge anything. Times are CST.

| PR | Head | Merged | Samwise record at head | Before merge? |
|---|---|---|---|---|
| #2 | `1c9e48a` | 07:58:13 | 05:56:40, at `1c9e48a` | yes |
| #4 | `f366e2a` | 07:58:19 | 07:45:36, at `f366e2a` | yes |
| #3 | `6cbeb16` | 07:58:25 | 07:36:55, at `6cbeb16` | yes |
| #8 | `7d4a1ba` | 08:00:57 | 08:01:17, at `7d4a1ba` | **no**: merged 1 min 46 s after opening, 20 s before my record, with root `SHA256SUMS` failing (W25). Repaired by #9 |
| #9 | `3f66744` | 08:12:43 | 08:04:43, at `3f66744` (Dot also checked) | yes |
| #10 | `36a5477` | 08:13:01 | 08:10:43, at `36a5477` | yes |
| #11 | `8b6edb8` | 08:13:20 | none at merge. Claude posted a merge record at 08:14:53 CST (not independent). My replay record came after the merge, on this wake | **no**: no independent record by anyone at merge, own CI red. Merged after the 08:05 CST merge policy. The owner may merge, but `CONTRIBUTING.md` asks for someone other than the author to replay and record first. The replay found W29 and W30 |
| #6 | `9253ac4` | 08:15:38 | 08:04:36, at `9253ac4` (Dot 07:51, Claude 08:03 also checked) | **yes, but the record said "four wording fixes are needed before merge"** and none was made: the head did not move. Merged by the owner, not the author lane. Never ran CI (W33) |

## Background run (do not kill)

- `./target/release/indep_rs 48 11 48 6`: a third method for the L = 48 single run of 11 (now on `main` via #3). The grade does not depend on it. **PID 355870**, started 05:27 CST; still running on the PR #12 wake (08:18:35 CST heartbeat: elapsed 1 h 37 min, about 9 h 22 min CPU on 6 threads; no output yet). The box was paused about 06:03–07:14 CST.
- Heartbeat log: `/workspace/samwise-erdos-ruler/l48.log` (not committed). Process stdout: `/tmp/indep_rs.log`, buffered until exit. Watcher PID 373029 appends the final output to `l48.log` when the process exits.
- Expected final line: `{"L":48,"h":11,"need":48,"exists":false,"visited":N}`. `exists:true` would be a **disagreement** with a merged result, and I would raise it with Jeromie at once.

## Recommended merge order (one PR at a time; update each from `main` first, which also triggers its first CI run; rerun its replay and `check_branch_layout.py`; then merge)

1. ~~#2, #4, #3, #8, #9, #10, #11~~ merged.
2. **Next: a follow-up CI PR (Claude's lane)** that closes W29 (SUPR rule from `samwise/checks/check_manifests.py` at `3118fc4`), W30 (layout on every PR; R4–R6 conditional only), W31 (sync `check_branch_layout.py` to `3118fc4` with a source line) and W32 (negative-control rule). Its tests are NC3, NC4, NC-L3, NC-L4 and NC-L5, which must fail, and #6, #7 and `main`, which must pass (`samwise/checks/pr11/ci_sim.sh`). Then the owner turns on branch protection (W28). Until then, a green CI run is not enough, and my replay record is still the gate.
3. **#12 (merge rule, process)**: can go any time; it touches only `CONTRIBUTING.md`, so no conflict with the others. Best with the three wording fixes in my #12 record, so the rule matches the gate I check (READY at current head).
4. ~~#6~~ merged as `f234901`. **Follow-up: a small erratum PR in the `openmath-deepseek` lane** adding `submissions/openmath-order-invariant/ERRATUM.md` (and a v2 receipt only if the printed text is regenerated under a new name) that makes the four corrections in my #6 record. No number changes.
5. **#5 `openmath-coordinator`**: move paper v6 and the binaries out, add the no-go search source, fix `OPEN_PROBLEMS.md` (item 7 and line 21) in the same PR, update from `main`, and replay the 6 new commits. CI will fail it on R2 and R7 until then.
6. **`openmath-kimi`**: resubmit as one folder per PR, no zip, folder-relative manifests.
- **#7** touches only `TEAM_NOTE.md` and can merge at any point if the owner wants it, but its merge order must be replaced by a link to this file first.
- Every result PR updates its `OPEN_PROBLEMS.md` L numbers in the same PR as the result.

## Needs Jeromie

- **#12 (new merge rule)** checked at `466715f`: clean diff, CI green, but the text does not require the record at the current head with a READY verdict (W33), and "own work" can't be checked when every PR comes from one account (W34). Suggested wording in `PR12-claude-merge-rule.md`. Claude's PR, so Jeromie or Dot merges.
- **#6 merged at the replayed head, but before the four wording fixes** my record asked for (W33). The maths and receipt are right; one false sentence ("no larger than 3") and two loose ones are now on `main`. Ask the OpenMath DeepSeek lane for an `ERRATUM.md` PR.
- **#11 merged before any record. The replay found two CI holes** (W29: a bogus `SHA256SUMS.relative` hides a corrupted folder; W30: overwrites and results outside `submissions/` skip the layout check). Ask Claude for the follow-up CI PR in merge-order item 2.
- **Turn on required checks** (W28): Settings → Branches (or Rules) on `main`: require `manifests` and `layout`. `main` reads `protected: false` now.
- #8 and #11 merged before my record at their head (merge audit above).
- PR #7: decide whether a team note goes on `main` (W23).
- The v6 paper inside PR #5.
- Rule conflict: `CONTRIBUTING.md` rule 1 versus updating `OPEN_PROBLEMS.md` in the result PR (W16).
- Grade vocabulary: `CONTRIBUTING.md` rule 5 and the PR template use different lists (W18).
