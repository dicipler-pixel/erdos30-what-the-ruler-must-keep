# Issues

## The reviewer's two alternate arguments (2026-12-08): both keep the theorem

An outside review of `ff38f61` supplied, in plain text, an argument for each of the two gaps
below. Both are **hand proofs, not formalised**, and both **keep the paper's statements at the
printed constants**. I checked each step I can check and record where my check stops.
Attribution: the arguments are the reviewer's; the step-by-step verification and the numerical
checks noted here are mine.

### For I14 — the largest-gap bound at the printed constant

Normalise `a_1 = 0`, let `D` be the diameter, split the `k` marks at a largest gap `g`, and add
`{0,…,u−1}` to each block, keeping the multiplicities in two separate bins. Total mass `ku`;
combined support at most `D−g+2u` sites; each positive difference occurs at most `γ` times
across the two blocks. Cauchy–Schwarz on the pair count gives

    (ku)² ≤ (D−g+2u)·[ku + γu(u−1)],

hence `g ≤ D + 2u − k²u/[k+γ(u−1)]`.

**What I verified.** The rearrangement is exactly the displayed inequality divided by
`(ku+γu(u−1))`: `(ku)²/(ku+γu(u−1)) = k²u/(k+γ(u−1))`. The correction term is
`k²/γ − k²u/(k+γ(u−1)) = k²(k−γ)/(γ(k+γ(u−1)))`, and `k+γ(u−1) ≥ γu` for `k ≥ γ`, so it is at
most `k³/(γ²u)`; for `k < γ` the numerator `k−γ` is negative and the correction is negative.
For `v = k^{3/2}/(√2γ)` and `u = ⌈v⌉`, use `v ≤ u < v+1`. Thus
`2u + k³/(γ²u) ≤ 2v + 2 + k³/(γ²v) = 2√2·k^{3/2}/γ + 2`. Combining with
`D ≤ (k²−bk^{3/2})/γ` gives `g ≤ (2√2−b)k^{3/2}/γ + 2`. Finally `βυ ≥ 1` (Cauchy–Schwarz on
`∫w = 1` over a window of length `υ`), so `√(8β(α+υ)) ≥ 2√2` and the displayed new constant is
stronger than the printed one; the printed bound follows.

**Where my check stops.** The counting inequality `(ku)² ≤ (D−g+2u)[ku+γu(u−1)]` is the
load-bearing step and I have not derived it. What I did instead: a randomised check over
**20,001 Sidon rulers** (`k ≤ 12`, spans up to `4k²`, `γ = 1`, `u = ⌈k^{3/2}/√2⌉`) found **0
violations**. That is evidence for the lemma, not a proof of it.

**Cross-check, and it is a good one.** This argument lands on `2√2`, which is exactly the
constant an independent swarm derivation reached by a different route (the WT-free lemma in the
project notes: `g ≤ (2√2−b)k^{3/2}/γ + 2`, obtained from fattened indicators and a uniform
window). Two unrelated derivations agreeing on `2√2` is the strongest support either has.

### For I7 — Theorem 6.1 without a support hypothesis

Let `I = (0,σ)`, `f₀ = f·1_I`, and `K = E[w∗w̃]` (reflection `~`). Condition (v) says `K ≥ 0`.
Since `0 ≤ f₀ ≤ f`, the autocorrelations satisfy `f₀∗f₀̃ ≤ f∗f̃` pointwise, so
`E‖f₀∗w̃‖₂² = ⟨f₀∗f₀̃, K⟩ ≤ ⟨f∗f̃, K⟩ = E‖f∗w̃‖₂² ≤ ν+β`. This is an **averaged** comparison and
does not assume a single `w` is nonnegative. Fubini is taken over bounded compactly supported
truncations, passing to the limit by `|f_trunc∗w̃| ≤ f∗|w̃|` with hypothesis (ii) applied to
`|w|/‖w‖₁` and `‖w‖₁² ≤ υ‖w‖₂²`.

