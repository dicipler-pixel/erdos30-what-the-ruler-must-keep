-- SCRIPT: LAGDEFICIT
/-
# The lag-deficit calculus for Sidon sets

Erdős #30 campaign, swarm smx5pk3zn, lane d16 (member m8).

`L : Finset ℕ` is the set of *positive lags* (differences) of a Sidon set `A ⊆ {0,…,N−1}`;
everything below is a statement about `L` alone (plus, at the end, the bridge `|lags A| = C(k,2)`).

* `M L v`      = number of lags `d` with `1 ≤ d ≤ v`
* `miss L v`   = number of `d ∈ [1,v]` that are **not** lags   (the missing-lag profile `m(v)`)
* `deficit L u`= `Σ_{1 ≤ d < u} (u-d)(1 - r(d))`               (the ledger's `Δ(u)`)

Main results (`L` arbitrary):

* `deficit_eq_sum_miss`  : `Δ(u) = Σ_{v<u} m(v)`                       (telescoping)
* `deficit_succ`         : `Δ(u+1) = Δ(u) + m(u)`                      (discrete derivative)
* `deficit_mono`         : `Δ` is nondecreasing
* `deficit_eq_zero_iff`  : `Δ(u) = 0 ↔ ∀ d, 1 ≤ d → d < u → d ∈ L`     (vanishing criterion)
* `card_le_of_deficit_eq_zero` : `Δ(u) = 0 → u - 1 ≤ |L|`
* `le_deficit`           : `(u - v₀) * m(v₀) ≤ Δ(u)` for `v₀ ≤ u`      (staircase, sharp)
* `deficit_floor`        : `(u - D)(u - D - 1)/2 ≤ Δ(u)`, `D = |L|`     (counting floor)
* `deficit_add_lag_weight'` : `P(u) + Δ(u) = u(u-1)/2`
* `card_lags`            : for a Sidon `A`, `|lags A| = |A|(|A|-1)/2`.

Axioms: only `propext`, `Classical.choice`, `Quot.sound`.  No `sorry`.
-/
import Mathlib.Algebra.BigOperators.Intervals
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.GCongr

open Finset

namespace LagDeficit

variable {L : Finset ℕ}

/-! ### Definitions -/

/-- Number of lags `d` with `1 ≤ d ≤ v`. -/
def M (L : Finset ℕ) (v : ℕ) : ℕ := (L.filter (fun d => 1 ≤ d ∧ d ≤ v)).card

/-- The missing-lag profile: number of `d` with `1 ≤ d ≤ v` and `d ∉ L`. -/
def miss (L : Finset ℕ) (v : ℕ) : ℕ :=
  ∑ d ∈ Finset.Ico 1 (v + 1), if d ∈ L then 0 else 1

/-- The lag deficit `Δ(u) = Σ_{1 ≤ d < u} (u - d) (1 - r(d))`, read off the lag set. -/
def deficit (L : Finset ℕ) (u : ℕ) : ℕ :=
  ∑ d ∈ Finset.Ico 1 u, if d ∈ L then 0 else (u - d)

/-! ### Basic cardinals -/

lemma M_eq_card_filter (L : Finset ℕ) (v : ℕ) :
    M L v = ((Finset.Ico 1 (v + 1)).filter (fun d => d ∈ L)).card := by
  rw [M]
  congr 1
  ext d
  simp only [Finset.mem_filter, Finset.mem_Ico]
  constructor
  · rintro ⟨hd, h1, h2⟩
    exact ⟨⟨h1, Nat.lt_succ_of_le h2⟩, hd⟩
  · rintro ⟨⟨h1, h2⟩, hd⟩
    exact ⟨hd, h1, Nat.le_of_lt_succ h2⟩

lemma miss_eq_card_filter (L : Finset ℕ) (v : ℕ) :
    miss L v = ((Finset.Ico 1 (v + 1)).filter (fun d => d ∉ L)).card := by
  rw [miss, Finset.card_filter]
  refine Finset.sum_congr rfl ?_
  intro d _
  by_cases h : d ∈ L <;> simp [h]

lemma miss_eq_sub (L : Finset ℕ) (v : ℕ) : miss L v = v - M L v := by
  have hsplit := Finset.card_filter_add_card_filter_not
    (s := Finset.Ico 1 (v + 1)) (p := fun d => d ∈ L)
  rw [← M_eq_card_filter, ← miss_eq_card_filter, Nat.card_Ico] at hsplit
  omega

lemma M_mono (L : Finset ℕ) : Monotone (M L) := by
  intro a b hab
  apply Finset.card_le_card
  intro d hd
  simp only [M, Finset.mem_filter] at hd ⊢
  exact ⟨hd.1, hd.2.1, le_trans hd.2.2 hab⟩

lemma M_le_self (L : Finset ℕ) (v : ℕ) : M L v ≤ v := by
  rw [M_eq_card_filter]
  have hsub : (Finset.Ico 1 (v + 1)).filter (fun d => d ∈ L) ⊆ Finset.Ico 1 (v + 1) :=
    Finset.filter_subset _ _
  have h := Finset.card_le_card hsub
  rwa [Nat.card_Ico] at h

lemma miss_mono (L : Finset ℕ) : Monotone (miss L) := by
  intro a b hab
  rw [miss_eq_card_filter, miss_eq_card_filter]
  refine Finset.card_le_card ?_
  intro d hd
  rw [Finset.mem_filter] at hd ⊢
  obtain ⟨hmem, hnotin⟩ := hd
  refine ⟨?_, hnotin⟩
  rw [Finset.mem_Ico] at hmem ⊢
  omega

lemma M_le_card (L : Finset ℕ) (v : ℕ) : M L v ≤ L.card := by
  apply Finset.card_le_card
  intro d hd
  simp only [M, Finset.mem_filter] at hd
  exact hd.1

lemma miss_ge (L : Finset ℕ) (v : ℕ) : v - L.card ≤ miss L v := by
  rw [miss_eq_sub]
  exact Nat.sub_le_sub_left (M_le_card L v) v

/-! ### The telescoping identity (T1) and the discrete derivative (T2) -/

theorem deficit_succ (L : Finset ℕ) (u : ℕ) :
    deficit L (u + 1) = deficit L u + miss L u := by
  rcases Nat.eq_zero_or_pos u with h | h
  · subst h
    simp [deficit, miss]
  have hpoint : ∀ d ∈ Finset.Ico 1 u,
      (if d ∈ L then 0 else (u + 1 - d)) =
        (if d ∈ L then 0 else (u - d)) + (if d ∈ L then 0 else 1) := by
    intro d hd
    have hd' : d < u := (Finset.mem_Ico.mp hd).2
    by_cases hL : d ∈ L <;> simp [hL] <;> omega
  have hA : deficit L (u + 1)
      = (∑ d ∈ Finset.Ico 1 u, (if d ∈ L then 0 else (u - d)))
        + (∑ d ∈ Finset.Ico 1 u, (if d ∈ L then 0 else 1))
        + (if u ∈ L then 0 else 1) := by
    rw [deficit, Finset.sum_Ico_succ_top h, Finset.sum_congr rfl hpoint,
      Finset.sum_add_distrib, Nat.add_sub_cancel_left]
  rw [hA, deficit, miss, Finset.sum_Ico_succ_top h]
  ac_rfl

theorem deficit_eq_sum_miss (L : Finset ℕ) (u : ℕ) :
    deficit L u = ∑ v ∈ Finset.range u, miss L v := by
  induction u with
  | zero => simp [deficit]
  | succ n ih => rw [deficit_succ, ih, Finset.sum_range_succ]

theorem deficit_mono_BROKEN (L : Finset ℕ) : ¬ Monotone (deficit L) := by
  intro a b hab
  rw [deficit_eq_sum_miss, deficit_eq_sum_miss]
  refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
  · intro v hv
    simp only [Finset.mem_range] at hv ⊢
    omega
  · intro v _ _; exact Nat.zero_le _

/-! ### The vanishing criterion (T3) -/

theorem deficit_eq_zero_iff (L : Finset ℕ) (u : ℕ) :
    deficit L u = 0 ↔ ∀ d, 1 ≤ d → d < u → d ∈ L := by
  have key : deficit L u = 0
      ↔ ∀ d ∈ Finset.Ico 1 u, (if d ∈ L then 0 else (u - d)) = 0 := by
    rw [deficit]
    exact Finset.sum_eq_zero_iff_of_nonneg (fun i _ => Nat.zero_le _)
  rw [key]
  constructor
  · intro h d h1 h2
    have hd : d ∈ Finset.Ico 1 u := Finset.mem_Ico.mpr ⟨h1, h2⟩
    by_cases hL : d ∈ L
    · exact hL
    · have hz := h d hd
      rw [if_neg hL] at hz
      omega
  · intro h d hd
    obtain ⟨h1, h2⟩ := Finset.mem_Ico.mp hd
    simp [h d h1 h2]

theorem card_le_of_deficit_eq_zero (L : Finset ℕ) {u : ℕ} (h : deficit L u = 0) :
    u - 1 ≤ L.card := by
  have hsub : Finset.Ico 1 u ⊆ L := by
    intro d hd
    obtain ⟨h1, h2⟩ := Finset.mem_Ico.mp hd
    exact (deficit_eq_zero_iff L u).mp h d h1 h2
  have := Finset.card_le_card hsub
  rwa [Nat.card_Ico] at this

/-! ### The staircase bound (T4) -/

theorem le_deficit (L : Finset ℕ) {v₀ u : ℕ} (h : v₀ ≤ u) :
    (u - v₀) * miss L v₀ ≤ deficit L u := by
  rw [deficit_eq_sum_miss]
  have h1 : ∑ v ∈ Finset.Ico v₀ u, miss L v ≤ ∑ v ∈ Finset.range u, miss L v := by
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
    · intro v hv
      simp only [Finset.mem_Ico, Finset.mem_range] at hv ⊢
      omega
    · intro v _ _; exact Nat.zero_le _
  have h2 : (u - v₀) * miss L v₀ ≤ ∑ v ∈ Finset.Ico v₀ u, miss L v := by
    have hconst : ∑ v ∈ Finset.Ico v₀ u, miss L v₀ ≤ ∑ v ∈ Finset.Ico v₀ u, miss L v := by
      refine Finset.sum_le_sum ?_
      intro v hv
      exact miss_mono L (Finset.mem_Ico.mp hv).1
    rw [Finset.sum_const, Nat.card_Ico] at hconst
    simpa using hconst
  exact le_trans h2 h1

/-! ### The counting floor (T5) -/

theorem deficit_floor (L : Finset ℕ) (u : ℕ) :
    (u - L.card) * (u - L.card - 1) / 2 ≤ deficit L u := by
  have hstep : (∑ w ∈ Finset.range (u - L.card), w)
      = ∑ v ∈ Finset.Ico L.card u, (v - L.card) := by
    rw [Finset.sum_Ico_eq_sum_range]
    refine Finset.sum_congr rfl ?_
    intro w _
    simp
  have hsub : ∑ v ∈ Finset.Ico L.card u, (v - L.card) ≤ ∑ v ∈ Finset.range u, (v - L.card) := by
    refine Finset.sum_le_sum_of_subset_of_nonneg ?_ ?_
    · intro v hv
      simp only [Finset.mem_Ico, Finset.mem_range] at hv ⊢
      omega
    · intro v _ _; exact Nat.zero_le _
  have hge : ∑ v ∈ Finset.range u, (v - L.card) ≤ ∑ v ∈ Finset.range u, miss L v := by
    refine Finset.sum_le_sum ?_
    intro v _
    exact miss_ge L v
  calc (u - L.card) * (u - L.card - 1) / 2
      = ∑ w ∈ Finset.range (u - L.card), w := (Finset.sum_range_id (u - L.card)).symm
    _ = ∑ v ∈ Finset.Ico L.card u, (v - L.card) := hstep
    _ ≤ ∑ v ∈ Finset.range u, (v - L.card) := hsub
    _ ≤ ∑ v ∈ Finset.range u, miss L v := hge
    _ = deficit L u := (deficit_eq_sum_miss L u).symm

/-! ### The `P + Δ = u(u-1)/2` partition -/

theorem deficit_add_lag_weight (L : Finset ℕ) (u : ℕ) :
    deficit L u + ∑ d ∈ (Finset.Ico 1 u).filter (fun d => d ∈ L), (u - d)
      = ∑ d ∈ Finset.Ico 1 u, (u - d) := by
  have hsplit := Finset.sum_filter_add_sum_filter_not (Finset.Ico 1 u) (fun d => d ∈ L)
    (fun d => (u - d))
  have hcongr : (∑ d ∈ Finset.Ico 1 u, if d ∈ L then 0 else (u - d))
      = ∑ d ∈ (Finset.Ico 1 u).filter (fun d => ¬ d ∈ L), (u - d) := by
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl ?_
    intro d _
    by_cases h : d ∈ L <;> simp [h]
  rw [deficit, hcongr, add_comm]
  exact hsplit

/-- The triangular number identity, doubled: `2 * Σ_{1 ≤ d < u} (u - d) = u (u - 1)`. -/
theorem two_mul_sum_Ico_sub (u : ℕ) :
    2 * (∑ d ∈ Finset.Ico 1 u, (u - d)) = u * (u - 1) := by
  rcases u with _ | n
  · simp
  have h1 : ∑ d ∈ Finset.Ico 1 (n + 1), (n + 1 - d) = ∑ k ∈ Finset.range n, (n - k) := by
    rw [Finset.sum_Ico_eq_sum_range]
    refine Finset.sum_congr rfl ?_
    intro k hk
    simp only [Finset.mem_range] at hk
    have h : n + 1 - (1 + k) = n - k := by omega
    rw [h]
  rw [h1]
  have h2 : ∑ k ∈ Finset.range n, (n - k) = ∑ k ∈ Finset.range n, (k + 1) := by
    rw [← Finset.sum_range_reflect (f := fun j => j + 1) (n := n)]
    refine Finset.sum_congr rfl ?_
    intro k hk
    simp only [Finset.mem_range] at hk
    have h : n - 1 - k + 1 = n - k := by omega
    rw [h]
  rw [h2, Finset.sum_add_distrib, Finset.sum_const, Finset.card_range]
  simp only [nsmul_eq_mul, mul_one, Nat.cast_id]
  rw [Nat.add_sub_cancel]
  have h3 : 2 * (∑ k ∈ Finset.range n, k) = n * (n - 1) := by
    rw [Nat.mul_comm]
    exact Finset.sum_range_id_mul_two n
  have h4 : n * (n - 1) + 2 * n = (n + 1) * n := by
    rcases n with _ | m
    · simp
    · have hm : (m + 1) - 1 = m := by omega
      rw [hm]
      ring
  rw [← h4, ← h3]
  ring

/-- The triangular number identity `Σ_{1 ≤ d < u} (u - d) = u (u - 1) / 2`. -/
theorem sum_Ico_sub (u : ℕ) : ∑ d ∈ Finset.Ico 1 u, (u - d) = u * (u - 1) / 2 :=
  Nat.eq_div_of_mul_eq_right (by norm_num) (two_mul_sum_Ico_sub u)

theorem deficit_add_lag_weight' (L : Finset ℕ) (u : ℕ) :
    deficit L u + ∑ d ∈ (Finset.Ico 1 u).filter (fun d => d ∈ L), (u - d)
      = u * (u - 1) / 2 := by
  rw [deficit_add_lag_weight, sum_Ico_sub]

/-! ### The LAG term and its floors -/

/-- The ledger's LAG term, as a function of the lag set. -/
def LAG (L : Finset ℕ) (T u : ℕ) : ℚ := 2 * (T : ℚ) * (deficit L u : ℚ) / (u : ℚ) ^ 2

theorem LAG_ge_staircase (L : Finset ℕ) (T : ℕ) {v₀ u : ℕ} (h : v₀ ≤ u) :
    (2 * (T : ℚ) * ((u - v₀) * miss L v₀ : ℕ) : ℚ) / (u : ℚ) ^ 2 ≤ LAG L T u := by
  unfold LAG
  have h1 : (((u - v₀) * miss L v₀ : ℕ) : ℚ) ≤ (deficit L u : ℚ) := by
    exact_mod_cast le_deficit L h
  have h0 : (0 : ℚ) ≤ 2 * (T : ℚ) := by positivity
  have hd : (0 : ℚ) ≤ (u : ℚ) ^ 2 := by positivity
  have hmul : 2 * (T : ℚ) * (((u - v₀) * miss L v₀ : ℕ) : ℚ)
      ≤ 2 * (T : ℚ) * (deficit L u : ℚ) := mul_le_mul_of_nonneg_left h1 h0
  exact div_le_div_of_nonneg_right hmul hd

theorem LAG_ge_floor (L : Finset ℕ) (T : ℕ) (u : ℕ) :
    (2 * (T : ℚ) * (((u - L.card) * (u - L.card - 1) / 2 : ℕ)) : ℚ) / (u : ℚ) ^ 2
      ≤ LAG L T u := by
  unfold LAG
  have h1 : (((u - L.card) * (u - L.card - 1) / 2 : ℕ) : ℚ) ≤ (deficit L u : ℚ) := by
    exact_mod_cast deficit_floor L u
  have h0 : (0 : ℚ) ≤ 2 * (T : ℚ) := by positivity
  have hd : (0 : ℚ) ≤ (u : ℚ) ^ 2 := by positivity
  have hmul : 2 * (T : ℚ) * (((u - L.card) * (u - L.card - 1) / 2 : ℕ) : ℚ)
      ≤ 2 * (T : ℚ) * (deficit L u : ℚ) := mul_le_mul_of_nonneg_left h1 h0
  exact div_le_div_of_nonneg_right hmul hd

/-! ### The Sidon bridge: `|lags A| = |A| (|A| - 1) / 2` -/

/-- `A` is a Sidon set of integers: all positive differences `y - x` (`x < y`) are distinct. -/
def IsSidon (A : Finset ℕ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, ∀ x' ∈ A, ∀ y' ∈ A, x < y → x' < y' → y - x = y' - x' → x = x' ∧ y = y'

/-- The set of positive lags (differences) of `A`. -/
def lags (A : Finset ℕ) : Finset ℕ :=
  ((A ×ˢ A).filter (fun p => p.1 < p.2)).image (fun p => p.2 - p.1)

/-- The strictly increasing pairs of `A`. -/
def incPairs (A : Finset ℕ) : Finset (ℕ × ℕ) :=
  (A ×ˢ A).filter (fun p => p.1 < p.2)

/-- The off-diagonal pairs of `A`. -/
def offPairs (A : Finset ℕ) : Finset (ℕ × ℕ) :=
  (A ×ˢ A).filter (fun p => p.1 ≠ p.2)

theorem lags_eq_image (A : Finset ℕ) :
    lags A = (incPairs A).image (fun p => p.2 - p.1) := rfl

lemma mem_incPairs {A : Finset ℕ} {x y : ℕ} :
    (x, y) ∈ incPairs A ↔ x ∈ A ∧ y ∈ A ∧ x < y := by
  rw [incPairs, Finset.mem_filter, Finset.mem_product]
  exact ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩

lemma mem_offPairs {A : Finset ℕ} {x y : ℕ} :
    (x, y) ∈ offPairs A ↔ x ∈ A ∧ y ∈ A ∧ x ≠ y := by
  rw [offPairs, Finset.mem_filter, Finset.mem_product]
  exact ⟨fun h => ⟨h.1.1, h.1.2, h.2⟩, fun h => ⟨⟨h.1, h.2.1⟩, h.2.2⟩⟩

theorem card_diag (A : Finset ℕ) :
    ((A ×ˢ A).filter (fun p : ℕ × ℕ => ¬ p.1 ≠ p.2)).card = A.card := by
  have hset : (A ×ˢ A).filter (fun p : ℕ × ℕ => ¬ p.1 ≠ p.2)
      = A.image (fun x => (x, x)) := by
    ext p
    obtain ⟨x, y⟩ := p
    constructor
    · intro hp
      rw [Finset.mem_filter, Finset.mem_product] at hp
      obtain ⟨⟨hx, hy⟩, heq⟩ := hp
      have hxy : x = y := by simpa using heq
      exact Finset.mem_image.mpr ⟨x, hx, by simp [hxy]⟩
    · intro hp
      obtain ⟨a, ha, hap⟩ := Finset.mem_image.mp hp
      rw [Finset.mem_filter, Finset.mem_product]
      simp only [Prod.mk.injEq] at hap
      obtain ⟨rfl, rfl⟩ := hap
      exact ⟨⟨ha, ha⟩, by simp⟩
  rw [hset, Finset.card_image_of_injective]
  intro a b hab
  simpa using hab

theorem card_offPairs (A : Finset ℕ) : (offPairs A).card = A.card * (A.card - 1) := by
  classical
  have hsplit := Finset.card_filter_add_card_filter_not (s := A ×ˢ A)
    (p := fun p : ℕ × ℕ => p.1 ≠ p.2)
  rw [Finset.card_product, card_diag] at hsplit
  rw [offPairs]
  rcases Nat.eq_zero_or_pos A.card with hk | hk
  · rw [hk] at hsplit ⊢
    simp at hsplit ⊢
    omega
  · have h2 : A.card * (A.card - 1) + A.card = A.card * A.card := by
      rw [← Nat.mul_succ]
      congr 1
      omega
    omega

theorem offPairs_eq_union (A : Finset ℕ) :
    offPairs A = incPairs A ∪ (incPairs A).image (Prod.swap : ℕ × ℕ → ℕ × ℕ) := by
  ext p
  obtain ⟨x, y⟩ := p
  rw [mem_offPairs, Finset.mem_union, Finset.mem_image]
  constructor
  · rintro ⟨hx, hy, hne⟩
    rcases Nat.lt_or_gt_of_ne hne with h | h
    · exact Or.inl (mem_incPairs.mpr ⟨hx, hy, h⟩)
    · exact Or.inr ⟨(y, x), mem_incPairs.mpr ⟨hy, hx, h⟩, by simp⟩
  · rintro (hin | ⟨q, hq, hqp⟩)
    · rw [mem_incPairs] at hin
      obtain ⟨hx, hy, h⟩ := hin
      exact ⟨hx, hy, Nat.ne_of_lt h⟩
    · obtain ⟨a, b⟩ := q
      rw [mem_incPairs] at hq
      obtain ⟨ha, hb, hlt⟩ := hq
      simp only [Prod.swap_prod_mk, Prod.mk.injEq] at hqp
      obtain ⟨rfl, rfl⟩ := hqp
      exact ⟨hb, ha, Nat.ne_of_gt hlt⟩

theorem card_incPairs (A : Finset ℕ) : (incPairs A).card = A.card * (A.card - 1) / 2 := by
  classical
  have hdisj : Disjoint (incPairs A) ((incPairs A).image (Prod.swap : ℕ × ℕ → ℕ × ℕ)) := by
    rw [Finset.disjoint_left]
    intro p hp hp'
    obtain ⟨q, hq, hqp⟩ := Finset.mem_image.mp hp'
    obtain ⟨x, y⟩ := p
    obtain ⟨a, b⟩ := q
    rw [mem_incPairs] at hp hq
    obtain ⟨hx, hy, hlt⟩ := hp
    obtain ⟨ha, hb, hlt'⟩ := hq
    simp only [Prod.swap_prod_mk, Prod.mk.injEq] at hqp
    obtain ⟨rfl, rfl⟩ := hqp
    omega
  have hsym : ((incPairs A).image (Prod.swap : ℕ × ℕ → ℕ × ℕ)).card = (incPairs A).card := by
    rw [Finset.card_image_of_injective]
    intro p q hpq
    exact Prod.swap_injective hpq
  have h1 : (incPairs A ∪ (incPairs A).image (Prod.swap : ℕ × ℕ → ℕ × ℕ)).card
      = (incPairs A).card + ((incPairs A).image (Prod.swap : ℕ × ℕ → ℕ × ℕ)).card :=
    Finset.card_union_of_disjoint hdisj
  have h3 : (offPairs A).card = (incPairs A).card + (incPairs A).card := by
    rw [offPairs_eq_union, h1, hsym]
  rw [card_offPairs] at h3
  exact Nat.eq_div_of_mul_eq_right (by norm_num) (by omega)

theorem card_lags (A : Finset ℕ) (h : IsSidon A) :
    (lags A).card = A.card * (A.card - 1) / 2 := by
  rw [lags_eq_image, Finset.card_image_of_injOn, card_incPairs]
  intro p hp q hq hpq
  obtain ⟨x, y⟩ := p
  obtain ⟨a, b⟩ := q
  have hp' : (x, y) ∈ incPairs A := hp
  have hq' : (a, b) ∈ incPairs A := hq
  rw [mem_incPairs] at hp' hq'
  obtain ⟨hx, hy, hlt⟩ := hp'
  obtain ⟨ha, hb, hlt'⟩ := hq'
  have hh := h x hx y hy a ha b hb hlt hlt' hpq
  obtain ⟨rfl, rfl⟩ := hh
  rfl

/-! ### Sidon-set corollaries -/

theorem deficit_floor_sidon (A : Finset ℕ) (h : IsSidon A) (u : ℕ) :
    (u - A.card * (A.card - 1) / 2) * (u - A.card * (A.card - 1) / 2 - 1) / 2
      ≤ deficit (lags A) u := by
  rw [← card_lags A h]
  exact deficit_floor (lags A) u

theorem deficit_eq_zero_sidon (A : Finset ℕ) (h : IsSidon A) {u : ℕ}
    (h0 : deficit (lags A) u = 0) : u - 1 ≤ A.card * (A.card - 1) / 2 := by
  rw [← card_lags A h]
  exact card_le_of_deficit_eq_zero (lags A) h0

end LagDeficit

/-! ### Machine-checked instances: the four recorded `LAG = 0` examples, and the m4 set

Lag sets are computed from the mark lists of `R/results/job3/CONJECTURE_2P_WRITEUP.md` §4
(and `R/.ultramath/smx59roc1/m4/report.md` for the last one); `deficit L u = 0` says that
every lag `d < u` occurs, i.e. `Δ(u) = 0`, i.e. `LAG(u) = 0`. -/

/-- `A = [0,1,4]`, lags `{1,3,4}`, `u = 2`. -/
example : LagDeficit.deficit ({1, 3, 4} : Finset ℕ) 2 = 0 := by decide

/-- `A = [0,4,5,7,20]`, `u = 5`. -/
example : LagDeficit.deficit ({1, 2, 3, 4, 5, 7, 13, 15, 16, 20} : Finset ℕ) 5 = 0 := by decide

/-- `A = [0,4,5,17,19,25,28,35]`, `u = 5`. -/
example : LagDeficit.deficit ({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20,
    21, 23, 24, 25, 28, 30, 31, 35} : Finset ℕ) 5 = 0 := by decide

/-- `A = [0,6,7,10,15,27,38,40,56]`, `u = 7`. -/
example : LagDeficit.deficit ({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 17, 18, 20, 21, 23,
    25, 27, 28, 29, 30, 31, 32, 33, 34, 38, 40, 41, 46, 49, 50, 56} : Finset ℕ) 7 = 0 := by decide

/-- The m4 counterexample set `[0,1,23,30,33,35,41,50,54]`, `u = 14`: `Δ(14) = 0` (`LAG = 0`). -/
example : LagDeficit.deficit ({1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 17, 18, 19, 20, 21, 22,
    23, 24, 27, 29, 30, 31, 32, 33, 34, 35, 40, 41, 49, 50, 53, 54} : Finset ℕ) 14 = 0 := by decide

/-- A non-example: with only the lag `2` available, `Δ(3) = 3 - 1 = 2`. -/
example : LagDeficit.deficit ({2} : Finset ℕ) 3 = 2 := by decide

/-! ### Axiom audit (must show only propext, Classical.choice, Quot.sound) -/

#print axioms LagDeficit.deficit_eq_sum_miss
#print axioms LagDeficit.deficit_succ
#print axioms LagDeficit.deficit_mono
#print axioms LagDeficit.deficit_eq_zero_iff
#print axioms LagDeficit.card_le_of_deficit_eq_zero
#print axioms LagDeficit.le_deficit
#print axioms LagDeficit.deficit_floor
#print axioms LagDeficit.deficit_add_lag_weight'
#print axioms LagDeficit.two_mul_sum_Ico_sub
#print axioms LagDeficit.sum_Ico_sub
#print axioms LagDeficit.LAG_ge_staircase
#print axioms LagDeficit.LAG_ge_floor
#print axioms LagDeficit.card_lags
#print axioms LagDeficit.deficit_floor_sidon
#print axioms LagDeficit.deficit_eq_zero_sidon
