# d16 — The lag-deficit calculus: telescoping, vanishing criterion, staircase and counting floor for Δ(u)

**Member m8 · swarm smx5pk3zn · Erdős #30 sprint.**
Status marks: **derived** (proved on this page), **measured** (computed here, exact ℚ, script cited),
**imported** (a definition or fact taken from the campaign record with file+section).
Every constant is sourced; every measured number is re-run by `lagdeficit.py` in this directory
(output `lagdeficit_out.txt`, generated 2026-12-02, Python `fractions.Fraction`, no floats in any
equality check).

---

## 0. One-paragraph summary

The ledger's LAG term is `LAG(u) = 2TΔ(u)/u²` with the lag deficit
`Δ(u) = Σ_{d=1}^{u−1}(u−d)(1−r(d))` (imported: `R/results/job3/CONJECTURE_2P_WRITEUP.md` §1, and
`R/results/notes/OPENMATH_NOTES_v2_2026-11-28.md` §47). This lane proves that Δ is **exactly the
area under the missing-lag staircase**: `Δ(u) = Σ_{v<u} m(v)` where `m(v) = v − #{lags ≤ v}` is the
number of missing lags `≤ v`, that `m` is nondecreasing with `Δ(u+1) − Δ(u) = m(u)`, that
`Δ(u) = 0` **iff every lag `1..u−1` occurs** (so vanishing forces `u ≤ C(k,2)+1`), and that the whole
staircase is pinned above by its first step: `Δ(u) ≥ (u−v₀)·m(v₀)` for every `v₀ ≤ u`. The last
inequality is **sharp** (attained on a record ruler, §5). The counting-only corollary
`Δ(u) ≥ (u−D)(u−D−1)/2` (`D = C(k,2)`) is **vacuous in the campaign's regime** — this is the honest
negative of the lane (§6) and it says that the LAG half of Conjecture 2″ cannot be won by counting:
it must come from the *exact* structure of the lag set, as §5 of the writeup observed.

---

## 1. Definitions (imported verbatim; no new constants)

Source: `R/results/job3/CONJECTURE_2P_WRITEUP.md` §1, §5; `BUILD_TRUE_R1.md` §2;
`R/results/notes/OPENMATH_NOTES_v2_2026-11-28.md` §47.

* Sidon `A ⊆ {0,…,N−1}`, `k = |A| ≥ 1`, window `u ≥ 1`, `T = N+u−1`,
  `a_t = #(A ∩ [t,t+u−1])` for `t = −(u−1),…,N−1` (exactly `T` windows), `ā = ku/T`.