Then condition (vi) holds on all of `f₀`'s support, so `E⟨f₀, w∗t⟩ ≥ ∫_I f ≥ μ`; Cauchy–Schwarz
gives `μ² ≤ (ν+β)(σ+α)`; AM–GM gives `α+β ≥ 2μ−ν−σ`. For `μ ≤ 0` the conclusion follows from the
nonnegative norm bounds directly.

**What I verified.** Every step above is immediate from the definitions once the autocorrelation
comparison and the averaging are granted — `f₀ ≤ f` gives the first, `K ≥ 0` gives the second,
and neither uses a pointwise sign of `w`. I checked the two comparisons and the Cauchy–Schwarz
and AM–GM arithmetic; I did not re-derive the truncation argument. The key point is that the
paper's failing inequality is replaced, not patched: what is compared is `E‖f₀∗w̃‖²` to
`E‖f∗w̃‖²`, both averaged, so the negative lobe that broke line 991 never enters.

**Consequence for the two entries.** I7 remains a defect **in the paper's proof** — the printed
step is false, and the counterexample in `lean/I7_counterexample.lean` shows it for unrestricted
`f` — but the **theorem is true as stated** by this route. I14's repair at the weaker constant is
superseded: the printed constant is available.

## I1 — the cardinality bounds do not follow from the diameter bounds at the boundary

**Where.** Cor 1.1 (line 136) and Cor 1.2 (line 139); the verification claim at line 484.
**Kind.** An inequality whose constant does not follow from the line before it.
**Grade.** CONFIRMED as a gap in the derivation. **Not** a counterexample: no Sidon set is
known or claimed at the pairs below.
**Severity.** low to medium. The headline diameter bounds are unaffected; the additive
constants are.

**Evidence.** Line 484 says the substitution `k = N^{1/2}+0.945N^{1/4}+0.447` leaves an
inequality "algorithmically verified to have no solutions with N ≥ 4". It has solutions.

| corollary | k | first admissible integer N | k − (N^{1/2}+cN^{1/4}+e) |
|---|---:|---:|---:|
| 1.1 (c = 0.945, e = 0.447) | 4 | 4 | +0.2166 |
| 1.1 | 30 | 613 | +0.0920 |
| 1.1 | 50 | 1872 | +0.0704 |
| 1.2 (c = 0.94304, e = 0.44466) | 483 | 213681 | +0.0234 |
| 1.2 | 1000 | 941221 | +0.0166 |

(computed with the paper's own explicit bound `k²(1/(1+c/√k) − c/√k) − 1 ≤ N−1`, at the
smallest admissible **integer** N; `repro/check_constants.py`. An earlier version of this table
used a non-integer N at `k = 4` and a wrong N at `k = 483`; these are the recomputed rows.)

So the asserted implication fails at the boundary for every finite k tested, by a shortfall
that decays to 0. The correct asymptotic constant is `c²/2`, which is what the paper uses
(`0.945²/2 = 0.4465 ≈ 0.447`, `0.94304²/2 = 0.44466`), so the constants are right in the
limit and merely not uniform in k. The corollaries survive because no Sidon set sits near
the diameter bound — the optimal diameters are `k² − b_k k^{3/2}` with `b_k ≈ 1.34` at the
computed orders, not `1.886`. That fact is not invoked at line 484.

**What would settle it.** Either a uniform statement with a slightly larger additive
constant (e.g. 0.51 and 0.47), or the missing argument that the boundary region is
unrealisable.

## I2 — the "previous best" diameter constant is inconsistent with the paper's own b = 2c

