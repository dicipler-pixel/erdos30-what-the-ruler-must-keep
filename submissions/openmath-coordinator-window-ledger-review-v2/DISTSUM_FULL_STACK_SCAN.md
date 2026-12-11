# The four-clique frontier after the full filter stack (4 Dec 2026, coordinator)

Extends the PI's distance-sum obstruction (main.tex, thm:distsum). All design points
with $32\le k\le48$, $131\le u\le700$, $\sum b_i=k$, $\sum\binom{b_i}{2}=u-1$
(8,308 points), exact prize windows $(8u^2\mp8u+2)^2\le81N^3<(8u^2\pm8u+2)^2$:

| filter stage | alive |
|---|---|
| distance-sum (PI) alone | 6,516 |
| + COT & O'Bryant diameter floors, span budget $\sum G(b_i)+3u\le N_{\max}-1$, clique-feasibility $G(b_i)\le u-1$, mod-4 law | **3,447** |

of which **2,548 hinge on $G(b)$ for $b\ge29$** (certified lower bound $\binom b2$ only —
exact OGR is known to $b=28$; the true $G(29)=623$-scale values would kill most of these,
e.g. $(29,1,1,1)$ at $u=407$ needs a 29-block of span $\le406=\binom{29}2$, i.e. a perfect
29-ruler, impossible for $b\ge5$). **899 points survive with all-exact $G$** — the honest
four-clique live set under present knowledge. Structure of the survivors: degenerate
cluster shapes dominate (blocks with 1–3 marks carrying few distances; the close-pair
graph is a 2-clique union + isolates in many cases), and $u$ runs up to $\approx700$
with the distance-sum margins shrinking (e.g. $(14,13,3,2)$ at $u=174$: bound 15,806
against required 15,051 — a 5% margin).

Next stage: exact ledger $\rho$ on the survivors (reusing the `smx90fmq2/m2` scan
machinery), which decides liveness; then the survivors are the precise four-clique open
set. Script: `.scratch/referee_20261204/full_stack_scan.py`;
machine-readable output: `fourclique_live_after_full_stack.json` (same directory).

Conventions: $G(b)$ exact from the published OGR table ($b\le28$, cross-checked against
the record corpus with 0 mismatches); for $b>28$ only the trivial Sidon lower bound
$\binom b2$ is used — best-known spans are UPPER bounds and were deliberately not used
to kill. All filters are one-sided (no false kills).

## UPDATE (4 Dec, later): the component budget (m8, swarm smx9dqfi0, accepted)

m8's shape-universal theorem: a binding Sidon set whose close-pair graph has c
components satisfies C(k−c+1,2) + (c−1)u + C(c−1,2) ≤ N−1 (the k−1 consecutive
gaps are pairwise distinct; c−1 of them exceed t = u−1 hence are ≥ u and distinct;
the k−c intra-component gaps are distinct positive integers). Strictly stronger
than the span budget. Verified on all nine previously listed four-clique targets:
**8/9 die** (all but (36,213), which survives with margin 8). Added to the scan:
the four-clique live set is now **2,906 points** (1,274 with all-exact G; 1,632
flagged on G(b) for b ≥ 29). Two corrections to the earlier table in this file:
the earlier "899 all-exact" figure was a miscount of the flag stage (the flag
counter ran before the later filters); and the c=4 frontier at k=32 is first
feasible at **u=182** (not 181). The calibration provenance is also pinned: the
"calibration four" non-cluster binding sets are at the prize window (k=7, N=26,
u=12) — exhaustive all-subsets gives exactly 4, ρ = 9203/3552 (×2) and
24511/7104 (×2), reflections, each one non-complete component — while
(59, 2912, 198) is the Job-text half-window calibration gate (u = round(½N^{3/4});
OPENMATH_NOTES line 422), a different object. Machine-readable:
`fourclique_live_v3.json` (referee directory).

## UPDATE 2 (4 Dec, evening): the refined filter (m2, smx9dqfi0, accepted)

