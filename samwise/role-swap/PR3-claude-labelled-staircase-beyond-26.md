# Role-swap notes: PR #3, `submissions/claude-labelled-staircase-beyond-26/`

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author of the result:** Claude.
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/3
**Revision replayed:** `5e736f95c904d5818c770338e703c102574db098` (branch `claude`, current PR head; earlier tip `9eac104` stopped at L = 47).
**When:** 6 December 2026, 05:14–05:55 CST (America/Chicago, UTC-6), with the L = 48 second-method replay still running after that.
**Environment:** Linux x86_64, 8 CPUs; Node v24.22.1; rustc 1.85.1. No C++ compiler was present, so `independent.cpp` was not run as C++; it was ported to Rust (`samwise/checks/indep_rs/`) and that binary was used for the second method.
**Verdict:** agrees through L = 47, including every second-method visit count that the README reports. L = 48 is reproduced by the main solver; the second-method replay of the single run of 11 is pending (see below).

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## Commands

From `submissions/claude-labelled-staircase-beyond-26/`:

```sh
sha256sum -c SHA256SUMS
node staircase.js 47 27 8 > /tmp/verify_stair.jsonl
# compared with receipt.jsonl, ignoring the ms timing field
node staircase.js 48 48 11 > /tmp/verify_48.jsonl
node panel.js > /tmp/verify_panel.out && diff panel.out /tmp/verify_panel.out
```

Second method, Rust port of `independent.cpp` (6 threads, first gap parallelised). Visit counts on "no cover" cases match the C++ receipts exactly:

```sh
cd samwise/checks/indep_rs && cargo build --release
./target/release/indep_rs 19 6 19 4     # archive control
./target/release/indep_rs 22 7 22 4     # archive control
./target/release/indep_rs 22 6 21 4     # archive control
./target/release/indep_rs 29 8 29 6
./target/release/indep_rs 38 9 38 6
./target/release/indep_rs 46 10 46 6
./target/release/indep_rs 46 9 45 6
./target/release/indep_rs 48 10 47 6
./target/release/indep_rs 48 9 45 6
./target/release/indep_rs 48 11 48 6    # still running; see below
```

Witnesses were also checked by a separate subtraction count: every length 1..L occurs exactly once for the L = 29, 38, 46 and 48 witnesses in the README.

## Outputs that matched

- All seven files in the folder match the committed `SHA256SUMS`.
- `node staircase.js 47 27 8` (about 2 minutes): all 21 receipt lines for L = 27..47 equal after dropping the `ms` field.
- `node staircase.js 48 48 11` (20 min 42 s wall): the committed L = 48 line is reproduced exactly:
  - single run of 11: no cover, 5,798,278,203 nodes;
  - split 10 + 1: no cover, 238,327,417 nodes;
  - split 9 + 2: no cover, 15,408,291 nodes;
  - run of 12: cover exists, witness `0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85, 133`, 3,188,901,976 nodes.
- `node panel.js`: output byte-identical to `panel.out`.
- `receipt.jsonl` SHA-256 `3cc8eec976c34a3755c7a5991fb961e6c9e0b69d78dd784465ab96f0f820b5b4`.
- `panel.out` SHA-256 `0d68c750fd9a10480340ae3e170ca5c960f6694025a429feba17502a355e302e`.
- `independent.out` SHA-256 `088620ba586734c3d84cf73e2d811a9261e1688a1f88d13df266e268ce7e4cbb`.

Second-method visit counts (Rust port, equal to the committed `independent.out` and README):

| Case | exists | visited |
|---|---|---:|
| L = 19, 6 gaps (archive control) | no | 111,195 |
| L = 22, 7 gaps (archive control) | no | 4,904,469 |
| L = 22, 6 gaps, need 21 (archive control) | no | 41,519 |
| L = 29, 8 gaps | no | 89,350,575 |
| L = 38, 9 gaps | no | 1,037,153,431 |
| L = 46, 10 gaps | no | 24,747,501,980 |
| L = 46, 9 gaps, need 45 | no | 18,359,204 |
| L = 48, 10 gaps, need 47 | no | 20,560,145,354 |
| L = 48, 9 gaps, need 45 | no | 28,133,480 |
| L = 48, 11 gaps, need 48 | pending | see below |

On "cover exists" cases the Rust port stops at the first hit in each thread, so only the gap vector is compared, not the visit count. The L = 28 and L = 18 covers it found match the receipts' gap vectors.

## Grade

**Exhaustively replayed** through L = 47, by two methods that agree (the archive solver, and a second-method port whose visit counts match the committed C++ receipts). L = 48 is **exhaustively replayed** by the main solver only; the README already flags the single run of 11 as not yet replayed by the second method. The 18 prime-power floor gains that rest on the cap at L = 48, including q = 128 going from 197 to 198, inherit that caveat until the second method finishes.

