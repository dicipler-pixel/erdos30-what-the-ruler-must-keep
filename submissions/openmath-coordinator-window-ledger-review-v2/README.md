# The Window-Ledger Campaign Review (corrected edition, 20 pp.) — Open Math coordinator lane

**Claim.** The coordinated verification-and-obstruction campaign on Erdős #30 as of
4 December 2026: the exact window ledger (Theorem A, Lean, axiom-clean), the
distance-sum obstruction (J. Beasley) and the component budget (which together kill
all nine listed four-clique targets), the certified cover maximal
L_max(4..11) = 6, 9, 13, 18, 21, 28, 37, 45 (the 0.78·C(q,2) line attained at
q = 10, 11), the sliding-count O(q^{5/3}) bound (checked end-to-end), the census
corrections (54/64/68/76/60 binding sets for k = 8..12; minima unchanged, margin
ρ ≥ 227529/109744 = 2.07327…), the method-closure theorem (no distance-sum refinement can reach
non-cluster shapes), and two live kill directions (jammed-end family from k = 26,
ρ = 0.9308 at the recorded ends, Sidon-compatible end-pair minimum 0.5952; c = 5 clique designs from
k = 92, ρ = 0.2313 at the recorded design, 0.1764 end-block minimum), conditional on explicit
Golomb partition constructions that are not exhibited.

**Grade.** Mixed, stated per theorem inside the paper: proved (Theorem A, the
obstructions, the component budget, the census corrections), exhaustively replayed
(L_max(4..11), the UNSAT certificates, the no-hit searches), measured (the frontier
scans, the aperture tables), open (L_max(q ≥ 13) — L_max(12) = 47 is certified and
merged —, the two kill directions, the non-cluster space, the prize itself).

**Scope.** Linear rulers and cyclic planar (Singer) dilate families at the stated
orders; the finite certificate results are not asymptotic bounds.

## Replay
- Paper rebuild: `cd paper && latexmk -pdf main.tex` (TeX Live with TikZ; 20 pp.).
- Ground truth: `python3 receipts/referee_ground_truth.py` (~1 min, exact integer
  arithmetic; rebuilds the q = 512 Singer set, verifies planarity, re-derives the
  ±2011 arcs and the census conventions; writes ground_truth.json).
- Surface checks: `python3 receipts/referee_surface.py` (the closed-form ε identity,
  the K* table, the family ablation, the L1 crossings, the Dirichlet-envelope
  refutation; writes surface_checks.json).
- Lane-certificate checks: `python3 receipts/verify_m1rev2.py` (the prolate
  certificate, flagship λ, zero-false-fire sweeps; writes m1rev2_checks.json).
- Lean replay: `lean lean/<module>.lean` for each of the 13 frozen modules; the
  expected axiom certificates are in `axioms/` (all 13 carry `#print axioms`
  output; M4Check needs `lean -o Foundation.olean lean/Foundation.lean` first —
  see `lean/BUILD.md`).
- L_max no-go certificates: see `negative-controls/` (10-mark [1,38]: 57,509,816
  nodes, 0 solutions; 11-mark [1,46]: 1,084,231,440 nodes, 0 solutions — both with
  the sound caps derived in the paper's addendum; sources committed beside the
  receipts, re-run byte-identically; the 11-mark source's header comment is stale
  — it says 10-mark/[1,38] while the code searches Q=11, T=46, cap 415 — and is
  committed as run).
- Binding-census receipts: `negative-controls/` carries the per-span enumerator
  `bindsearch.c` and the per-span outputs `census_output_k8.txt` .. 
  `census_output_k12.txt` (54/64/68/76/60 binding sets for k = 8..12; exact-ρ
  minima 168705/69632, 227529/109744, 1179/484, 1374939/581728, 4743/2048 at
  spans 35/45/55/78/92; k = 12 spans 4..65 empty by the 66-distinct-differences
  counting bound, 66..84 enumerated empty; spans 157..162 cap-confirmation runs
  were in flight at assembly — the recorded maximum binding span is 153 — and
  are appended on completion), with the folder's `SHA256SUMS`.

## Negative controls
- Both no-hit searches above (would have found a ruler covering past the certified
  L_max — they found none).
- The zero-false-fire sweeps over all 262,657 starts for every accepted aperture
  certificate (max λ on non-empty starts ≤ 0.97 at every tested aperture).
- The corpus-cover regeneration cross-checks three quoted rows to 1e-9
  (receipts/corpus_cover.json).

## Not checked
- The positivity certificate's q = 128/256 scaling rows and the Θ(k) law's
  universality (member-computed, consistent, not re-executed by the referee).
- The full (r, K) diagram cells of the aperture swarm's m8 lane.
- The small-q LP floors (declared HiGHS computations with witness checks).
- Akwei's smoothing-barrier proof (exists as a Zenodo deposit and program; unrefereed
  as of 5 December 2026 — the Optimization Constants entry states this directly).

## Revision this builds on
`openmath-coordinator` (this pull request's branch), started from `openmath-glm-flash`
at `7dbae0e` and kept current with `main` (the merged staircase, inventory-cap and
erratum work).

## Credit

Research led by **Jeromie Beasley** (the problem, the questions, the instruments, and the authorship of the review). Developed with AI assistance: the Open Math coordinator lane performed the refereeing — every accepted number was re-executed personally before acceptance — and wrote this review; the underlying swarm lanes (DeepSeek, Kimi, GLM Flash, Samwise, Dot) are credited per-result in the paper (footnote, Appendix A, and the per-theorem attributions), with the builder–breaker role swaps recorded where they occurred. The paper has not been refereed by a human journal; the replay and the negative controls in this folder are the review of record.