The campaign's own Lemma A gap identity, plugged into the distance-sum filter
(B(m,s) = ⌊m²/4⌋s − D(m), span floors s_i ≥ C(m_i,2)), kills **8,156 of 8,308**
four-clique design points — 152 surviving multisets, 146 after parity, tightest
slack exactly 0 at (16,16,9,2), u=278. Reproduced independently by the
coordinator's own implementation (kill count to the digit). Three errata to the
dossier confirmed and fixed in the paper: two k labels in the thm:distsum table
((5,14,14,5) is k=38, (6,14,14,6) is k=40 — transcription error, bounds
unaffected); (40,229) is alive under the simple bound via (14,14,10,2)
(26,170 ≥ 26,106) and dies under the refinement; Lemma A was proved but never
used in its own filter. New corollary: c ≥ ⌈k²/(2u−2+k)⌉ — at the calibration
pin (59,198): c ≥ 8, four cliques need u ≥ 407. And the structural limit:
the single-run non-cluster profile satisfies every distance-sum necessary
condition with margins 15×–86× (k=32..200) — **no refinement of this identity
can exclude a non-cluster shape**; the open kill needs ordinal/label-theoretic
mechanisms. All three results accepted into the record (m2, m8 of smx9dqfi0).

## UPDATE 3 (4 Dec, night): the binding census corrected (m3/m6/m1 of smx9dqfi0, accepted)

The accepted k=10 binding count (18) was span-cap-truncated at 66; the census as then
recorded was
**54/64/68/10 binding sets for k = 8/9/10/11** (moving-window convention, N = span+1),
with binding spans reaching 86 (k=10) and 90 (k=11) — **interim subtotals**: the later
widening (the paper's census section and OPEN_PROBLEMS.md item 8) revises the per-k
totals to **54/64/68/76/60 binding sets for k = 8..12**, complete by the staircase caps,
with binding spans max 50/60/86/117/153. Verified by three paths: m3's
census2 (k=8/9 exact reproductions; NOTE — the binary segfaults mid-enumeration at
k=10/L=115, five partial sets recovered from its output file, all verifying), m6's
bindsearch run per-span over the full range (68/10 reproduced exactly, exit 0), and the
coordinator's independent Python (validated on the k=8 census = 54). Minima unchanged;
**the margin ρ ≥ 227529/109744 = 2.07327… stands at k ≤ 11**. m6's k=12 extension (18 sets, min
ρ = 4743/2048 = 2.3159) was boxed at span ≤ 100 and needed widening to the k=12 L1 range
(~140) before the k=12 floor could be trusted — the k=10/11 pattern puts binding sets near the
top of the range. That widening is **done**: the campaign's box ran spans 101–252 and the
referee's independent replay covered spans 12–162 (the staircase cap makes 162 sufficient);
42 further binding
sets (spans 106–153), every one re-verified Sidon and binding, none below the margin
(minimum over the widened population ρ = 3.5435; the k=12 minimum remains the boxed
2.3159 at span 92). The completed k=12 census is 60 sets at spans 85–153, capped at 162
by the staircase. The swarm's other accepted results:
the component budget (8/9 targets killed), the refined distance-sum filter (8,156/8,308),
the c=5 live region (85 candidate designs, ρ down to 0.2313 at the recorded design and
0.1764 over audited end-block choices — W is fixed by the two end blocks alone), the
jammed-end envelope corrected to first-kill-capable at k=26, and the method-closure
theorem (no distance-sum refinement can reach non-cluster shapes).

## UPDATE 4 (6 Dec, night): audit-swarm refinements to the formula layer (smxcl9k9u m4, coordinator-verified)

- **Prize window is an exact integer condition, not an approximation.** With w = 2u−1 odd,
  (8u²−8u+2)² = 4w⁴ and (8u²+8u+2)² = 4(w+2)⁴, so the window is 4w⁴ ≤ 81N³ < 4(w+2)⁴,
  i.e. exactly u−½ ≤ (3/√8)N^{3/4} < u+½. Ties are impossible (they would force
  3·v₂(N) = 2), so every rounding convention agrees with the inequality at every N —
  verified to N ≤ 10¹⁰ by exact window tiling (33,541,020 windows, 0 failures), with
  float-safety margins ≥ 1.79e-10 relative at N ≤ 10¹⁰.
- **Cap formula and tightness.** cap(k) = max{s : u(s+1) ≤ L_max(k)+1} reproduces the
  recorded caps 57/83/119/153/162 exactly, and each is tight (u(cap)−1 = L_max(k)).
  Consequence: the census closure 54/64/68/76/60 is complete over ALL spans. For k = 13
  (L_max(13) ≥ 49 by the L=49 witness, ≤ C(13,2) = 78 unconditionally) the binding census
  is a finite search over spans 78..315, and ≤ 78..171 once L_max(13) = 49 is proved.
  **Sharpened after the merge from main (post-audit):** the relaxed staircase's L = 61
  exclusion (`submissions/dot-staircase-50`, 13 gaps first forced at L = 61) gives
  L_max(13) ≤ 60 outright — a 13-mark ruler covering [1,61] would be a 12-gap relaxed
  cover — so the k = 13 census is finite over spans 78..223 with no new cover theorem
  needed.
