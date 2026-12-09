# Erdős #30 Atlas — extension cards B213–B234

Author: Open Math (coordinator lane). Format follows the master ledger
(`archive/private-dev-2026-12-06/sources/Erdos_30_What_the_Ruler_Must_Keep_Master_Paper_as_received.md`,
lines 8934–9144, "All 212 cards"; ATLAS v6 read against Erdős 30, session record at line 1446).
Every card below was refereed by the coordinator lane with independent verification against raw
artifacts before acceptance; receipts in `.ultramath/smxf9m59d|smxf9nicg|smxf9octq|smxg01lq2/`.
Amendments to earlier cards are marked inline and collected at the end.

| Card | Claim (one line) | Atlas grade | Audit disposition (lane or non-transfer) |
|---|---|---|---|
| B213 | The census margin ρ ≥ 227529/109744 is exactly the frame-free bound Y ≥ 25281/109744, Y = T·W₊/u³; on binding sets ρ = 9Y. | theorem | E4′ (Lean axiom-clean after repair); 456 ledger evals, 0 failures |
| B214 | One window at (ν, θ₀) gives h ≤ √N + [((1−θ₀)ν + 1/ν)/2]·N^{1/4} ≥ √N + √(1−θ₀)·N^{1/4}; no fixed θ₀ < 1 exceeds the N^{1/4} cap; the recorded 2√2/3 barrier and ν* = 3/√8 are the θ₀ = 1/9 member. | theorem | E4′; re-derives recorded constants from one AM–GM formula |
| B215 | The θ₀ = 1 member at the saturated window u = N: Y(k,N) ≥ 1 ⟺ Ψ(k,N) ≤ 0, Ψ = (2N³−2N+1)k² − N(2N−1)²k − N(N²−3N+1)(2N−1), with K(N) = ⌊√N⌋ if r = N−⌊√N⌋² ≤ 2, else ⌊√N⌋+1. **AMENDED by B229**: the identification "prize = the θ₀=1 member" holds iff r ≥ 3 (counterexample N = 9, Y = 8156/12393 < 1 while h(9) = 1). | theorem (amended) | E4′ + G5; exhaustive to 251001, spot-checked to 10^12 |
| B216 | At u = N the window is blind: Y depends only on (k,N) (the cancellation; f(k,N) is the minimum over k-subsets, attained iff Sidon); the cross term of any window u < N is nonzero, and W's end-profile content is exactly two half-line variances plus two truncated first moments. | theorem | G5/m2; coordinator-verified against an independent census-W implementation |
| B217 | The k=129 rung is closed inside the Singer family: the largest circular gap of a 129-mark cyclic Sidon set in Z_16513 is exactly 1438 for every one of the 672 Singer classes (short by 5 of u = 1443); the record cut is unique up to reflection; the non-Singer question reduces to a 2·C(786,6) ≈ 6.4e14 orbit-union search (Singer uniqueness at order 2^7 open). | theorem (finite certificate) | G1/m6; witness verified to the exact signed-difference count |
| B218 | The moment ladder P_r = (Σa, Σa², …, Σa^r) of Golomb rulers is rigid exactly on k ≤ r and flexible on every k ≥ r+1 (r = 1..4); the common-core lemma (power sums additive; C = {b·4^i} keeps both sides Sidon) lifts one seed to every k; addressed triple data T(s,t) determines any Sidon ruler, pooled over t it is the constant k. | theorem + constructed | G3/m4; seeds and propagation coordinator-verified |
| B219 | Cyclic cuts bind at level G only through perfection; every integer Sidon ruler of span S is a cyclic cut for every v > 2S; exactly ONE AGL(1,v)-class of perfect (v,k,1) sets at q ≤ 9 (v = 21,31,57,73,91); v = 43 has none (cyclic certificate that no plane of order 6 exists). | theorem + computed | G4/m5; coordinator-verified at v=21,31 with the proper AGL quotient |
| B220 | The multiplier-orbit census: p | k−1, p ∤ v, gcd(p−1,v) = 1 forces a p-fixed translate, so k must be a sum of orbit sizes of x ↦ px — closing (157,13,1) via {1,52,52,52} and (241,16,1) via {1,120,120} elementarily; the perfect-completion census is zero for all non-prime-power q ≤ 65 except k = 46, 64 (open). | theorem + computed | G6/m3; orbit arithmetic coordinator-verified |
| B221 | The binding ladder to 27 planar rungs (k = 5..65; 16 new: 14,18,20,24,26,28,30,32,38,42,44,48,50,54,60,62), ρ as exact fractions, ρ ≥ 1.7215 with no decay in k; calibrations reproduce the recorded ρ at k = 17/33/65 and the census minima at k = 10/12 exactly. | constructed + computed | G6/m3; the k=14 rung verified end-to-end from marks alone |
| B222 | "u ≤ G" is not a binding criterion off planarity: a non-Bose witness at v = 307 (G = 106 ≥ u = 57, residue 35 of [1,56] missing) — the cover, not the gap, decides. | counterexample | G6/m3 |
| B223 | L_max(14) = 60 (two complete all-distance exclusions: 289.1e9 + 19.2e9 nodes); cap(14) = 223; L_max(15) ≥ 61, L_max(17) ≥ 62 — the cutoff stalls at k = 14 before the k = 15 jump. | computed (exhaustive) | F1/m6; witness and caps coordinator-verified |
| B224 | L_max(18) ≥ 99: an 18-mark Golomb ruler of span 273 covering 99 of [1,101] (missing {89,100}), via the planar order-16 cut + period-mark mechanism; G_max is NOT monotone in q (G(31) = 209 > G(32) = 198; G(125) = 1401 > G(127) = 1298) — the planar road must be re-derived per k; locality is dead at k = 18 (a 101-cover must be built globally). | constructed + computed | G2/m1 (abandoned lane, partial accepted as frontier record) |
| B225 | The homometry closure: the complete M₂ window profile inverts exactly to the distance multiset; Sidon sets with ≥ 7 marks and equal full profiles are congruent (Bekir–Golomb, cited; PDF unread, zbMATH receipt); a single binding window is maximally blind (M₂ = C(u,2) for every binding set). | theorem (external) + lemma | F4/m5; inversion and all key numbers coordinator-verified |
| B226 | The relaxation barrier: every multiplicity-g ≥ 2 rung carries Θ(√N) excess (h_g(3M+2) ≥ 2h(M+1); h_g ≤ √(2gN)); the 3AP-free rung ≥ N^{0.63} — no argument through fixed-g sum bounds, energy estimates, or AP-freeness reaches O(N^ε); at k = 11 the sum-defect ≤ 12 class meets every span in [55,72]. | theorem + computed | E6/m6 + G3; doubling witness coordinator-verified |