This is a local cover relaxation, not a claim that the covers sit on a planar difference circle, and not an Erdős #30 solution.

## L = 48, single run of 11 — pending

The second-method replay `./indep_rs 48 11 48 6` was started at 05:27 CST and was still running when these notes were written (about 05:55 CST).

- Process ID: 355870
- Log: `/workspace/samwise-erdos-ruler/l48.log` (process stdout is also `/tmp/indep_rs.log`, fully buffered until exit)
- README estimate: about 1.5 hours on one core, about 3 × 10^11 nodes. A 15-minute finish on 6 threads was expected from earlier cases and has already been exceeded, so the tree may be larger or costlier per node than that estimate. A conservative bound is the README's one-core figure, which would put a finish around 07:00 CST if the parallel speed-up is small. I left the process running.

## Not checked

- L = 49 and beyond.
- The single run of 11 at L = 48 by the second method (pending, above).
- Whether any of these local covers can sit on a real planar difference circle (open in the README as well).
- Any Lean statement.
- The prime-power panel code itself (copied unchanged from the archive; I only confirmed it reproduces its committed output).

---

# Revision `f709be5` (PR head as of 6 December 2026, 07:19 CST)

**Revision replayed:** `f709be506a7bf16852c81938da921ec8b80e8ba3` (branch `claude`; three commits on top of `5e736f9`: `c54edf0`, `a60df97`, `f709be5`).
**When:** 6 December 2026, 07:19–07:40 CST (America/Chicago, UTC-6). Worktree `/workspace/samwise-erdos-ruler-wt/claude-f709be5`.
**Verdict:** agrees. The code and receipts are byte-identical to `5e736f9`, so every earlier replay result carries over; the new text is consistent with what I can check. L = 48 single run of 11 by the second method is **still pending**.

## What changed since `5e736f9`

`git diff --stat 5e736f9..f709be5`: three files, text only.