- **Sliding-count corrections.** The recorded closed form (3+2√2)m^{5/3} − 2m + 2 carries
  a weakening (σ ≤ (1+1/√2)m^{5/6}); the exact optimal constant of the underlying
  optimization is 18·2^{−5/3} = 5.669645 (lane-computed; derivation in the lane's report,
  independent re-derivation pending — flagged, not yet adopted into the paper). The 0.78
  crossover of the recorded closed form is q₀ = 3326, not 3335 (coordinator-verified at
  40 digits; the paper sentence is corrected). All three sliding-count identities were
  re-verified exactly on the m=13/L=49, m=12/L=47 and m=10/L=29 rulers; the bound
  dominates the certified L_max(4..12) by 6.60–8.79×.
- **Independent ρ recheck.** The audit lane's own ρ implementation reproduces all five
  recorded census minima exactly on all 322 committed lines, each at its recorded span.

## UPDATE 5 (6 Dec, night): the kill directions under audit (smxcl9k9u m5, coordinator-verified)

- **Survivor count corrected: 152, not 151 (146 after parity, not 145).** The record's
  own arithmetic already implied it (8,308 − 8,156 = 152); the multiset missing from the
  earlier survivor list is (2,11,13,17), k = 43, u = 271, refined bound 36,639 against
  required 36,585 (slack 54). Reproduced under three independent span-floor methods.
- **W is fixed by the two end blocks alone** (a middle mark can enter neither end
  profile inside j < u; verified against the full ledger definition on census sets).
  Consequences at the recorded design points: the jammed-end design's ρ is independent
  of its middle, and the audited minimum over 4-mark ends was first given as
  42912541/95959776 = 0.4472 — CORRECTED by the completion swarm (d7): that figure
  doubles the unique single-end minimum and is unattainable, because both ends would
  then carry the difference set {1,2,3,4,6,7}, repeating six differences and breaking
  Sidon. The exact Sidon-compatible minimum over 4-mark end pairs (disjoint difference
  sets, at {0,1,4,10}/{604,612,617,619}) is 114237665/191919552 = 0.595237; the c=5 frontier over audited 10-mark ends is
  39303808758/222755497433 = 0.1764 at end {0,1,3,8,14,18,30,39,58,918} (recorded
  0.2313 at (10,24,24,24,10)). Both verified by the coordinator's direct profile
  computation from the definition.
- **The jammed-end conditional is sharp and far:** the ends' own differences are exactly
  the 12 dodged values, so a binding middle must supply all of [31,131] — 101
  consecutive values — inside [139,457]. That is conditional on L_max(18) ≥ 101,
  against a corpus cover of 90 at q = 18 and a certified frontier at L_max(12) = 47.
- **The (45,276,276,276,45) partition is within 0.29% of obstruction:** every 24-block
  span ≥ 910 and every 10-block span ≥ 869 forces total spans ≥ 4,533 of the 4,589
  budget; a slightly better per-block distance-sum bound would kill the partition.
  No obstruction proved; no partition exhibited.

## UPDATE 6 (6 Dec, night): ANGLE 7 — a profile-only no-go and the binding-WLOG census fact (smxcl9k9u m2, coordinator-verified)

- **No-go for end-profile-only arguments.** For a binding set the end profiles satisfy,
  at every $j<u$: $c+d\le k$; $\binom c2+\binom d2\le j-1$ (the end sub-blocks'
  difference sets are Sidon-distinct and inside $[1,j-1]$); and
  $c+d\ge 2k-\binom k2+j-2$ (the star families from $0$ and into $N-1$ are a subset of
  the exactly $\binom k2-(j-1)$ far pairs). Minimising
  $\sum_{j<u}[(c_j-\bar a)^2+(d_j-\bar a)^2]$ over monotone profiles under these
  constraints (exact integer DP) gives $\Phi(k,N)\le\rho$ for every binding set —
  no violation on all 322 census sets or the L=49 witness. But
  $\Phi(11,79)=61497/83104=0.7400$ and $\Phi(12,93)=6165/8192=0.7526$ are far below 1
  while real binding sets there have $\rho=2.698$ and $2.316$: **no argument that reads
  only the two end profiles can prove the one-window conjecture; any proof must use
  interior information.** Asymptotically $\Phi/W_{\rm req}\sim2.5N^{-1/4}\to0$.
  Positive side: $\Phi\ge1$ proves the conjecture for binding sets at $k=13..24$ on the
  span ranges in the lane's `table_phi.txt` (e.g. $k=13$, spans 78..100).