## Amendments to earlier cards

- **B215** (amended by G5, card B229's companion): the identification "the prize is the θ₀=1
  member at u = N" holds **iff** r = N−⌊√N⌋² ≥ 3; for r ≤ 2 the u = N member is strictly
  stronger than the prize. Explicit counterexample: N = 9, A = {0,1,4,6}, Y = 8156/12393.
- **B219 of the earlier proposal** (the k=13 completion-density card, from E5): the density
  band [169/227, 169/199] = [0.7445, 0.8492] is a **binding-corpus** property; one-mark planar
  deletions reach density 169/183 = 0.9235. "Not planar-made" survives via 183 > 157.

## Provenance

Swarms: E `smxf9nicg` (E4′, E6), F `smxf9octq` (F1, F4, F5-lanes), G `smxg01lq2` (G1–G6),
re-audit `smxf9m59d` (the export errata). Model: deepseek-v4.1-flash (E, G), moonshotai/kimi-k3.1-pro
(F, re-audit). Every acceptance carries the coordinator's independent-verification note in the
swarm verdict records.

---

## Close-out additions (9 Dec, swarms H/I/J — B235–B238)

| Card | Claim (one line) | Atlas grade | Audit disposition |
|---|---|---|---|
| B235 | **B227's boundary is shut unconditionally**: every 129-mark cyclic Sidon set in Z_16513 is a translate of a unit dilate of the Singer set (Huang–Schmidt DCC 2009, Thm 28: cyclic planes of order 125 and 128 are desarguesian — PDF fetched and read; plus a three-fold independent VM certificate: two-implementation orbit census with 5 normalized completions all set-equal to Singer dilates, a quotient-identity search over 100,842 candidates with 100,835 explicit collisions, and structural mod-7 pruning with a full replay). G_max = 1438 < 1443 over ALL candidates. | theorem (published + finite certificate) | I `smxg56cpb` 4/4 lanes; coordinator verified the q=125 certificate, the solution certificates, and the replay agreement |
| B236 | **The planar-cut road dips and reopens**: the complete crossing table over all 117 prime powers q ≤ 512 (plus 1024, 2048) shows binding FAILS only in a narrow band (q = 81, 128: margin −5) and HOLDS at q = 125 (margin +10: a perfect (15751,126,1) set cut at its max gap binds at its own prize window — new binding ruler at k = 126) and at q = 137, 149, 151, 163, 173, 193. "The road ends at k = 129" was the exception, not the rule. | computed (exhaustive per q) + constructed | I/m3; the q=125 row verified end-to-end from marks by the coordinator |
| B237 | **Metric erratum + the k=18/19 threshold**: the recorded "L_max(18) ≥ 99" was a count, not the initial segment (A99's initial segment is 88; the honest record was 90 via OGR18); the corrected record is **L_max(18) ≥ 91** (W91, span 273, covers [1,91]); and **an 19-mark Golomb ruler of span 307 covers [1,105] ⊇ [1,101] fully** (W19, a q=17 planar cut + its period mark) — the covering capacity exists at 19 marks and the jammed-end question is exactly the one-mark descent. | constructed + corrected | H/m4; both witnesses coordinator-verified |
| B238 | **The L_max(18) close-out**: the planar mechanism is capped exhaustively (free-coverage lemma: a cyclic cut's initial segment = its wrap gap; 4.08M cut-family configurations + six planar sweeps cap at count 99 / prefix 91; Bose–Chowla capped at 95; one order up caps at 91); the descent lemmas (every 101-cover has a mark of close-degree ≤ 8, else the 9+9 shape — settled exhaustively for cluster span ≤ 65); the close-sum identity Σ(bᵢ−cᵢ)aᵢ = L(L+1)/2 with the gap form (some gap crossed by ≥ 17 close pairs; a matching max-Dₖ ≤ 16 bound would settle the question); root-of-unity laws (#even far = (e−9)²+22 for a 101-cover); 10^9-node searches at span 317/400/600 all cap at 99 — evidence (not proof) that L_max(18) = 99. | lemmas + computed (exhaustive per family) | H `smxg56chg` 5/6 lanes; identities and witnesses coordinator-verified |

**Amendments recorded:** B227's "Singer uniqueness open" is superseded by B235 (closed, citation + certificate). B234's "L_max(18) ≥ 99" is superseded by B237 (metric erratum; record 91).

## The four Lean modules of the close-out (swarm J, 4/6 targets)

`GeneralWindow.lean` (17 theorems: the general-window decomposition; the prize window formally
the unique blind window), `J3.lean` (the cut theorem + the no-free-lunch embedding),
`J2.lean` (6 theorems: the exact prize criterion K(N)), `WitnessVerification.lean` (26
receipts: A99 and the k=14 rung certified, metric-corrected). All compile axiom-clean under
Lean 4.35.0 + Mathlib (coordinator-compiled). J1 (the cancellation) and J4 (the orbit-census
instances) remain Lean-open — their mathematics is verified in exact-arithmetic receipts.
