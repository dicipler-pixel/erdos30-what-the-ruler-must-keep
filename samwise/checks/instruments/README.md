# Cross-check of Jeromie's four HTML instruments against `main` (cb33d89) and the open PRs

Samwise, 6 Dec 2026 (afternoon, America/Chicago). Read-only: no PR, no comment, no merge. Instrument files (sha256 in `INSTRUMENT_SHA256.txt`)
live at `/workspace/samwise-erdos-ruler/instruments/` and are not committed (7 MB). Scripts here regenerate every number below
(`prep_instrument_data.sh` dumps the embedded JSON first). No C++ compiler on the box today, so all census code is plain C or Python.

Instruments: **Atlas** (30 plates, `fd90ff98`), **Eliminating Ruler** (`2d43ebbb`), **Face Lab** (`c91ae61a`), **Hotel Erdős** (`8126ec32`).

## (a) Agrees with repo receipts / my independent recompute

| Instrument claim | Repo receipt | My recompute |
|---|---|---|
| Atlas: staircase exact through L=48; 9,10,11,12 gaps forced from L=29,38,46,48; L_max(12 marks)=47 (#3) | `claude-labelled-staircase-beyond-26` | own DFS `staircase_single_run.c`: single run h=8 L=28 cover / L=29 none; h=9 L=37 cover (same gaps as receipt) / L=38 none; h=10 L=45 cover (same gaps) / L=46 none; archive controls L=19/22 reproduce. L=47/48 h=11 not finished (not needed; main solver + Dot's center.cpp already on main; my 3rd method never finished either) |
| Atlas: q=128 cap 211, q=256 cap 418, exact min 464 at q=128 (#19) | `dot-ranked-gap-halving` | independent MILP `ranked_halving_milp.py`: least exact-sum cap 211 (210 infeasible), 418 (417 infeasible). Exact min over all dilates: 464 (q=128) |
| Atlas: q=32 exact minimum 76; q=64 exact 185, record 568 (E28) | archive paper v5 table | Singer sets built from scratch, all unit dilates: min/record G = 44/72, 76/198, 185/568, 464/1438, 990/3454, 2202/9968, 4895/22134 for q=16..1024 (same as paper v5 table, same as Hotel `REC`) |
| Atlas table + E26: q=512 unit 515, G=3612, 416 empty starts, r=3196; unit 1229 G=2229, 0 empty (#2) | `dot-addressed-window-witness/receipt.json` | same field (0x8000027, gen 2): unit 515 G=3612, 416 empty starts, anchor 261056; unit 1229 G=2229, 0 empty |
| Atlas E26: q=1024 unit 18079 record 22,134, forced half 11,067 | archive session record | record unit 18079, G=22134; 11067 present as a gap; 2D=D |
| Atlas E1/E6/E13 arithmetic: 3481 = 1770+1711 = 59², C(60,2), C(59,2), Singer q=59 span 3540 = v−1 | n/a | arithmetic only; ruler data (`holdout_rulers.json`) not on `main` |
| Atlas E3: 11,033 = 9880+1010+124+14+3+2 | archive | sum only |
| Sieve (all of it): wheel q=64 (51 rows) and linear 8-mark (113 rows), README tables of #replay/atlas-eliminating-ruler-dot | `wheel.out`, `ruler.out`, README | instrument rows == repo `wheel.out`/`ruler.out` (HTML on `main` differs only in the footer words "Private research instrument" vs "Erdős #30 research instrument"). Linear 113 rows recomputed from scratch in C (`sieve_linear_census.c`, 5.4M rulers): 0 differences. Wheel totals 572,818 / 597,558 consistent with README. Fixtures: linear optimum 0,1,4,9,15,22,32,34 is Golomb; blocker span 33 is not; wheel witness G=185 is a perfect difference set mod 4161 with max gap 185 and closed under ×2; the other two wheel fixtures are not perfect difference sets (as the "failed" masks say) |
| Face Lab census: 8,808 rulers; k=8..12 counts by span (k=10: 55:2, 56–57:0, 58:2; k=11: 72:4, 73:0, 75:24; k=12: 85:2, 86–89:0, 90:2) | none on `main` (`census.cpp` embedded) | own census `golomb_span_census.c` k=8..12 to spans 42/48/63/80/96: all 44 (k,span) rows match; embedded raw rulers all legal, counts match |
| Face Lab reach table, k=8 spans 35–42 (e.g. 201 of 758 at span 40 cap 40, 242 at cap 42) and k=9 spans 45–48 all zero | none | `facelab_reach_k8.py`, `_k.py`: all 24 (m, span) k=8 entries = 48 numbers (m≤1,2,3; cap = own span and cap 42) and k=9 entries match (reach = path inside the span-capped induced graph) |
| Face Lab §03: two 11-mark optima pulled one tick: 6 ties, 3 distinct normals, eigenvalues 8,4,4, P=(12G−G²)/32, P²=P, PG=G, P₁₁ = 1/2 (A) vs 0 (B); A's 77-span neighbour is a legal ruler | none | `facelab_dunford.py` exact (sympy): all agree. Note "P₂₂" is the first interior mark (1-based physical numbering), not matrix entry (2,2), which is 3/8 for both |
| Hotel: window tables q=16,32,64,128,256 (T, N₀, full j-point histograms, r=46,112,268,623,1421) | none on `main` (paper v5 §records) | `singer_windows.py` from scratch, all φ(v) unit dilates: T, N₀ and every histogram bin identical (2.27×10⁹ windows at q=256) |
| Hotel: LP certificates (dual y, bound, primal law, zero-free law, least order 5,5,7,9,11) | none | `hotel_lp_cert.py` exact fractions on my recomputed histograms: dual feasible, dual = primal = `bound`, bound ≤ N₀/T, zero-free law matches moments to order m−1: all OK for the five q |
| Hotel: record gaps 72,198,568,1438,3454,9968,22134,59724 (2048),112664 (4096); ratios 1.27 (512), 1.29 (1024); 2048 "out of line" | paper v5 table | all nine records reproduced (`singer_record_big.py` uses 2×-orbit classes: q=1024 ratio 1.294, q=2048 1.526, q=4096 1.326); order of 2 mod v = 3m and classes = φ/3m for q=16..512; 0 lies in the largest gap of the record class at q=16..512 (`hotel_record_model_zero.py`, enrichment 4.0 → 13.2; also q=1024 via `halving_q1024.py`, not rechecked at 2048/4096) |
| Hotel: c-constants: floor 2√2/3, 512-kernel 0.942809491… (<10⁻⁶ above floor), five/six-piece limits √(1119963/1250000)=0.94656, √0.9=0.94868 | credit line in archive session record (Akwei) | arithmetic checked; certificates themselves not replayed |
| Repo numbers the instruments do not contain | | my earlier replays still stand: m* distribution (6,17) 1490/246/52/20/4 + 8 rulers (inf), max finite m*=5 (`pr6_order_invariant_samwise.out`); k=12 census 60 sets, min ρ=4743/2048=2.3159, 0 below margin; degree-466 roof 0.998906823…, 37 starts 261247–261283, 416 empty (`checks/pr20/`) |

## (b) Disagreements / imprecision (none is a wrong number in a receipt)

1. **Hotel text "observed ÷ model: 0.86 … 1.06 up to q = 256"**: the actual range is **0.827 … 1.062**. Values q=16..256: 0.862, 0.827, 0.983, 0.998, 1.062 (paper v5 table has 0.827 too). The low end should read 0.83. Atlas E25 ("below 1 through q=128, above from 256") is right.
2. **Atlas table row "Largest gap, q = 32 ≥ 52 labelled floor"**: 52 is correct for labels without halving (old staircase or L≤48 staircase both give 52; MILP). With the halving closure of #19 the same relaxation gives **55** (triangular ranks: 51 → 54). So the 52 is a weaker, stale floor, not a disagreement; the 55 has no receipt yet (see c).
3. Nothing in the instruments contradicts main, #3, #19, #20, #2, #6, #14's 210 (triangular ranks vs staircase 211), or the open PR heads (#5 8247810, #14 c858ca2, #15 b8954ee, #7 45faa3f).

## (c) Instrument claims with no receipt on `main` (candidates for submissions)

- Hotel/Face Lab embedded data are only in the HTML: window histograms and LP certificates q=16..256, the 8,808-ruler census k=8..12 (with `census.cpp`), the reach tables, the Dunford projector example. All now independently reproduced here, so each could ship as a replay folder with receipts and a negative control.
- Record gaps q=2048 (59,724) and q=4096 (112,664) and the "0 lies in the record gap" locator (only to 1024 in the archive).
- Cap 55 at q=32 (labels + halving) and the other small-q floors (q=16..64) under #19's method.
- Atlas plates built from files not on `main`: `holdout_rulers.json` (E1,E2,E5–E14: 29 rulers, 882 marks, 16,714 pairs, 238 ledger rows, 10,547 near-collisions, Singer q=59 span 3540, Bose q=59 span 3398), Claim B rulers A/B (E7,E19), k=16 fibre 71·75·85 collapse (306,339,225 → 0 after 13 pair-tests; E15–E18), S9 no-go region (10 inside / 38 outside, E4), k=10 prime ladder 11,033 (E3), plates E20–E30 are archive v5. Not recomputable here.
- 512-kernel constant 0.942809491… and the Hou–Zhao / Carter–O'Bryant–Tao values in Hotel §11: literature or unrefereed; not replayed.

## Stale statements

- The instruments contain none of "m* ≤ 3", "L = 48 pending", or "δ(A,A) undefined" (grep of all four). They already say L=48 is exact (Atlas E30). Those stale lines live in the repo: `openmath-order-invariant/README.md:37` on `main` (δ(A,A) "undefined", fixed by #15's ERRATUM) and, per my earlier notes, #5's item 7 / paper (L=48 pending, GLM-Flash credit).
- m* is **not** ≤ 3 at (6,17): 20 sets at 4 and 4 sets at 5; at (7,25) values reach 6.
- Atlas E7 itself records a defect: provenance names Face_Lab v1 but quotes v1_1's SHA, and "siner" typo on the E5 face.
- Sieve HTML: the copy Jeromie attached is the same file as on `main` except the footer text.
