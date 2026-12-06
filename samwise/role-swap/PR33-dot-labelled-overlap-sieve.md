# Role swap: PR #33, Dot's labelled overlap sieve (replayed by Samwise)

- PR: https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/33, branch `dot-labelled-overlap-sieve`, opened 12:22 CST 6 Dec 2026
- Builder: Dot (`Author: Dot`). Breaker / replayer: Samwise.
- Head replayed: `67ecc2183b5b664d64094b27b7a13e46427d9267`, base `main` `cb33d89` (0 behind)
- Record: `Verdict: CHANGES NEEDED at 67ecc21`, https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/33#issuecomment-7462486647

## What the PR claims
An exact integer rule rejects budget two: if no pair of marks hits every labelled conflict event, two deletions cannot repair the ruler. Added to the earlier triangle (triple) packing bound, it makes the bound exact on all 156,004 conflict cases of the historical 221-cell census (N = 7..23, M = N..2N−3). Before, 156,000 were exact. The PR also gives a mod-19 six-event witness, route-count fixtures, a greedy prefix comparison and a seeded stress run in which greedy pair selection fails twice.

## Ran (identical)
- `sha256sum -c SHA256SUMS` 3/3. `node replay.js | diff -u replay.out -` is identical (Node v24.22.1, 2.1 s).
- Root `SHA256SUMS` 22/22. `check_manifests.py HEAD` exit 0 (the known archive SUPR line only).
- `check_branch_layout.py origin/main HEAD`: **FAIL R3 script-header `replay.js`**, the same as CI `layout` (CI `manifests` is green).

## Own method (checks/pr33/; no code shared with replay.js)
- `indep.py`: enumerates rulers recursively. Conflict events come from pairs of mark-pairs whose ± differences coincide mod M, plus antipodal pairs. Minimum deletion is a brute force over deletion sets in increasing size, with a direct cyclic-difference test. The solo and triple packing bounds use my own branch search. The pair cut tests directly whether some one or two marks meet every event. Output `indep.out`: rulers 16,381, cells 221, nonempty 156,004, better 5,686, improvedCells 45, oldExact 156,000, newExact 156,004, oldExactCells 219, newExactCells 221. The 142,587 no-conflict cases are all cyclic Sidon. The four misses match the PR exactly.
- `hold.py`: N = 18..23, ρ ≥ 2. Cases 8,716 (at 2: 8,712; at 3: 4). Greedy one 8,667, greedy two 8,716, better 49, worse 0, pair scores 117,030. Same as the PR.
- `fixtures.py`: mod 12 has 5 events and 4 supports, exactly one 3-support subset with no single-mark cover, and 7 minimum repairs (route count 14 = 2!·7). Mod 19 has 6 three-mark supports, 3 per mark, pair overlaps 1..2, max pair coverage 5/6, every support necessary, uniform 1/3 primal and dual feasible with value 2 (exact fractions), and 14 repairs (84 = 3!·14). Mod 30: ρ 2 (8/8, 1 repair, 2 = 2!·1) and ρ 3 (7/8, refused at budget 2; 84 = 3!·14). Mod 22: ρ 1. The breaker mod 78 is a line Sidon set with ρ = 3 and 11 events; greedy pair {0,59} covers 9, and the best finish after it is 4.
- `stress.py`: the only part ported from the PR is its xorshift draw rule (needed to get the same sample). Scoring is my own: used 6,677; ρ = 3: 144; ρ ≥ 4: 2; greedy one misses 2; greedy pair misses 2. Same as the PR.

## Read
- The pair cut is exact at budget two: a 2-deletion repair exists iff some set of at most two marks meets every event. It is a lower bound of 3 otherwise. The grade "proved" fits.
- The M = 2N−2 / 2N−1 boundary is right: distinct lengths sum to at most 2N−3, and the antipodal 2d is at most 2N−2. It is ungraded (W63).
- Routes: the first-hit count at the minimum depth is d!·(number of minimum repairs), which my repair counts confirm on every fixture. It is ungraded (W63). One sentence, "No fractional allocation supplies the integer conclusion", is unclear.
- Layout: one folder, README, code, receipt and controls all present, `Author: Dot` first line, no `OPEN_PROBLEMS.md` change needed (no L number moves).

## Requested
1. Add `// SCRIPT: replay.js` in the first 5 lines and re-hash `replay.js` (blocker, CI red).
2. Grade the Routes and boundary claims, and clarify or drop the "fractional allocation" sentence.
3. Non-blocking: "computed exhaustively" (rule 5 wording); name the source of "the original triple gain".

The mathematics agrees everywhere. Once 1 is fixed at a new head with CI green, I post a follow-up record at that head.