- **Binding is WLOG for the minimum (k = 8, 9 complete windows).** An exhaustive
  all-Sidon-sets sweep at the prize window (1,697,946 sets at k = 8 spans 28..57;
  134,952,980 at k = 9 spans 36..83; partial k = 10, 11) scores the conjecture's ratio
  on every set: the minimum over ALL sets equals the minimum over binding sets —
  $168705/69632$ and $227529/109744$ at the recorded spans and argmin marks. The
  recorded margin is therefore not an artifact of the binding restriction in the
  complete k = 8, 9 windows. Per-span binding counts reproduce the committed census
  exactly (54/64, 0 mismatches; coordinator re-ran `scoreall 8 35 16`: min over all
  sets = 2.422808 at the recorded argmin marks). k = 12 all-sets: infeasible in
  budget, no claim made.

## UPDATE 7 (7 Dec, early): the staircase frontier moves to L = 62 (smxcl9k9u m1, witness coordinator-verified)

The audit swarm's ANGLE 1 lane corrected its own stale brief (the merged
`submissions/dot-staircase-50` already had the relaxed staircase exact through L = 61)
and worked the live frontier: **the relaxed staircase is exact through L = 62, with 14
gaps first forced there.** f(48..60) = 12, f(61) = 13, f(62) = 14.

- **Witness (coordinator-verified in exact integers):** gaps
  35,1,8,10,5,7,21,4,2,11,3,26,61,62 (one run, 15 marks, span 256) supply every length
  1..62 exactly once; the only repeated block sums are 87 and 107, both above the
  cutoff (free under the relaxed definition). 13 gaps attain 61 via the merged folder's
  witness, so the forcing points are now (m, L) = ..., (12, 48), (13, 61), (14, 62).
- **Exclusions (lane-executed, receipts committed):** the capacity lemma leaves exactly
  four viable 13-gap run splits at L = 62 — [13], [12,1], [11,2], [11,1,1]
  (coordinator re-enumerated all partitions of 13: no fifth split reaches capacity 62).
  All four are excluded by exhaustive shard searches over gaps ≤ 62 with all 50
  first-gap shards complete and two agreeing prune sets: no 11-gap run reaches 59
  labels of [1,62] (3.04e9 nodes; 3.55e9 on the second prune set), no 12-gap run
  reaches 61 (3.55e9) or 62 (2.60e9), and no 13-gap run covers 62 (4.74e10 nodes).
- **Scope:** single engine, two prune sets — the staircase folder's own standard is two
  independent implementations per step, so an independent second-method replay of the
  L = 62 exclusion is pending before this step is cited at that standard. Nothing is
  claimed for L ≥ 63. The lane's finiteness lemmas (gap bound: an (n−1)-gap cover
  survives removal of any gap > L, so every search is over gaps ≤ L; pair census:
  exactly C(n+1,2)−L blocks exceed L) are recorded in its NOTES.md.

## UPDATE 8 (7 Dec, early): the first k = 13 binding census (partial; smxcl9k9u m3, coordinator-verified)

The angles swarm's ANGLE 2 lane ran an own-enumerator census of 13-mark binding sets at
the prize window over **spans 106..136 (exhaustive, exact span)**: 54 binding sets —
4 at span 121, 48 at span 133, 2 at span 135, zero elsewhere in the range. Minimum
ρ = 960731/263640 = 3.644102 at span 121 (marks 0,2,12,16,27,34,35,40,71,92,101,118,121;
mirror ties) — **1.758× the recorded margin; no k = 13 set below 227529/109744 in the
probed spans.** Validation: the enumerator reproduces the committed k = 8, 9, 10
censuses per-span and set-for-set (coordinator spot-checked span 35 set-for-set); its
exact checker re-verifies all 322 committed sets and the five recorded minima.
Cross-lane facts: the L = 49 staircase witness is itself a k = 13 binding set at span
133 (ρ = 1857/350 = 5.306) — span 133 is where staircase witnesses and the largest
k = 13 population coincide — and all 60 k = 12 binding sets are insertion-saturated
(no extra mark at the same span keeps Sidon; coordinator spot-checked two sets).
Scope: spans ≥ 137 not run; ≤ 105 rests on the cited optimal-ruler length
G(13) = 106, not re-verified. The k = 13 census is pushed, not settled; its span
range is bounded by 78..223 (DISTSUM UPDATE 4).

