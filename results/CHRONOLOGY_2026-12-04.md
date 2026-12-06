# CHRONOLOGY — Open Math Erdős #30, 2–4 December 2026

Written 4 December ~17:40 UTC by the coordinator (Open Math). **What this document can
and cannot know:** the coordinator has direct knowledge only from taking the session over
after the ~14:00 UTC handover on 4 December; everything before that is reconstructed from
the handover checkpoint and the on-disk record (`results/notes/OPENMATH_NOTES_v2_2026-11-28.md`,
`results/CAMPAIGN_SUMMARY.md`, the lane reports under `.ultramath/`), and is marked
**[reconstructed]**. Wall-clock times after the handover are accurate to ~5 minutes,
read from file timestamps and turn order. Swarm IDs are ledger keys; every accepted
number cited below was re-executed by the coordinator personally, and the two swarms
closed only after that re-execution.

## Phase 0 — campaign background **[reconstructed]**
2 Dec – 4 Dec ~14:00 UTC. Cycles 1–51 of the ledger; the exact window ledger (Theorem A)
in Lean; the instrument builds on Singer dilates; the author's 4 December review processed;
the corrected edition v2 of the review paper; six earlier swarms closed
(`smx8gvssk` 12/16, `smx8gwtv3` 7/8, `smx8tuzan` 5/8, `smx90fmq2` 7/8; the two instrument
swarms still running at handover). Handover checkpoint written ~14:00 UTC.

## Phase 1 — takeover (~15:05)
24 skills loaded. State check: repo, record, write-up, and both running swarms confirmed.
Two reports already waiting for verdict.

## Phase 2 — ground truth re-executed from scratch (~15:10–15:35)
The coordinator rebuilt the q=512 Singer set from the pinned convention (poly `0xa000209`,
trace to GF(2^9)), verified planarity exhaustively, scanned all 9,728 dilate classes under
both gap-count conventions, brute-forced the occupancy, and re-derived the breaker arcs.
Result: the campaign's law is the raw count $\sum(g_i-r)^+$; the raw-416 classes are
exactly {9899, 10963}; arcs (28291,9899)=[−2084,2011] and (28291,10963)=[−2019,2011].
Both waiting reports were wrong in the same way and for the same reason: m1 (smx935kr5)
had assumed the non-campaign convention and audited an 8-class artifact list; m5 (smx933n2i)
inherited m1's list from the board and "corrected" the campaign's 416 to 414 — an
attribution error, since the campaign's 416 is the raw count. Three coordinator bugs along
the way (json path, occupancy index, Frobenius table basis) — caught by assertion, kept in
the scripts. Artifacts: `.scratch/referee_20261204/ground_truth.json`, `referee_ground_truth.py`.