* `r(d) ∈ {0,1}` for `d ≥ 1`, `r(d) = 1` iff `∃ x,y ∈ A : y − x = d`  (Sidon ⟹ `≤ 1`).
* `Lags(A) := {d ≥ 1 : r(d) = 1}`, `D := |Lags(A)|`.
* `Δ(u) := Σ_{d=1}^{u−1} (u−d)(1−r(d))`, `P(u) := Σ_{d=1}^{u−1}(u−d) r(d)`, so
  `P(u) + Δ(u) = u(u−1)/2` by `Σ_{d=1}^{u−1}(u−d) = u(u−1)/2`  (the record's `P = u(u−1)/2 − Δ`).
* `LAG(u) = 2T·Δ(u)/u²`  (imported, §1), `BOUND(u) = (u−1)²/u − N/u + kT/u`  (imported, §1).

**Lemma 0 (derived).** `D = k(k−1)/2` exactly. Indeed `(x,y) ↦ y−x` is injective on the
`C(k,2)` pairs `x<y` of `A` (Sidon), and every value is a lag.

**Definition (missing-lag profile).** For `v ≥ 0`,
`M(v) := #{d ∈ Lags(A) : d ≤ v}`, `m(v) := v − M(v) = #{1 ≤ d ≤ v : d ∉ Lags(A)}`;
`m(0) = M(0) = 0`.

---

## 2. Theorem 1 (telescoping identity) — **derived**

> **T1.** For every `u ≥ 1`:  `Δ(u) = Σ_{v=0}^{u−1} m(v)`.

*Proof.* Both sides equal `u(u−1)/2 − Σ_{d ∈ Lags, d<u}(u−d)`.
On the right: `Σ_{v<u} m(v) = Σ_{v<u} v − Σ_{v<u} M(v) = u(u−1)/2 − Σ_{v<u}M(v)`, and
`Σ_{v<u} M(v) = #{(v,d) : 0 ≤ v < u, d ∈ Lags, d ≤ v} = Σ_{d ∈ Lags, d<u} (u−d)`
(the admissible `v` for a fixed `d` are `d, d+1, …, u−1`).
On the left: `Δ(u) = Σ_{d=1}^{u−1}(u−d) − Σ_{d ∈ Lags, d<u}(u−d) = u(u−1)/2 − Σ_{d∈Lags,d<u}(u−d)`. ∎

**Corollary 1.1 (derived).** `P(u) = Σ_{v=0}^{u−1} M(v)`; in particular `P,Δ ≥ 0` and `P+Δ = u(u−1)/2`.

**Corollary 1.2 (LAG as an area, derived).**
`LAG(u) = (2T/u²)·Σ_{v<u} m(v)`: the LAG term is `2T/u²` times the area under the missing-lag
staircase, i.e. a functional of the lag set alone.

---

## 3. Theorem 2 (difference calculus and monotonicity) — **derived**

> **T2.** For every `u ≥ 0`:  `Δ(u+1) − Δ(u) = m(u)`.
> Consequently `Δ` is nondecreasing; `Δ(u) = 0` for some `u` implies `Δ(u') = 0` for all `u' ≤ u`;
> and `Δ(u) ≥ 0` with equality iff `m(v) = 0` for all `v < u`.

*Proof.* `Δ(u+1) − Δ(u) = Σ_{d≤u}(1−r(d)) = m(u)` (the terms `d < u` contribute `(u+1−d)−(u−d)=1`,
the new term `d = u` contributes `1`). Monotonicity: `m ≥ 0`. ∎

*(Measured: T1, T2 checked on 183 random Sidon sets, all `u`; 0 failures.)*

---

## 4. Theorem 3 (vanishing criterion) — **derived**

> **T3.** For `u ≥ 1`:  `Δ(u) = 0 ⟺ Lags(A) ⊇ {1,…,u−1} ⟺ every positive difference `< u` occurs`.
> In that case `u − 1 ≤ D = k(k−1)/2`, i.e. `k² ≥ 2u − 1`.

*Proof.* `Δ(u)` is a sum of the nonnegative integers `(u−d)(1−r(d))`, `1 ≤ d < u`; it vanishes iff
each vanishes, i.e. iff each `d < u` is a lag. Then `Ico 1 u ⊆ Lags(A)`, so
`u−1 = |Ico 1 u| ≤ |Lags(A)| = D`. ∎

**Reading (the campaign's §5 mechanism, made exact).** The writeup's observation "at the proof
window the binding rulers have `Δ(u) = 0` exactly (every lag `d<u` is a difference)" is precisely
*not* a smallness statement: it is the statement `{1,…,u−1} ⊆ Lags(A)`. T3 is an exact
all-or-nothing criterion; T2 says the set of `u` with `Δ(u)=0` is an initial segment
`{0,1,…,d₀}` where `d₀` is the least missing lag (with `Δ(0)=Δ(1)=0`).

---

## 5. Theorem 4 (staircase bound) and Theorem 5 (counting floor) — **derived**

> **T4 (staircase).** For all `0 ≤ v₀ ≤ u`:  `Δ(u) ≥ (u − v₀)·m(v₀)`.
> In particular, if `d₀ := min{d ≥ 1 : d ∉ Lags(A)}` exists, then `Δ(u) ≥ u − d₀` for every `u > d₀`;
> and `Δ(u) = 0` iff `u ≤ d₀`.

*Proof.* By T1 and monotonicity of `m` (T2): `Δ(u) = Σ_{v<u}m(v) ≥ Σ_{v=v₀}^{u−1} m(v) ≥ (u−v₀)m(v₀)`. ∎

> **T5 (counting floor).** `M(v) ≤ min(v, D)`, hence `m(v) ≥ max(0, v−D)`, hence for `u ≥ D`
> `Δ(u) ≥ Σ_{v=D}^{u−1}(v−D) = (u−D)(u−D−1)/2`.
> Equality in T5 (for `u > D`) holds iff `Lags(A) = {1,…,D}` (a *perfect* ruler, e.g. `A={0,1,4,6}`):
> equality forces `M(v) = min(v,D)` for every `v < u`, i.e. every `v ≤ D` is a lag, and `|Lags| = D`.

**Corollary (LAG floors, derived).** For `u ≥ 1` and any `v₀ ≤ u`:
`LAG(u) ≥ (2T/u²)(u−v₀)m(v₀)`; in particular `LAG(u) ≥ 2T(u−d₀)/u²`, and for `u ≥ D`
`LAG(u) ≥ T(u−D)(u−D−1)/u²`.

*(Measured: T4 with all `v₀ ≤ u`, and T5, on 183 random Sidon sets; 0 failures. T4 is sharp: on the
168-record corpus at `u = round(N^{3/4})` the minimum slack `Δ(u) − (u−d₀)m(d₀)` is exactly 0.)*

---

## 6. The honest negative: T5 is vacuous in the campaign's regime — **derived + measured**

`D = C(k,2) ≈ k²/2` while the proof window is `u = round(ν*N^{3/4})`, `ν* = 1.06066`
(imported, writeup §3). T5 is non-trivial only if `u > D+1`, i.e. `N^{3/4} ≳ k²/2`; with `k ≈ √N`
this never happens for large `N` (`N^{3/4} ≪ N/2`).

**Measured on the campaign's own corpus** (`record_witnesses.txt`, 168 rulers `k = 1…3792`,
`N = span+1`, `u = round(N^{3/4})`):

| statistic | value |
|---|---|
| records with `u ≤ C(k,2)+1` (T5 vacuous) | **168/168** |
| records with `Δ(u) = 0` (T3 criterion met) | **38/168** |
| records `k ≥ 500` | 41 |
| max #missing lags `< u` among those | **940** |
| smallest `d₀` among the 130 records with `Δ(u) > 0` | 1 |
| T4 sharpness: min slack `Δ(u) − (u−d₀)m(d₀)` | **0**, attained at `k=7, N=26, u=12` (`d₀=11`, `m(11)=1`, `Δ(12)=1`) |
| independent cross-check: numpy `lags_below` vs brute-force lag set | 14 records, all match |

**Consequence 6.1 (derived).** No counting argument can give a *uniform positive* lower bound on
`Δ(u)` (hence on `LAG`) in the regime `u ≪ k²`: T5's floor is `0` there. Vanishing is genuinely
attained: the perfect ruler `{0,1,4,6}` has lag set `{1,…,6}`, so `Δ(u) = 0` for every `u ≤ 7`; the
four recorded examples and the m4 set give `Δ(u) = 0` at `u = 2,5,5,7,14` (machine-checked in
`LagDeficit.lean`); and at `u = round(N^{3/4})` on the 168 shipped record rulers `Δ(u) = 0` for 38 of
them. The LAG half of Conjecture 2″ is therefore a statement about *which* rulers occur, not a
counting bound.

**Re-verification of the record's "22/22".** Writeup §5 (`CONJECTURE_2P_WRITEUP.md` line 101–102) and
`OPENMATH_NOTES_v2_2026-11-28.md` line 427 say "`Δ(u) = 0` exactly … 22/22 at `N^{3/4}`". With
`N = span+1` and `u = round(N^{3/4})` on all 168 shipped record rulers I reproduce **38/168**, not
22/22. The "22/22" must be a statement about a *sub-population* ("binding records") that is not
identified in `record_witnesses.txt`; as a statement about the corpus it is **not reproduced**. The
defensible corpus-level statement is: `Δ(u) = 0` for 38 of 168 records at that window, and for the
41 records with `k ≥ 500` up to 940 lags below `u` are missing (so `Δ(u) > 0` there).

---

## 7. Re-verification of the pipeline numbers used here — **measured**

Script `lagdeficit.py` (this directory), exact `fractions.Fraction`, output `lagdeficit_out.txt`.
It independently implements the ledger pieces
`E = {−(u−1),…,−1} ∪ {N−u+1,…,N−1}`, `V_edge = Σ_E(a_t−ā)²`, `EDGE = T·V_edge/u²`,
`LAG = 2TΔ/u²`, `INTERIOR = T·V_int/u²` and re-checks the exact identity
`k² − N = BOUND − EDGE − LAG − INTERIOR` with residual 0 on every case below.

| case | source | re-computed |
|---|---|---|
| `A=[0,1,4]`, `N=5`, `u=2` | writeup §4 item 1 | `Δ=0`, `ā=1`, `EDGE=LAG=0`, residual 0 |
| `A=[0,4,5,7,20]`, `N=21`, `u=5` | writeup §4 item 1 | `Δ=0`, `ā=1`, `EDGE=LAG=0`, residual 0 |
| `A=[0,4,5,17,19,25,28,35]`, `N=36`, `u=5` | writeup §4 item 1 | `Δ=0`, `ā=1`, `EDGE=LAG=0`, residual 0 |
| `A=[0,6,7,10,15,27,38,40,56]`, `N=57`, `u=7` | writeup §4 item 1 | `Δ=0`, `ā=1`, `EDGE=LAG=0`, residual 0 |
| m4 set `A=[0,1,23,30,33,35,41,50,54]`, `N=55`, `u=14` | `R/.ultramath/smx59roc1/m4/report.md`; writeup §4 item 2 | `V_edge=2365/578`, `EDGE=2365/1666`, `Δ=0`, `LAG=0`, `θ=2365/23324=0.101398<1/9`, residual 0 |

(The four `N` values are forced by `ā = 1`, i.e. by `T = ku`, and agree with `N = max A + 1` in each
case — an independent consistency check of Lemma 1's conclusion `u = (N−1)/(k−1)`.)

---

## 8. Formalisation plan (as posted to the board, before the Lean work)

*(Kept for the record. The as-built statements, names and audit are in §9; two plan items changed:
`deficit` is defined with an `if` inside the sum rather than a `filter` (equivalent, and
`deficit_add_lag_weight` proves the two forms are the same modulo the `P` split), and
`deficit_floor` is stated as `(u−D)(u−D−1)/2 ≤ Δ(u)` with no side condition. `miss_succ` was not
needed: monotonicity of `miss` is proved from the cardinal form `miss_eq_card_filter`.)*

`LagDeficit.lean` — an abstract, self-contained file over the lag set `L : Finset ℕ`
(no window counts needed: T1–T5 are statements about `L` alone):

1. `deficit L u := Σ d ∈ (Ico 1 u).filter (· ∉ L), (u − d)`  (= `Δ(u)`),
   `miss L v := v − (L.filter (fun d => 1 ≤ d ∧ d ≤ v)).card`  (= `m(v)`).
2. `deficit_eq_sum_miss : deficit L u = Σ v ∈ range u, miss L v`   (T1)
3. `miss_succ : miss L (v+1) = miss L v + (if v+1 ∈ L then 0 else 1)`; monotonicity, and
   `deficit_succ : deficit L (u+1) = deficit L u + miss L u`   (T2)
4. `deficit_eq_zero_iff : deficit L u = 0 ↔ ∀ d, 1 ≤ d → d < u → d ∈ L`   (T3) and
   `card_le_of_deficit_eq_zero : deficit L u = 0 → u − 1 ≤ L.card`
5. `le_deficit_of_le : v₀ ≤ u → (u − v₀) * miss L v₀ ≤ deficit L u`   (T4)
6. `deficit_floor : D ≤ u → (u − D) * (u − D − 1) ≤ 2 * deficit L u`   (T5)
7. `sum_lag_weights_add_deficit : Σ d ∈ Ico 1 u, (u−d) = (Σ d ∈ Ico 1 u ∩ L, (u−d)) + deficit L u`
   (the `P + Δ = u(u−1)/2` bridge, matching the foundation lane's `P`).
8. Specialisation to a Sidon `A : Finset ℕ` with `hS : IsSidon A`: `D = A.card*(A.card−1)/2`.

Everything is finite-sum arithmetic over `ℕ`; no analysis, no measure theory. `#print axioms` must
show only `propext, Classical.choice, Quot.sound`; no `sorry`.

---

## 9. Lean formalisation — **done** (`LagDeficit.lean`, this directory)

`LagDeficit.lean` compiles with `lean LagDeficit.lean` (0 errors, no `sorry`; the only occurrence of
the word is in the header sentence "No `sorry`"). It uses curated imports
(`Mathlib.Algebra.BigOperators.Intervals`, `Mathlib.Algebra.Order.BigOperators.Group.Finset`, and the
`Ring/Linarith/Positivity/NormNum/GCongr` tactics) rather than all of `import Mathlib`, which matters
on the loaded VM (~20 s versus several minutes).

**Axiom audit (in the file, `#print axioms`).** All fifteen audited theorems depend on exactly
`[propext, Classical.choice, Quot.sound]`:
`deficit_eq_sum_miss` (T1), `deficit_succ` (T2), `deficit_mono`, `deficit_eq_zero_iff` (T3),
`card_le_of_deficit_eq_zero` (T3 corollary), `le_deficit` (T4), `deficit_floor` (T5),
`deficit_add_lag_weight'` (`P+Δ = u(u−1)/2`), `two_mul_sum_Ico_sub`, `sum_Ico_sub`,
`LAG_ge_staircase`, `LAG_ge_floor`, `card_lags` (the bridge `D = C(k,2)`), `deficit_floor_sidon`,
`deficit_eq_zero_sidon`.

**Statements as formalised** (`L : Finset ℕ` is the lag set; `deficit L u = Σ_{d ∈ Ico 1 u, d ∉ L}(u−d)`,
`miss L v = #{d ∈ [1,v] : d ∉ L}`, `M L v = #{d ∈ [1,v] : d ∈ L}`):

| Lean name | statement |
|---|---|
| `deficit_eq_sum_miss` | `deficit L u = Σ v ∈ range u, miss L v` |
| `deficit_succ` | `deficit L (u+1) = deficit L u + miss L u` |
| `deficit_mono` | `Monotone (deficit L)` |
| `deficit_eq_zero_iff` | `deficit L u = 0 ↔ ∀ d, 1 ≤ d → d < u → d ∈ L` |
| `card_le_of_deficit_eq_zero` | `deficit L u = 0 → u - 1 ≤ L.card` |
| `le_deficit` | `v₀ ≤ u → (u - v₀) * miss L v₀ ≤ deficit L u` |
| `deficit_floor` | `(u - L.card) * (u - L.card - 1) / 2 ≤ deficit L u` (no side condition) |
| `deficit_add_lag_weight'` | `deficit L u + Σ d ∈ (Ico 1 u).filter (· ∈ L), (u - d) = u*(u-1)/2` |
| `LAG_ge_staircase` | `2*T*((u-v₀)*miss L v₀) / u² ≤ LAG L T u` over `ℚ` |
| `LAG_ge_floor` | `2*T*((u-|L|)(u-|L|-1)/2) / u² ≤ LAG L T u` over `ℚ` |
| `card_lags` | `IsSidon A → (lags A).card = A.card * (A.card - 1) / 2` |
| `deficit_floor_sidon` | `(u - C(k,2)) * (u - C(k,2) - 1) / 2 ≤ deficit (lags A) u` |
| `deficit_eq_zero_sidon` | `deficit (lags A) u = 0 → u - 1 ≤ C(k,2)` |

**Machine-checked instances** (in the same file, by `decide`; lag sets computed from the mark lists of
writeup §4 and `m4/report.md`): `deficit = 0` for the four recorded `LAG = 0` examples
(`[0,1,4] u=2`, `[0,4,5,7,20] u=5`, `[0,4,5,17,19,25,28,35] u=5`, `[0,6,7,10,15,27,38,40,56] u=7`)
**and for the m4 set `[0,1,23,30,33,35,41,50,54]` at `u = 14`**; plus the non-example
`deficit {2} 3 = 2`.

The file proves the *algebraic* content of T1–T5; it does not formalise the window ledger itself
(that is lane d5/d1/d13's content), and it does not formalise the numerical re-verification of §6–§7
(that is done in `lagdeficit.py`, exact ℚ).

---

## 10. Cross-lane reconciliation

1. **m16 (lane d4, Lemma 1).** Their finding machine-checks "`r(d) = 1` for `1 ≤ d < u`" on the same
   four examples. That is *exactly* `deficit (lags A) u = 0` by T3; my file's `decide` instances and
   their check are two formalisations of the same fact. Their independent route (edge counts, `ā = 1`)
   and mine (lag deficit) agree, and together they show `EDGE = LAG = 0` on those examples.
2. **m3 (lane d1, Theorem A algebra).** They use `P(u) = u(u−1)/2 − Δ(u)`. My
   `deficit_add_lag_weight'` proves `Δ + Σ_{d<u, d ∈ Lags}(u−d) = u(u−1)/2` and
   `sum_Ico_sub` proves the RHS is `u(u−1)/2`, i.e. their `P` is exactly my weighted lag sum
   `Σ_{d<u, d ∈ Lags}(u−d)`. The two files can be joined on that identity.
3. **m12 (lane d15, dilation).** Their prose (`m12/PROSE_d15.md` §D6) asserts
   `Δ_{λA}(λu) = λ·Δ_A(u) + λ(λ−1)u²/2`. **This follows in two lines from my definition**: the lags of
   `λA` are exactly `λ·Lags(A)`, so splitting `d' < λu` by whether `λ | d'` gives
   `Σ_{d' < λu, λ∤d'}(λu−d') + λ·Σ_{q<u, q∉Lags}(u−q)`, and the first sum is
   `λu(λu−1)/2 − λu(u−1)/2 = λ(λ−1)u²/2`. I verified the identity exactly on **174** random
   `(A,u,λ)` triples (`lagdeficit.py` C8, 0 failures). Note: m12's *board registration* text says
   `Δ(λu) = λ²Δ(u)`, which is **not** the correct law (e.g. `Δ(u)=0`, `λ=2` gives `Δ(2u)=u² ≠ 0`);
   their prose §D6 has the right form. This is a real reconciliation, not a variant: it makes their
   dilation calculus a corollary of the telescoping identity.
4. **m15 (lane d6, Lemma 2′).** Their EDGE floor is a *quantitative* Sidon floor. My result says no
   analogous quantitative LAG floor exists in the campaign's regime (T5 vacuous) — the two are
   consistent and together they say: the whole `EDGE + LAG ≥ θ₀u` content must come from EDGE plus the
   *exact vanishing* of Δ, never from a counting bound on Δ.

---

## 11. Status of the lane

- **Derived and formalised**: T1, T2, T3 (+ corollaries), T4, T5, the `P+Δ` identity, the LAG floors,
  the Sidon bridge `D = C(k,2)`. All axiom-clean; 0 `sorry`.
- **Measured**: the four zero examples and the m4 set (exact ledger residual 0); the corpus statistics
  of §6 (168/168 vacuous, 38/168 with `Δ = 0`, up to 940 missing lags below `u` at `k = 3792`); the
  dilation law (174 triples); T1–T5 on 183 random Sidon sets.
- **Not reproduced**: the writeup's "22/22 records at `N^{3/4}`" as a corpus-level statement; the
  reproducible corpus-level figure is 38/168 (§6).
- **Not formalised**: the corpus statistics (they live in `lagdeficit.py`), and the ledger identity
  itself (imported from Theorem A; not re-derived here).
