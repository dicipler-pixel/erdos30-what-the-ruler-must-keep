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