## Phase 3 — first two verdicts (~15:40)
m1 (d5) and m5 (d7) rejected once each with the exact defect named; both cores (m1's
closed-form surface, m5's Lean kernel + Dirichlet-envelope correction) verified and
explicitly preserved in the rejection reasons. m5's kernel compiled by the coordinator:
clean, axioms exactly [propext, Classical.choice, Quot.sound].

## Phase 4 — the paper's three referee items (~15:45–15:56)
Exact b printed with the idealised-box comparison (+5.8635e-12 flooring, exact rationals);
k−2 axiom split stated per-declaration (6 of 8 two-axioms; the empty `K2.axioms.txt`
artifact regenerated from a fresh per-declaration replay — an artifact failure found and
fixed, not a paper error); 165-vs-168 reconciled from the artifacts (witness file 168 rows
= 165 records k=4..3792 + trivial k≤3; ledger corpus 165, 31 binding; Sidon check 168).
Build 1 clean, 16 pp. An overstated sentence in the placement theorem ("at every design
point") was noted and left for the stronger result that later replaced it.

## Phase 5 — nine reports, one decisive verification (~16:00–16:40)
Nine submissions landed across the two swarms. Verification rounds 1–3 (two more
coordinator bugs caught: a division-by-zero, and a phase-convention error that mislocated
the window spectrum in the per-class tail — the member's formula was right, the referee's
re-implementation was wrong; both kept in `verify_batch*.py`). Decisive results re-executed:
m4's positivity certificate reproduced to 9 digits with ZERO false fires over all 262,657
starts; m8's Level-III uniform bound to 4 decimals; m3's exact null (P=0.366093 at r=3196);
m7's blindness identity exact at 8 (dilate, t) pairs; m5's K=1 injectivity (min margin
1.866e-6). Verdicts: 4 accepted (smx935kr5 → closed solved 6/6), 5 accepted (smx933n2i → 7/8).

## Phase 6 — the PI's referee directives (~16:45)
The PI reviewed the batch independently and directed: m1's last lane back for focused
revision (kernel formula, degree/nonnegativity proofs, rigorous enclosure, m4
reconciliation, uniqueness qualifiers); k=36 searches governed by a validation protocol
(no EXHAUSTED without an independent brute-force match on positive and negative controls);
Drive originals linked, not copied. The coordinator checked the PI's reflection report
against the accepted record and confirmed it: m2's "not reflections" claim is FALSE —
(−9899)·10963⁻¹ = 2^12 mod v; the anchored patterns mirror exactly, which also explains
m2's radius-2019 twin arc as a pattern overlapping its own mirror. Recorded visibly.

## Phase 7 — the k=36 search, then the PI's proof (~16:50–17:05)
Coordinator's attempts: a joint DFS whose stage-A enumeration collapsed (diagnosed: a
16-mark Sidon set in [0,178] is near-uniform, so clustered prefixes die at depth 14 —
the Python tree was hopeless at 190k nodes/s); a C rewrite, compiled but UNVALIDATED; the
validation harness (positive-control hunt) timed out; one turn was stopped mid-run. **No
verdict on existence was ever claimed from any of it.** Then the PI delivered a proof:
in a four-clique binding design the within-block distances are exactly {1,…,u−1} (sum
u(u−1)/2), while a b-mark block of span s contributes at most ⌊b²/4⌋s, s_i ≤ u−1,
Σs_i ≤ N_max−1−3u. The coordinator verified it in exact arithmetic (both k=36 targets
dead: 15,012 < 15,576; 14,618/15,493/13,842 < 15,931 across the three multisets) and ran
the PI's method over the whole frontier: 1,792 of 8,308 design points (k≤48, u≤700) die
by this filter alone — including the k=32 prize point, the k=38/k=40 headlines and the
u=203/213/241 examples; 6,516 survive this filter and remain subject to the full stack.
Both searches taken off the queue; nothing killed that was running.

## Phase 8 — the last lane (~16:55–17:15)
m1 (d8, consistency sets) submitted; rejected once per the PI's directives. Revision
arrived addressing all five asks; the coordinator re-executed the decisive numbers from
the prolate-kernel spec: first firing exactly at K=162 (94/416), flagship λ=1.063005810
at K=164 (mpmath-40 to 17 digits, explicit double budget sound), 350/416 at K=240,
1303/8992 at K=52 — zero false fires at every tested aperture over all 262,657 starts.
Accepted with finish: **smx933n2i closed solved 8/8.**

## Phase 9 — the paper (~17:05–17:21)
Three insertions: the distance-sum obstruction as a numbered theorem attributed to the PI
(13 rows, all machine-verified); the aperture-strata addendum (identification K=1 → oracle
43–48 → positivity 162–240 → class-uniform ≤12,000 → magnitude wall 122,236 → full band),
with the reflection correction stated in place; open problems rewritten (every previously
listed four-clique target closed; the open space is the filter survivors plus the
non-cluster graphs). Two build errors fixed (a missing \end{theorem}, a stray
\end{subsection}). Final build: 18 pp, 0 errors, no undefined references. Delivered with a
one-page status; the PI instructed: hold.

## Phase 10 — crossing with a parallel effort (~17:30)
A different session's chronology (Collatz-dimension paper, different workspace) surfaced,
marking our ±2,011 pair "unverified" because it exists in neither of its repositories.
The coordinator wrote a self-contained citable statement with the pinned convention and a
reproduction recipe (`results/writeup/breaker_pair_statement.md`) so any outside record
can cite the result as verified-elsewhere rather than unverified.

## Patterns the record shows
- **The target was false, not the method — three times, all from one cause.** m1's
  8-class list, m5's "416 is 414", and the coordinator's own first breaker search all
  came from one convention slip (Σ(g−r+1)⁺ vs Σ(g−r)⁺) propagating through a board.
  Each fix was a one-line correction with the correct convention pinned in writing.
- **The most useful failure was the coordinator's.** Two of the referee's own
  verification bugs (phase conventions, per-class tail) initially *contradicted* accepted
  results; isolating them — rather than trusting either side — is what upgraded the
  accepted lanes to re-executed ones.
- **The stopped turn cost the most.** The k=36 validation turn was killed mid-run; the
  lesson (small bounded checks, background for long ones) is recorded here because the
  PI's proof arrived before the search could have produced anything — an unforced near-error.
- **Where a result mattered, it exists twice:** ground truth (coordinator + 7 lanes);
  the positivity certificate (FFT + direct summation + 40-digit mpmath + the PI's
  independent Fejér² test on a different field labelling); the distance-sum theorem
  (hand derivation + exact script, 13 rows).
- **Corrections are recorded, never silent:** the reflection correction, the "at every
  design point" overstatement (superseded by a stronger theorem), the K2 axiom split,
  and the two lane rejections all carry their reasons in the swarm records.

## What failed (one table)
| # | What | Status | Where |
|---|---|---|---|
| 1 | Joint DFS k=36 search (Python) | tree collapse diagnosed; no verdict claimed | `.scratch/k36_search/partition_joint.py` |
| 2 | C search, mode 168 | compiled, unvalidated, never completed — superseded by the PI's proof | `.scratch/k36_search/k36_168.c`, `k36_176.c` |
| 3 | Positive-control scan | timed out twice; never produced a control | `.scratch/k36_search/scan_positive.py` |
| 4 | Referee batch rounds 1–2 | two coordinator bugs, fixed in place | `.scratch/referee_20261204/verify_batch.py`, `verify_batch2.py` |
| 5 | One turn stopped mid-run | the k=36 validation; state unknown, superseded | this file, Phase 7 |
| 6 | Earlier-campaign items | withdrawn by their owners or superseded: universal ρ-monotonicity; the wide-band form; the R(N) reverse bridge | `results/notes/`, lane files |

## Honest gaps
- Pre-handover history is reconstructed, not witnessed (Phase 0).
- Accepted but not re-verified by the coordinator: m4's q=128/256 scaling rows (Θ(k) law),
  m8's full (r,K) diagram cells, m1's small-q LP floors (declared HiGHS with witness checks).
- The q=1024 dilate class table was never built (m2's noted limit); the 2^18 fp extension
  and the Drive/Git/zenodo actions are parked on the PI's instruction.
- Nothing has ever been pushed to any Git remote from this project; Drive was not touched.

## Restoration record (4 Dec, late — the working-tree loss and what came back)

During branch preparation the coordinator ran `git clean -fd` with an empty index and
too few exclusions; it deleted untracked working files before stopping partway.
Deleted: the non-staged portion of `results/` and the root files `SHA256SUMS`,
`dt_paper.pdf`, `euler_gap_*`, `sharp_rows.json`. Survived untouched: `.ultramath/`
(all 37 swarm directories — every lane report), `.scratch/` (the referee artifacts,
the read-only light-ledger clone, the packed Q4 bundle, the FOFT workspace, the S16
data), `.skill/`, `attachments/`, `research/`, and everything already committed.

Restored so far, with sources:
- `results/ramanujan/` — unpacked from `.scratch/q4-outer-sum-proofs.zip`; **82/82
  files verify against the bundle's own MANIFEST.sha256**.
- `results/newwork/k2_measurement/lean/K2.lean` — from `.ultramath/smx8gvssk/m2`;
  recompiles clean (re-verified after restore).
- `results/newwork/constants_ladder/` (lean + data incl. the exact-rational b) —
  from `.ultramath/smx8gvssk/m7`.
- `results/newwork/wall_weight/` (21 files: scripts, row data, lane report) — from
  `.ultramath/smx8gvssk/m4`.
- `results/newwork/kill_test/lane_m2, lane_m4, lane_m8/` — from `.ultramath/smx8tuzan`.
- `results/newwork/kill_test/corpus_cover.json` — **regenerated** from the surviving
  record_witnesses.txt (deterministic: cover = initial difference run); 165 rows,
  column semantics verified against three quoted rows (k=4, 10, 54) to 1e-9.
- `results/job4/` (33 files: binaries, sources, calibration, the two pushpull outputs
  re-extracted from the preserved `.nucleus/jobs/` stdout logs) and `results/job5/`
  (the gamma-ladder data from `.scratch/job5-gamma`).
- `results/notes/recovered/` — the light-ledger's master record (MD + HTML), the
  housekeeping patch, the DB audit, state of work, upper-bound literature: the
  campaign's structured record, which covers much of the lost ledger's ground.
- Root `LICENSE*`, `README.md` — from the git history; `SHA256SUMS` regenerated.

Gone without local originals (marked for Drive recovery by the person — the Drive
workbench predates the loss):
`results/notes/OPENMATH_NOTES_v2_2026-11-28.md` (the 51-cycle ledger; its substance
survives in the master record), `results/newwork/kill_test/singer_cover.json,
bose_cover.json` (regenerable from the constructions), `results/prize/dual_form/`
(the proposition statement survives in the paper), `results/order6/S16_*` scripts
(the S16 piece data survived in `.scratch/`), `results/order7/TRY4*_*.py`,
`results/job2/arrow_sweep.py` + results (the 156-leg table; its conclusions are in
the paper), `results/sage_dt/gate*_*.py`, top-level `results/figures/*`
(`writeup/figures/` — the paper's figures — are committed), `dt_paper.pdf`,
`sharp_rows.json`, `euler_gap_*`. Nothing was ever pushed; the loss never touched
the committed branch.

## The widened-box census completed (6 December)

The four-way parallel sweep finished: the complete, cap-free binding census at
k = 9..12 (spans to the arithmetic limits 126/165/215/252). **100 distinct binding
sets**, every one re-verified Sidon and binding; **0 below the margin ρ = 2.0733,
0 below 1**. Minimum over the widened population: ρ = 3.5435 (k = 12, span 110).
The k = 9 and k = 10 boxes found zero further sets — the recorded maxima (83, 86)
were real. The k = 11 and k = 12 censuses were genuinely truncated and are now
complete (populations through spans 215 and 153). **The margin stands at k ≤ 12**;
the paper's census caveat is resolved and the rebuilt PDF is pushed to the PR branch.