**Where.** Line 143 (`diam(A) ≥ k² − 1.98183k^{3/2} − O(k)`, attributed to Carter–Hunter–
O'Bryant) and line 149 (`b̄∞ ≤ 1.98183`).
**Kind.** Internal inconsistency.
**Grade.** CONFIRMED. **Severity.** low (it mis-states a cited bound; it flatters the
paper's improvement from 1.887 to 1.88607).
**Evidence.** Four lines above, the paper records Hou–Zhao's cardinality bound
`0.9435` and converts it to `b̄∞ ≤ 1.887`, i.e. `b = 2c`, exactly. By the same rule the
`0.98183` the paper itself attributes to CHO25 in the cardinality form gives
`b = 1.96366`, not `1.98183`. The two statements `|A| ≤ N^{1/2}+0.98183N^{1/4}+O(1)` and
`diam ≥ k²−1.98183k^{3/2}−O(k)` cannot both be CHO25's: the second is weaker than the first.
The independent record agrees: the optimization-constants entry for this constant
(`5a`, commit `924b677`, read 2026-12-08) gives CHO25 as `b ≤ 1.96365`, `c = 0.98183`,
and calls the `1.98183` a slip.
**Effect.** `1.88607 < 1.96366` still, so the improvement stands; but the stated comparison
is against too weak a previous bound.

## I3 — Cor 1.1's second sentence has no range for k, and is false below the first realisable N

**Where.** Line 136, "If A ⊆ [1,N] is a Sidon set, then |A| ≤ N^{1/2}+0.945N^{1/4}+0.447"
(read with line 484, which handles N = 1,2,3 as "trivial").
**Kind.** Missing hypothesis or missing step.
**Grade.** CONFIRMED as a gap; the statement itself is true at every N where a Sidon set exists.
**Severity.** low.
**Evidence.** The derivation uses only the diameter bound. At N = 4 the bound reads
`k ≤ 3.78`, and `k = 4` is not excluded by the diameter bound at that N (the bound gives
`diam ≥ 0.88`). No 4-mark Sidon set has span 3 — the least is 6 — but that is a different
fact, and the paper does not use it.

## I4 — the §7 constraints do not enforce strong WT-triples (found by swarm member m4; verified here)

**Where.** Line 1146 against Def 1 (line 416) and the constraint list at 1131–1164.
**Kind.** Missing constraint, internal inconsistency. **Grade.** CONFIRMED. **Severity.** medium.
**Evidence.** A strong WT-triple needs both `w ≥ 0` and `t ≥ 0`; the section imposes `G_ij ≥ 0`
only, then says "we will only find strong WT-triples". I checked the member's counterexample by
hand: `N = v = δ = 1`, `K = 2`, `p = (1/2,1/2)`, `G = ((1),(1))`, `H = ((3,1,−1),(1,1,5))`
satisfies conditions (i), (ii), (v), (vi) — the three knots give `2, 1, 2 ≥ 1` — with
`A = −2 + (11+27)/2 = 17`, `B = 1`, and yet `H[0,2] = −1`, so `t` is not nonnegative.
**Effect on the numbers.** None that I can see: `verify.py` in `dcartermath/sidon-error`
asserts `H[i,j] >= 0` at line 42 (fetched and read 2026-12-08), so the published witnesses are
checked as strong. The defect is in the formulation, not the certificates.

## I5 — the convolution identity at line 1154 uses the wrong knot (found by m4; verified here)

**Where.** Line 1150–1154. **Kind.** Incorrect algebraic identity. **Grade.** CONFIRMED.
**Severity.** low. **Evidence.** With `N = v = δ = 1`, `g = (1)`, `h = (2,1,3)`, the step
definitions give `t = 3` on `[−1,0)`, `1` on `[0,1)`, `2` on `[1,2)`, so `w∗t(0) = 3` while
`g·h[0,0] = 2`; the dot product is `w∗t((2N−j)δ)/δ`. The constraint set is unchanged because
`j ↦ 2N−j` permutes `{0,…,2N}`.

## I6 — the solver-tolerance guarantee at line 1216 is unjustified (found by m4; logic checked)

**Where.** Line 1209–1218. **Kind.** Unjustified numerical guarantee. **Grade.** CONFIRMED as
stated, **severity** low, because line 1218's exact rational check is the real certificate.
**Evidence.** With an absolute feasibility tolerance `ε` and `Y = 1/2`, the point
`X = (1+ε)Y − ε = 1/2 − ε/2` satisfies the strengthened constraint up to tolerance and violates
`X ≥ Y`. A multiplicative margin alone does not imply the original inequality.

## I7 — Theorem 6.1's adjoint step needs a support hypothesis (found by m6; rebuilt here)

**Where.** The proof of Theorem 6.1 (`thm:lower bound`), line 990–991.
**Kind.** Invalid inference from a hypothesis weaker than the step needs.
**Grade.** CONFIRMED. **Severity.** medium: the proof does not establish the theorem as stated.
**Not** a counterexample to the theorem; the conclusion was not refuted.

**The step.** The proof asserts
`E⟨f∗w̃,t⟩ = E⟨f,t∗w⟩ ≥ ⟨f,1_{(0,σ)}⟩ ≥ μ`.
Condition (vi) of the definition gives `E[t∗w] ≥ 1` on `(0,σ)` only. Since `f` is assumed only
nonnegative, the middle inequality needs `E[t∗w] ≥ 0` off `(0,σ)`, which the axioms do not
give for a non-strong WT-triple. `supp f ⊆ [0,σ]` would repair it.

**Rebuilt counterexample.** `w = 1_[0,1]`, `t = −1` on `[−1,−1/2)`, `3` on `[−1/2,0)`, `1` on
`[0,2)`. Then `∫w = 1`, `‖w‖₂² = 1`, `‖t‖₂² = 7 = σ+α` with `(υ,α,β) = (1,5,1)`, `σ = 2`, and
`h = w∗t` satisfies `h = 1+2x` on `(0,½]`, `3−2x` on `[½,1]`, `1` on `[1,2]`, so (vi) holds;
off that interval `h(x) = −(x+1)` on `(−1,−½)`. Take `f = ½·1_[1,2] + 25·1_[−0.76,−0.74]`,
`μ = ½`, `ν = 0`: `‖f‖₁ = 1` gives (ii) by Young for every `W`, and `⟨f,1_(0,2)⟩ = ½`.
But `⟨f,h⟩ = ½ + 25(−0.005) = 3/8 < ½`. The step fails with both hypotheses met and `μ > 0`.
(The conclusion, `α+β ≥ 2μ−ν−σ = −1`, holds trivially, which is why this is a gap and not a
refutation.)

**Not verified by me.** The claim that the paper's own choices of `f` are supported inside
`[0,σ]`, so that its applications are unaffected. That is the member's assessment, not mine.

## I8 — the τ-slide invariant is stated with the ratio reversed (found by m1; checked here)

**Where.** Line 617, and the guideline at line 397. **Kind.** Incorrect algebraic claim.
**Grade.** CONFIRMED. **Severity.** low: the theorem and the table use the right ratio.
**Evidence.** The slide is `(υ,α,β) ↦ (υ/τ, α/τ, βτ)`, so `υ√(α/β)` becomes
`υ√(α/β)/τ²`; the invariant is `υ√(β/α)`, which is what line 1350 uses in
`k₀ = 4(1+υ√(β/α))²`. With `(1,1,1)`, `τ = 2`: `(½,½,2)` moves `υ√(α/β)` from 1 to ¼ while
`υ√(β/α)` stays 1. Line 397 repeats the reversed ratio as a design guideline and so
contradicts the `k₀` that gates Theorem 2.4.

## I9 — the classic-witness convolution display is wrong (found by m1; recomputed here)

**Where.** Lines 1365–1370. **Kind.** Numerically false display. **Grade.** CONFIRMED.
**Severity.** low: the conclusion survives.
**Evidence.** For `w = 1_[0,1]`, `t = 1_[−1,2]`, the convolution is `x+1` on `[−1,0]`, `1` on
`[0,2]`, `3−x` on `[2,3]`, `0` outside; the paper prints `x`, `1`, `4−x` and zero from 4,
leaving `(3,4)` uncovered. At `x = −½` the printed value is `−½`, and a convolution of
nonnegative indicators cannot be negative. `w∗t = 1` on `[0,2]` either way, so the witness for
`(1,1,1)` stands.

## I10 and I11 — both "no solutions" verifications are false, checked at large N

**Where.** Line 484 (Cor 1.1) and line 492 (Cor 1.2). **Kind.** Numerical claim contradicted by
computation. **Grade.** CONFIRMED. **Severity.** high for the derivation, none for the truth of
the bounds. Found by m1; recomputed here at a different point from I1.
**Evidence.** At `N = 10^6` with the weakened form the paper uses,
`k = q(N) = 1030.3305…` gives `k²(1/(1+0.944941/√k) − 0.944941/√k) − 1 = 999970.9… ≤ 999999`,
so the substituted inequality has a solution; the paper says it has none for `N ≥ 4`. The same
holds at `γN = 10^6` for Cor 1.2. m1 also gives boundary pairs — `(k,N) = (30,617)` with
`q(617) = 29.9963 < 30`, using the **unweakened** estimate `616.0899` and the `−1`, so
diameter 616 is admissible; and `(483, 213700)` likewise. Those two need the `−1` quoted or a
reader will think the pair is excluded.
**Scope.** Refutes the derivation, not the bounds for actual Sidon sets: no ruler is
constructed. Same finding as I1 from the other end of the range.

## I12 — the identity behind the second diameter inequality drops the `−1` (found by m5; checked)

**Where.** Lines 481–482, visible again in the abstract's chained claim at 121–123.
**Kind.** Incorrect algebraic identity. **Grade.** CONFIRMED. **Severity.** low: the
inequality that follows still holds for `k ≥ 2`.
**Evidence.** The printed equality reads
`k²(1/(1+c/√k) − c/√k) − 1 = k² − 2ck^{3/2} + c²k/(1+c/√k)`; the last term should end `− 1`.
At `c = 0.945`, `k = 1` the left side is `−1.430861` and the printed right side is
`−0.430861`. The subsequent `≥ k² − 2ck^{3/2}` survives because `c²k/(1+c/√k) − 1 ≥ 0` for
`k ≥ 2` — which is `COT26.cubic_slack` in `lean/SidonSlack.lean`, proved before this audit.
The `k = 1` case in the abstract is cosmetic.

## I13 — `2.668` is not `√2 · 1.88607` (found by m5; checked)

**Where.** Line 346. **Kind.** Numerical claim. **Grade.** CONFIRMED.
**Severity.** low: the rounded value used in the bound is safe.
**Evidence.** `√2 · 1.88607 = 2.667306`; with the exact triple, `√(8·0.944814·0.941259) =
2.667305`. So `2.668` is a valid but slightly weaker constant, and the sentence that calls it
an identity is false.

## Upgrade to I2 from the primary source

`arXiv:2310.20032` (fetched 2026-12-08) states: "the diameter … is at least `k² − b k^{3/2} − O(k)`
where `b ≤ 1.96365` … Equivalently, a Sidon set with diameter `n` has at most
`n^{1/2} + 0.98183 n^{1/4} + O(1)` elements." So the paper's `1.98183` is neither the cited
diameter constant nor twice the cited cardinality coefficient; I2 is a misquote, not just an
internal inconsistency.

## I14 — wrong sign in `m₁+m₂`: the remaining case of the largest-gap proof is unproved

**Where.** Proof of Theorem 5.1 (`thm:Largest Gap`), lines 943–954, especially line 948; the
corollary at 349–353 rests on it. **Kind.** Algebraic sign error, unjustified contradiction.
**Grade.** CONFIRMED. **Severity.** high: one case of a theorem's proof does not close. Found by
m3; recomputed here. **Not** a refutation of the theorem.
**Evidence.** Lines 944–946 define `m₁ = 2υ' − (a_ℓ+1)/k^{3/2}` and
`m₂ = 2υ' − (a_k+1−a_{ℓ+1})/k^{3/2}`. With `a_{ℓ+1} − a_ℓ = g` their sum is
`4υ' − (a_k+2−g)/k^{3/2}`; line 948 prints `4υ' − (2+a_k+g)/k^{3/2}`. Substituting
`k = 16`, `υ' = ½`, `a_ℓ = 20`, `a_{ℓ+1} = 70`, `a_k = 100` gives `19/16` from the definitions
and `−3/8` from the printed formula. With the corrected sign, `m₁+m₂ > 2υ'` yields only
`a_k+2−g < 2υ'k^{3/2}`, which does not bound `a_k+2+g`; nothing controls `g`, so the step to
`k < 4(1+υ'γ)²` is unsupported and the case `m₁+m₂ > 2υ'` is unproved.

## I15 — Theorem 5.1 invokes Theorem 2.3 outside its stated scope

**Where.** Theorem 5.1 at 510–514 and its proof at 949–951; Theorem 2.3 at 521–524.
**Kind.** Missing hypothesis. **Grade.** CONFIRMED. **Severity.** medium. Found by m3; checked.
**Evidence.** Theorem 2.3 requires `k > γ`. Theorem 5.1's hypotheses impose only
`k ≥ 4(1+υ√(β/(2(α+υ))))²`. With the strong triple `(1,1,1)` that threshold is `9`, and
`A = {0,…,24}` is a 25-Golomb ruler (difference `d` has `25−d ≤ 24` representations) with
`diam = 24 ≤ 25` at `b = 0`, so every displayed hypothesis of Theorem 5.1 holds at
`k = γ = 25` while Theorem 2.3 does not apply. The corollary at 349 adds `k ≥ 2γ+2` and so
escapes this; it still inherits I14.

## I16 — the expansion behind the inverse Puiseux series drops remainders it needs

**Where.** Lines 731–743, especially the display at 733–735 and the iteration at 737–743.
**Kind.** Invalid asymptotic remainder, missing uniformity. **Grade.** CONFIRMED as a defect in
the written argument; the resulting coefficients are correct. **Severity.** low.
Found by m2; the arithmetic below was recomputed here.

**Evidence.** With `c = γ = 1`, `q = 10`, `y = q⁴ = 10000`, the printed base bracket evaluates
to `1 − 10 + 100 − 2000 − 2 + 10000 + 10 = 8099`, while
`h(100) = 10000(1/(1+99/1000) − 1/10) = 10000·8901/10990 = 8099.1810737…`. At `z₁ = 0` the
`O(z₁²)` term vanishes, so the displayed identity is already inexact by `0.181`: the `O(q⁻¹)`
parts of the base and of the linear coefficient are missing.

**Why it matters at the order that counts.** The quadratic term has size `q⁴z₁²`; at
`z₁ ≍ q⁻¹` that is `q²`, the same order as the constant. Solving the printed linear
approximation literally gives `z₁ = q⁻¹ + q⁻² + …`, hence
`h⁻¹ = q² + q + 1 + …` — constant `1`, where the paper needs `1/2`. A fresh expansion about
`q² + cq` is required.

**Why it is only low.** Redoing the expansions gives the paper's own `z₂ ∼ c/(2q)` and
`z₃ ∼ (5c²−4γ)/(4cq)`, so `eq:inverse puiseux` is correct; only the route to it is missing.

## Scope of I1/I10 confirmed by database: the gap starts at k = 30 and not lower

**Checked 2026-12-08 with `oeis-query` and this project's own table.**

The paper's base case for Corollary 1.1 is the computed datum that the minimum-diameter
28-mark Sidon set has diameter 585 (line 483). `oeis.py terms A003022` returns the b-file,
`k = 2..28`, ending `…, 26:492, 27:553, 28:585`, so `L(28) = 585` and every 29-mark set has
diameter at least 586 — the paper's inference is right.

This project's own exhaustive least-span table, computed independently in
`submissions/openmath-split-span-8-9/` (`6, 11, 17, 25, 34, 44, 55, 72, 85, 106` for
`k = 4..13`), matches A003022 entry for entry.

Consequences for the audit:

- the diameter bound of Corollary 1.1 stands on data for `k ≤ 29` (at `k = 29`,
  `N ≥ 587` and `q(587) = 29.327 ≥ 29`, so the inverse holds there too);
- I1 and I10, the inverse failures, therefore bite **only from `k = 30` upward**, where the
  shortfall is `+0.092` at `k = 30`, `+0.023` at `k = 483`, decaying;
- whether the gap is real at `k = 30` — that is, whether a 30-mark Sidon set with diameter 612
  exists — is not settled by any source I have: A003022 stops at `k = 28`, and the paper's own
  bound only forces `L(30) ≥ 612`. Known constructions sit far above (`≈ 660`). So I1 stays a
  proof gap, not a counterexample, and this is now the precise reason.

## Prior-art check on our own findings

`zbmath.py search 'ti:"diameter and distribution of Sidon"'` returns one record,
arXiv:2610.36207, with an author summary and **no review**; `py:2026 ti:Sidon` returns 46
records, none of them an erratum for this paper. The arXiv abstract page carries **v1 only**
(26 Oct 2026). So none of I1–I16 is already known in the recorded literature, and none of it is
against a superseded version.

## I14 — resolved by a repair at a weaker constant (swarm `smxf6qn40` m3, checked here)

**Outcome.** Theorem 5.1 is proved under its stated hypotheses, with the constant
`√(8β(α+2υ))` in place of the printed `√(8β(α+υ))`. No counterexample; the printed constant
is not recovered and remains open in the large-mass case.

**The argument, as I checked it.**
- With `L = a_ℓ+1`, `R = a_k+1−a_{ℓ+1}`, `g = a_{ℓ+1}−a_ℓ`: `L+R = a_k+2−g`, so
  `m₁+m₂ = 4υ' − (a_k+2−g)/K`, and the surviving case is `g > a_k+2−2υ'K` — a lower bound on
  `g`, which is exactly why the printed step to an upper bound failed.
- **`k ≤ γ`:** `g ≤ a_k − (k−2) ≤ (k²−bK)/γ − k + 2 ≤ (C−b)K/γ + 2` for every `C ≥ 0`, using
  `k(k−γ) ≤ 0 ≤ CK`. No Theorem 2.3, so I15 does not arise here.
- **`k > γ`:** with `τ = γ√((4υ+2α)/β)`, the paper's own Cauchy step gives
  `k^{5/2}/(E₁+E₂) ≤ γ√k + β'` and `E₁+E₂ ≤ a_k+2−g+(4υ'+2α')K`; combining, then substituting
  `a_k ≤ (k²−bK)/γ` and the identity `k²/γ − k^{5/2}/B = β'k²/(γB) ≤ β'K/γ²`, gives
  `g ≤ (4υ'γ+2α'γ+β'/γ−b)K/γ + 2`.
- **The constant:** `4υ'γ+2α'γ = β'/γ = √(β(4υ+2α))`, so the sum is
  `2√2√β√(α+2υ) = √(8β(α+2υ))`. Verified independently here with sympy.

**Cost, stated plainly.** In the corollary normalisation `γ = υ = α = β = 1` the largest-gap
constant moves from `4−b` to `2√6−b ≈ 4.899−b`, about 22 per cent weaker. The mechanism is that
the repair never splits on `m₁+m₂`, so it uses only `m₁+m₂ ≤ 4υ'` and everything is proved at
once.

**What is still open.** Whether the printed `√(8β(α+υ))` is true in the surviving case
`k > γ`, `m₁+m₂ > 2υ'`. This file records it as open, not as refuted.

## I7 — the inference is now kernel-checked (`lean/I7_counterexample.lean`)

`lean/I7_counterexample.lean` compiles with `lean` (no lake), exits 0, contains no `sorry`,
`admit`, `axiom` or `native_decide`, and every declaration depends only on
`[propext, Classical.choice, Quot.sound]`. It formalises `w`, `t`, `h = w∗t`, `f` and the
window indicator for real, and proves C1–C5 plus the packaged statement

    (∀ x, 0 ≤ f x) ∧ (∀ x ∈ [0,2], 1 ≤ h x) ∧ pair f h < pair f window

which is the failure of line 991 with the two operative hypotheses visible. **Boundary:** the
paper's hypothesis (ii), `‖f∗W̃‖₂² ≤ ν + ‖W‖₂²` with `ν = 0`, is *not* in the Lean file; that step
is Young's inequality with `‖f‖₁ = 1` and remains a hand computation in this entry. So the
kernel certifies the counterexample to the inference, not yet the counterexample to the
theorem's hypotheses.