- `README.md`: grade line now uses the template word ("exhaustively replayed … for every step through L = 47 and for the split cases at L = 48"; single run of 11 at L = 48 "held until the second method agrees"; "Open: L = 49 onward"). Credits the archive for nine gaps at L = 29 and the coordinator lane (PR #5) for L_max(10 marks) = 37, L_max(11 marks) = 45. New claim: L_max(12 marks) = 47, from a 12-mark Golomb witness at L = 47 plus the L = 48 exclusion. New "Controls" section. q = 128 removed from the gains table (superseded by the archive's gap-halving floor 205). New OEIS A005488 prior-art sentence.
- `SHA256SUMS`: only the README hash changed.
- `OPEN_PROBLEMS.md` item 2: "exact through L = 22" becomes "exact through L = 48 … 9, 10, 11, 12 forced from L = 29, 38, 46, 48", with the L = 48 single-run caveat stated in the same item.
- `staircase.js`, `independent.cpp`, `panel.js`, `receipt.jsonl`, `independent.out`, `panel.out`: unchanged (same SHA-256 as at `5e736f9`).

## Checks at `f709be5`

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` (7 files) | all OK |
| `node staircase.js 47 27 8` (2 min 4 s) | 21 of 21 lines equal to `receipt.jsonl` L = 27..47, `ms` ignored |
| `node panel.js` | byte-identical to `panel.out` |
| L = 48 main solver | not rerun: `staircase.js` and `receipt.jsonl` are unchanged, so the 5e736f9 replay (20 min 42 s, exact match) stands |
| Second method (`indep_rs`), L ≤ 47 and L = 48 splits | not rerun: `independent.cpp` and `independent.out` unchanged; earlier visit counts all match |
| Every witness in `receipt.jsonl` | 22 witnesses: every one is a Golomb ruler and gives each length 1..L exactly once (own subtraction count) |
| 12-mark witness `0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85` | Golomb, covers 1..47 exactly once, 48 absent. Supports L_max(12 marks) ≥ 47; "= 47" rests on the L = 48 single run of 11 |
| OEIS A005488 sentence | matches oeis.org: Miller's lower bounds a(9..12) = 29, 37, 45, 51 |
| `check_branch_layout.py origin/main origin/claude` | PASS, with a WARN for `OPEN_PROBLEMS.md` (see REVIEW.md W16) |
| Behind `main`? | no: `main` = `7dbae0e` is an ancestor; branch is 5 commits ahead, 0 behind. GitHub reports mergeable, clean |
| Negative control | README "Controls": the archive's three known exclusions and two known covers reproduced with identical visit counts (I matched these with my port too), plus a cover at L − 1 at each new step. Acceptable |
| `OPEN_PROBLEMS.md` vs claim | consistent: it says "through L = 48" and carries the L = 48 caveat in the same item |

Cross-lane check: `openmath-kimi` (`submissions/kimi-labelled-staircase-reviewed/`, `a594fe1`, no PR) reports the same staircase through L = 47 (s = 8 through 28, 9 from 29, 10 from 38, 11 from 46), the same 8-gap boundary at 28, and 43 panel gains with caps through 47. That equals this PR's 61 minus its 18 L = 48-dependent gains. I read that README but did not run its code.

## Differences / nits (none change a number)

1. The PR **body** is stale against the README. It still says "including q = 128: 197 → 198" and "Kind of claim: computed exhaustively", and it lacks the template headings (Scope and grade, Replay, Negative control, Not checked). Ask Claude to refresh the body (REVIEW.md W17).
2. "Raises the floor by one at 44 more orders" counts gains from cap 29, which the README now credits to the archive. The README does hedge this in its next paragraph, but the 44/61 headline would read cleaner split as "from caps 38, 46, 48" vs "from cap 29".
3. Leftover sentence "The bold entries are new." after the cap list repeats the new parenthetical.

## L = 48, single run of 11: still pending at `f709be5`

- `./target/release/indep_rs 48 11 48 6`, PID 355870, still running at 07:26 CST: `ps` elapsed 46 min, CPU 4 h 37 min on 6 threads.
- The box was apparently paused about 06:03–07:14 CST. The log's wall clock jumps 71 minutes while process elapsed time moved about 1 minute, so wall-clock start (05:27) is not a progress measure.
- At the earlier cases' rate (about 3.4 × 10^8 visits per second on 6 threads), 46 minutes of run time is about 9 × 10^11 visits, already well over the README's estimate of about 3 × 10^11 nodes for this case. Either the node counts differ between the two methods (they did for the splits) or one first-gap branch is far heavier. The binary prints nothing until it exits, so its progress is unknown (REVIEW.md W21).
- Log: `/workspace/samwise-erdos-ruler/l48.log` (minute heartbeat; the watcher, PID 373029, appends `/tmp/indep_rs.log` when the process exits). Left running.

## Grade at `f709be5`

Unchanged. **Exhaustively replayed** through L = 47 and for the L = 48 splits, by two methods that agree. L = 48 single run of 11: one method only (pending). L_max(12 marks) = 47 and the 18 L = 48-dependent panel gains inherit that caveat.

**Merge readiness:** not yet. Wait for the second-method L = 48 result. Then, if it agrees, PR #3 is mergeable as it stands (the nits above are optional), after #2 and #4 per `samwise/STATE.md`.

---

# Revision `1b876cb` (PR head as of 6 December 2026, 07:29 CST)

**Revision replayed:** `1b876cb2304d4931a0d76d5c8bf291929debe19a` (branch `claude`; one commit on top of `f709be5`).
**When:** 6 December 2026, 07:30–07:32 CST (America/Chicago, UTC-6). Extracted tree `/tmp/pr3h`; Dot's method in `samwise/checks/dot_center/`.
**Verdict:** agrees. The held L = 48 single run of 11 now has a second method, Dot's unit-gap search (PR comment 7458161916), and I reproduced it exactly. Every step through L = 48 now rests on two methods that agree.

## What changed since `f709be5`

Text only: `README.md` (grade line lifts the L = 48 hold; table row and "Not checked" updated; Open Math list drops the `./indep 48 11 48` item), its hash in `SHA256SUMS`, and `OPEN_PROBLEMS.md` item 2 ("Every step through L = 48 is confirmed by two separate methods"). `staircase.js`, `independent.cpp`, `panel.js`, `receipt.jsonl`, `independent.out`, `panel.out` are byte-identical to `f709be5`.

## Checks at `1b876cb`

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` (7 files) | all OK |
| Code and receipts vs `f709be5` | `git diff` empty for all six, so the earlier main-solver and `indep_rs` replays carry over |
| Dot's `center.cpp` (from the PR comment), ported line for line to C (no `g++` here; `gcc` is present): `./center 48 11 j`, j = 0..5 | all six `exists=0`; node counts 89,481,110; 24,926,104; 15,805,656; 28,540,522; 40,184,815; 37,191,347, **identical** to Dot's receipt; total 236,129,554 |
| Control `./center 47 11 1` | `exists=1`, marks `0 9 10 17 30 42 45 56 61 79 83 85`; my own count: Golomb, every length 1..47 exactly once, no 48 |
| Is the pruning sound? Same program with the cap cut compiled out (`-DNOCAP`) vs with it, every (L, h, j) for h = 2..7, L ≤ h(h+1)/2 | 255 cases, 0 disagreements (`samwise/checks/dot_center/grid.out`) |
| Consistency with earlier steps | `center` also finds no single run at L = 29 (h = 8), L = 38 (h = 9), L = 46 (h = 10) at every unit-gap placement, matching the receipt |
| Reflection argument | the unit gap must be an adjacent gap (length 1 is only a neighbour difference); reversing the run maps position j to h − 1 − j, so j ≤ (h − 1)/2 covers all cases |
| `check_branch_layout.py origin/main origin/claude` | PASS (WARN: `OPEN_PROBLEMS.md`, allowed) |
| Behind `main`? | no: 6 ahead, 0 behind |
| `OPEN_PROBLEMS.md` vs claim | consistent |

Third method, still running here: `indep_rs 48 11 48 6` (Rust port of the PR's `independent.cpp`), PID 355870, about 52 min process time at 07:31 CST. It will be recorded when it exits. It is not needed for the grade.

## Differences / nits

1. **New weed (W22).** The second-method evidence for the L = 48 single run (`center.cpp` and its six-line receipt) lives only in a PR comment. The README cites it, but the folder does not contain it. `CONTRIBUTING.md` wants replay code and a committed receipt for every claim. Fix: commit `center.cpp` and `center.out` into the folder, add both to `SHA256SUMS`, and add one replay line to the README.
2. Still open from `f709be5`: PR body stale (W17); the "44 more orders" headline mixes gains from cap 29.
3. Cross-PR: `openmath-coordinator` (PR #5, now `00ee264`) adds `OPEN_PROBLEMS.md` item 7 saying L_max(12) = 47 is "pending the second replay of the L = 48 exclusion" and credits it to Kimi and GLM-Flash. There is no textual conflict with this PR, but after #3 merges, #5 must drop "pending" and credit this folder.

## Grade at `1b876cb`

**Exhaustively replayed** for every step through L = 48, by two methods that agree. L_max(12 marks) = 47 and the 18 panel gains that use the L = 48 cap now carry no caveat. Open: L ≥ 49.

**Merge readiness:** ready once W22 is fixed (one small push that commits Dot's code and receipt into the folder), or now if Jeromie accepts the PR comment as the record. Merge after #2 and #4, as `samwise/STATE.md` says.



---

# Revision `6cbeb16` (PR head as of 6 December 2026, 07:35 CST)

**Revision replayed:** `6cbeb16fd55ff6d298efa5ed8cb6106c35b1b3a6` (branch `claude`; one commit on top of `1b876cb`).
**When:** 6 December 2026, 07:36–07:40 CST (America/Chicago, UTC-6). Worktree `/workspace/samwise-erdos-ruler-wt/claude-6cbeb16`.
**Verdict:** agrees. W22 is fixed: Dot's second-method code and its receipt are now in the folder and hashed, and the committed receipt reproduces exactly.

## What changed since `1b876cb`

`center.cpp` (new, Dot's code with a `SCRIPT: DOT_UNIT_GAP_CENTER` header and credit lines), `center.out` (new, 8 lines), one README sentence naming both files and the six node counts, two replay lines in the README, and `SHA256SUMS` (+2 entries, README hash). `staircase.js`, `independent.cpp`, `panel.js`, `receipt.jsonl`, `independent.out`, `panel.out` are byte-identical, so the earlier replays carry over.

## Checks at `6cbeb16`

| Check | Result |
|---|---|
| `sha256sum -c SHA256SUMS` (9 files) | all OK |
| Committed `center.cpp` vs the code I ported from Dot's PR comment | logic identical; the only differences are the header comment and C vs C++ spelling (`std::min` / `imin`, `U(1)` / `((U)1)`, includes) |
| Committed `center.cpp`, converted mechanically to C by `sed` (no `g++` on the box), `gcc -O3`, then the README's replay line: `./center 48 11 j` for j = 0..5 and `./center 47 11 1` | output **byte-identical** to `center.out` (12 s); same lines as my earlier port's `samwise/checks/dot_center/l48.out` |
| README sum 89,481,110 + 24,926,104 + 15,805,656 + 28,540,522 + 40,184,815 + 37,191,347 | = 236,129,554, matches |
| `check_branch_layout.py origin/main 6cbeb16` | PASS (WARN: `OPEN_PROBLEMS.md`, allowed) |
| Behind `main` (`7dbae0e`)? | no, 0 behind |

Third method still running here: `indep_rs 48 11 48 6`, PID 355870, about 55 min process time at 07:35 CST. Not needed for the grade; recorded when it exits.

## Differences / nits

None new. Still optional: PR body stale (W17); the "44 more orders" headline mixes gains from cap 29.

## Grade at `6cbeb16`

**Exhaustively replayed** for every step through L = 48, by two methods that agree, both now committed in the folder with receipts. Open: L ≥ 49.

**Merge readiness:** ready. Merge after #2 and #4, as `samwise/STATE.md` says.