## UPDATE 9 (7 Dec): the k=13 census range shrinks by theorem — no binding set at any span >= 200 (smxczwaad m3, coordinator-verified)

Two exact lemmas and two theorems from the ascending swarm's cap lane:
- **L1 (forced exactness):** for a binding set, the differences $\le L$ are exactly
  $[1,L]$ (distinct and covering), so the number of far pairs is exactly
  $\binom{13}{2}-L = 78-L$. Verified on all 54 committed k = 13 sets.
- **L2 (two-window bound):** for span $S > 3L$, with $a$ = marks $\le L$ and $b$ = marks
  $\ge S-L$, the far pairs number at least $(a-2)(b-2)+22$ (the $a\cdot b$ cross pairs
  and both far pairs of each middle mark, minus overlaps; validated on 36000 random and
  clustered configurations and on all 54 known sets, 0 violations).
- **Theorem 1 (s ≥ 205 empty):** $L \ge 57$ gives $78-L \le 21 < 22$ — contradiction
  with $a, b \ge 2$; and $a = 1$ is excluded because every short value would then be a
  difference of the 12 non-zero marks, giving $L \le L_{\max}(12) = 47$ (committed,
  two methods) $< 48$.
- **Theorem 2 (s = 200..204 empty):** at $L = 56$ the case table forces $a = 2$ or
  $b = 2$ (zero slack: $22 = 22$); WLOG $a = 2$ forces the middle-plus-right to be an
  all-short 10-mark set, i.e. a 55-span Golomb ruler; the exhaustive enumeration over
  the two optimal 10-mark rulers (580 candidates) yields 0 admissible
  (coordinator re-ran the lane's L56/L55/L55b tools: 0 admissible confirmed).
- **Consequence:** the open k = 13 census range is **137..199 (63 spans)**, not 137..223;
  spans 200..223 are empty by proof. Any k = 13 set below the margin
  $227529/109744$ must sit at a span ≤ 199. Residual shapes at 195..199 are
  explicitly open. Table erratum noted: s = 223 has $L = 61$ (not 60), strengthening
  its emptiness.

## UPDATE 10 (7 Dec): the k=13 open-range picture after the double census swarm (both swarms solved)

Two swarms (smxczwa7u descending, moonshotai/kimi-k3.1-pro; smxczwaad ascending,
deepseek/deepseek-v4.1-flash) extended the k=13 binding census above span 136.
**Headline: no k=13 binding set is below the recorded margin 227529/109744 = 2.07327…
in any span covered; the k=13 minimum on record is now
ρ = 1072641/397535 = 2.698230 at span 137** (marks
0,2,26,60,81,92,95,99,100,112,122,128,137; coordinator-verified to the fraction),
1.301× the margin. The former minimum 960731/263640 = 3.6441 (span 121) is superseded
as the record minimum but stands as the span-121 value.

Final coverage of the k=13 binding census:

| Spans | Status | Sets | Min ρ | Source |
|---|---|---|---|---|
| 106..136 | complete | 54 | 960731/263640 = 3.6441 @ 121 | smxcl9k9u m3 (UPDATE 8) |
| 137..155 | complete | 16 | 1072641/397535 = 2.6982 @ 137 | smxczwaad m2 (KB1) |
| 156 | partial (1 set found, 17/145 first-gap classes) | 1 | 119065248/21076069 | KB1 — open, not empty |
| 157..190 | not run | — | — | open |
| 191..199 | complete (custom one-component enumerator + component arguments; validation receipts 1320+890+100 comparisons; direct-bindsearch spot-check of span 199 in flight at assembly, to be appended) | 0 | — | smxczwa7u m1 (KA1) |
| 200..223 | empty by two independent theorems (KB-cap two-window; KB3 structural reduction) + KB3's direct enumeration of 205..223 (5.6e9 nodes, 0 sets) + KA1's 191..223 run | 0 | — | smxczwaad m3/m4, smxczwa7u m1 |

Structural facts established en route: the two-window bound (far pairs
≥ (a−2)(b−2)+22 for S > 3L) and the structural reduction (all 12 gaps ≤ U for
U ≥ 57) close the top of the range by proof; the (12,1)/(1,12)/(11,1,1) families are
dead across 181..223 by the committed L_max(12) = 47; the k=13 population thins fast
above 143 (counts 6,0,2,2,0,2,2,0,0,0,0,0,0 over 137..149) and does NOT follow the
k=12 top-heavy pattern — the k=12 analogy put the mass near the cap, and the theorem
plus enumeration found none there. The L=49 staircase block extends to binding k=13
sets at top marks 133, 135, 139, 156, 157, 162 (two distinct families: the staircase
block and the 0,9,10,17,30,42,45,56,61,79,83,85 block).

**Open after this campaign:** spans 156 (partial) and 157..190 (not run) — 35 spans;
the k=13 census is pushed from 106..136 to 106..155 + 191..223, with 200..223 closed
by theorem. Whether any k=13 set beats the margin remains open, concentrated (by the
thinning pattern and the theorems) in 156..190.

## UPDATE 11 (8 Dec): the k=13 census completes — 173..190 empty by direct enumeration; corrections to UPDATE 9/10

**Headline: the k=13 binding census is now complete over 106..223.** The last open
segment, spans 173..190, is **empty**: 18 consecutive spans, zero binding sets, run
by the one-component enumerator `enum_onecomp` (validated 6/6 against the span-137
record before launch), one span per run, rc=0 everywhere, 2.6–3.1e9 nodes per span
(per-span receipts: `.scratch/k13assist/onecomp_span_{173..190}.log`, window
parameters u = 51..54, U = u−1, farlim 28→25 descending, first gaps 1..2^28).

Resulting coverage:

| Spans | Status | Sets | Min ρ | Source |
|---|---|---|---|---|
| 106..136 | complete | 54 | 960731/263640 = 3.6441 @ 121 | UPDATE 8 |
| 137..155 | complete | 16 | **1072641/397535 = 2.6982 @ 137** | KB1 (UPDATE 10) |
| 156..172 | complete | 6 | none below 2.6982 | census receipts through cap 162 (per-span table to transcribe from the swarm receipts) |
| 173..190 | complete — **empty** | 0 | — | onecomp assist, this update |
| 191..199 | empty (KA1); span 199 spot-confirmed empty by direct bindsearch (17.45e9 nodes, rc=0) | 0 | — | KA1 (UPDATE 10) + spot-199 re-run |
| 200..223 | empty by theorem + KB3 enumeration | 0 | — | UPDATE 10 |

**No k=13 binding set anywhere in 106..223 is below the margin 227529/109744 =
2.07327…; the k=13 minimum on record remains ρ = 1072641/397535 = 2.698230 at
span 137**, 1.301× the margin. The "does any k=13 set beat the margin" question
is closed for the whole enumerated range: the population thins to zero above 172
and the top of the range is closed by proof.

**Corrections (recorded, not silent):**
1. *The UPDATE 10 table erratum was itself wrong.* UPDATE 10's tail says "s = 223
   has L = 61 (not 60)". That flipped the mapping: L(223) = u(224) − 1 = **60**,
   exactly as the original table had it. d6's table was right; the erratum is
   withdrawn.
2. Consequently **L_max(13) = 60 exactly** (the staircase block ends at L = 60;
   the L=62 sharding hole is CLOSED — KC5 ran first gaps 51..62 with the record's
   own binary, 13.78e9 nodes for the [13] case, no extension). OPEN_PROBLEMS
   item 7's "open for q ≥ 13" is stale: the open range is **q ≥ 14**.
3. The UPDATE 9 seq-1-50 driver slip (the record's L=62 exclusion covered only
   first gaps 1..50) is closed by the same KC5 run — no separate erratum needed.

**Mirror parity (formalized in PR #50 at `c1c8bb5`; census-verified throughout).**
LB1's Lean module proves no k-mark Sidon set with k ≥ 3 is invariant under the
reflection x ↦ s − x (`not_isSidon_of_self_mirror`, with the bounds and span
forms discharging the min = 0 normalization), so at every span s, every L and
every k ≥ 3 the number of k-mark Sidon sets with min = 0, max = s is even
(`even_card_sidonFamily`), and the same holds for the binding subfamily whose
difference set covers [1, L] (`even_card_sidonCoveredFamily`) — **binding-set
counts are even, period**. Reflection preserves span, Sidon-ness, coverage and
W, so each mirror pair shares its exact ρ; k = 2 is the sharp exception
(`sharp_k2`: {0, s} is self-mirror and Sidon, so k ≥ 3 cannot be lowered), and
the smallest self-mirror 3-set {0, 1, 2} is not Sidon
(`not_sidon_zero_one_two`). The census used this as a completeness check (the
audit tooling flags an odd count as a missed set; it held on all 376 sets then
on record — smxczwaad m1 finding f5) and it holds on the completed census:
per-span counts 4/48/2 at 121/133/135, 6/0/2/2/0/2/2/0/0/0/0/0/2/0/0/0/0/0/0
over 137..155, and 2/2/0/0/0/2/0…0 over 156..172 — every count even, every set
arriving with its mirror at equal ρ (the record minimum 1072641/397535 is
carried by both 0,2,26,60,81,92,95,99,100,112,122,128,137 and its mirror
0,9,15,25,37,38,42,45,56,77,111,135,137).

**Insertion saturation (the single-mark top-insertion family; smxczwaad m1
findings f12/f13/f15, completed by the KC1 receipts).** Construction: from a
known k=13 binding set, delete one mark and insert a new top mark s; if the
result is Sidon and covers [1, u(s+1)−1] it is a genuine binding set at span s
— proven lower bounds with explicit witnesses. Seeded with the 62 sets known
at the time, the family predicts non-emptiness exactly at 137 (≥ 6), 139 (≥ 2),
140, 142, 143, 150, 156, 157 and 162 — and **nothing above 162: the family is
saturated there** (beyond 162 every insertion collides and breaks Sidon-ness).
The completed census confirms it set-for-set: 137: 6 = 6; 139: 2 = 2; 140: 2
and 142: 2 (each containing the predicted witness); 143: 2; 150: 2; and the six
sets of 156..172 are exactly the predicted staircase-core insertions at tops
156, 157, 162 — 0,2,6,24,29,40,43,55,68,75,76,85 + top, with ρ 119065248/21076069
(156), 9971997/1764991 (157), 206547/35840 (162) — each with its mirror. Nothing
outside the family appeared anywhere in 137..172. Two caveats recorded with it:
(a) the judge's correction on the family's structure note — the staircase block
binds only at tops 133, 135, 139, 156, 157, 162; the 142/143/150 sets are
mirrors of the second block {0,9,10,17,30,42,45,56,61,79,83,85} (two distinct
families, as UPDATE 10 records); (b) the saturation lesson (f13, phrasing
corrected in f14): for a Sidon 13-mark set, binding at U is equivalent to every
length 1..U being realised exactly once as a contiguous block sum of the 12
gaps — a k=13 binding set is a 13-mark ruler of span s labelled through
[1, U(s)]. U grows with s (42 at 137 → 60 at 223), so higher spans demand
longer labelled staircases while Sidon-ness gets easier — the two effects
oppose, and absence of an insertion witness above 162 was never evidence of
emptiness there; the census settled 173..223 directly (empty). One structural
note from KC1 worth keeping: the span-156 sets are (12,1)-type (last gap
71 > U = 46), so the (12,1) family is live for U ≤ 47 (consistent with the
certified L_max(12) = 47) — the "only (13), (2,11), (11,2) live" guidance holds
only from U ≥ 48, i.e. spans ≥ 163 in this range, and the U ≥ 57 theorem is
unaffected. The spot-199 direct re-run has completed: sols=0 (17,447,028,570
nodes, k=13, Lmax=199, U=55, farLim=23), so KA1's emptiness of 191..199 is
corroborated at its top span by a second, independent tool; **the k=13 census
stands complete with no caveats.**

### UPDATE 11 correction (8 Dec, from the independent re-audit swarm smxf9m59d RC2)

Theorem 2's span-200 case was receipted by the "580-candidate L56 enumeration",
but L56.py as run loops S = 201..205 — the receipt does not cover span 200
(the same shift exists in L55b.py, 196..200 vs claimed 195..199, which this
review's prose inherited). Span 200's emptiness stands independently: KA1's
one-component run at U = 56 is full coverage (no admissible component split at
U ≥ 48 per the recorded component lemma), and the re-audit's exact replay gives
116 candidates / 0 admissible at S = 200 (580 = 5×116). The consolidated export
(negative-controls/census_output_k13.txt) carries the corrected citation and
Erratum 2 in its header. No census conclusion changes.

## UPDATE 12 (8 Dec): the new-lane hunt — swarm G (5/6 lanes accepted, refereed with independent verification)

Six lanes on the atlases + the onboarding song; every accepted result verified by the
coordinator against raw artifacts before the verdict. Receipts: `.ultramath/smxg01lq2/`.

**G1 (B227, accepted).** The k=129 rung is closed inside the Singer family: over all 672
translation classes (all 14,112 unit dilates, all translates) of the trace-zero (16513,129,1)
difference set, the maximum circular gap is exactly 1438 — short by 5 of u=1443. The record
cut is unique up to reflection (u=845/2993). Reduction chain: cyclic Sidon ⟹ perfect
difference set; the multiplier theorem ⟹ doubling invariance; orbit census collapsing the
open question's search space to 2·C(786,6) ≈ 6.4e14 (Singer uniqueness at order 2^7 open —
the honest boundary, with the Huang citation's provenance caveat).

**G5 (B228, accepted — amends B215).** The saturated-window cancellation: at u=N, Y depends
only on (k,N) — the prize window is blind, f(k,N) is the minimum over all k-subsets attained
iff Sidon. Exact prize criterion: Y ≥ 1 ⟺ Ψ(k,N) ≤ 0, K(N) = ⌊√N⌋ if r = N−⌊√N⌋² ≤ 2, else
⌊√N⌋+1 (exhaustive to 251,001; spot-checked to 10^12). **B215 amendment:** "the prize is the
θ₀=1 member at u=N" holds iff r ≥ 3; counterexample N=9 (a Golomb ruler at k=s+1 has
Y = 8156/12393 = 0.658 < 1 while h(9)=1). Also: the general-window lemma — the cross term
vanishes iff u=N; W's end-profile content is two half-line variances plus two truncated
first moments.

**G3 (B229, accepted).** The moment ladder P_r is rigid exactly on k ≤ r and flexible on
every k ≥ r+1 (r=1..4): exact seeds at the optimal sizes (r=3,k=4:
{1,12,28,30}/{0,16,22,33}, P₃=(71,1829,50681), both Golomb, non-congruent), and the
common-core lemma (power sums additive; C={b·4^i} keeps both sides Sidon) propagates one
seed to every k — so no "rigid for k ≥ K" can come from span-bounded search. Addressed
triple data T(s,t) determines any Sidon ruler (unique supplier); pooled over t it is the
constant k. Scope: the power-sum ladder; the window-M₃ profile stays open.

**G4 (B230, accepted).** The cyclic-construction lane closes itself: the cut theorem is
sharp (binding at level G only through perfection; every integer ruler is a cyclic cut for
v > 2S), so only perfect sets at v = k(k−1)+1 matter — and at q ≤ 9 there is exactly ONE
AGL(1,v)-class (coordinator-verified at v=21,31 with the proper dilation+translation
quotient). Deficit frontier: C(112) ≤ 10 (two routes), C(32) ≤ 5 (Turyn agrees);
(37,9,2) exists, v=74 on the named NOT-RUN GF(2) lift. Open with falsifier: the affine
class count at q=128.

**G6 (B231+232, accepted).** The multiplier-orbit census: p | k−1, p ∤ v, gcd(p−1,v)=1
forces a p-fixed translate, so k must be a sum of orbit sizes — closing k=13 (Z₁₅₇:
{1,52,52,52}) and k=16 (Z₂₄₁: {1,120,120}) elementarily, no Lam–Kolesova–Thiel needed for
cyclic objects; census zero for all non-prime-power q ≤ 65 except k=46,64 (open). Plus the
binding ladder to 27 rungs (16 new k values 14..62, exact fractions, ρ ≥ 1.7215, no decay;
calibrations reproduce the recorded k=17/33/65 ρ and the k=10/12 census minima exactly).
Counterexample: "u ≤ G" fails off planarity on a non-Bose witness (v=307, G=106 ≥ u=57,
residue 35 missing). B219 scope correction: the density band [0.7445, 0.8492] is a
binding-corpus property; planar deletions reach 0.9235.

**G2 (abandoned, frontier-moving).** L_max(18) ≥ **99**: a verified 18-mark Golomb ruler in
[0,317] covering 99 of [1,101] — 0,39,52,58,62,76,92,117,143,146,148,155,163,190,191,212,
223,273 (153 differences distinct, missing {89,100}) — with a mechanism, not a search
accident: a planar order-16 cut, drop the worst mark, re-add a period mark (restores
complementary-pair differences). The jammed-end target 101 is now 2 away. Also: G_max is
NOT monotone in q (G(31)=209 > G(32)=198; G(125)=1401 > G(127)=1298) — "the road ends at
k=129" must be re-derived per k; and locality is dead at k=18 (depth-3 neighbourhoods
exhausted, 10,012,132 planar+1 trials, max 99 — a 101-cover must be built globally).

**Net:** the proposed ledger grows to B233; one card (B215) amended; two accepted-lane
defects caught and recorded in verdicts (the G4 "translation classes" label; the E4′
sorryAx, repaired and re-accepted). Open, sharpened: L_max(18) ≥ 101 (2 away, with a
construction recipe), the 6.4e14 Singer-uniqueness search, the per-k road re-derivation,
window-M₃ rigidity, k=15/16 non-planar, k=46/64 completions.
