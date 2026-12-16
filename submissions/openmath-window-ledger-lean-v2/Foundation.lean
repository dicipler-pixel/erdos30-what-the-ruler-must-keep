-- SCRIPT: Foundation.lean
/-
Erdős #30 — FOUNDATION (swarm smx5pk3zn, member m10, lane d5).

Window counts, the pair identities, and the exact window ledger (Theorem A), over ℚ.
Companion prose: PROSE_FOUNDATION.md (statements F1–F5, grades, sources).

Conventions (identical to BUILD_TRUE_R1.md §1–2 and to eye_ledger.py):
  A ⊆ {0,…,N-1}, k = |A|, T = N+u-1 window positions t = -(u-1), …, N-1,
  a_t = |A ∩ [t, t+u-1]|,  ā = ku/T,
  lagCount d = #{(x,y) ∈ A×A : y-x = d} = #{x ∈ A : x+d ∈ A},
  P  = Σ_{d=1}^{u-1} (u-d)·lagCount d,   Δ = Σ_{d=1}^{u-1} (u-d)·(1-lagCount d),
  V, V_edge, V_int are all taken about the GLOBAL mean ā,
  BOUND = (u-1)²/u - N/u + kT/u,  EDGE = T·V_edge/u²,  LAG = 2TΔ/u²,  INTERIOR = T·V_int/u².
-/
import Mathlib

set_option maxHeartbeats 1000000

namespace Erdos30
open Finset

/-! ## 0. The definitions -/

/-- The window (bubble) of length `u` at position `t`: the integers `t, …, t+u-1`. -/
def win (u : ℕ) (t : ℤ) : Finset ℤ := Finset.Icc t (t + (u : ℤ) - 1)

/-- The window count `a_t`: the number of marks of `A` in the window at `t`. -/
def bub (A : Finset ℤ) (u : ℕ) (t : ℤ) : ℕ := (A ∩ win u t).card

/-- The window positions `t = -(u-1), …, N-1`; there are `N + u - 1` of them. -/
def winRange (N u : ℕ) : Finset ℤ := Finset.Icc (-((u : ℤ) - 1)) ((N : ℤ) - 1)

/-- Interior windows: those fully inside `{0,…,N-1}`, i.e. `t ∈ [0, N-u]`. -/
def intWin (N u : ℕ) : Finset ℤ := Finset.Icc 0 ((N : ℤ) - u)

/-- Edge windows: the other `2(u-1)`, those sticking out past an end. -/
def edgeWin (N u : ℕ) : Finset ℤ := winRange N u \ intWin N u

/-- The positive short lags `d = 1, …, u-1`, as a finite set of integers. -/
def lagSet (u : ℕ) : Finset ℤ := Finset.Icc 1 ((u : ℤ) - 1)

/-- The lag count: the number of ordered pairs `(x,y) ∈ A × A` with `y - x = d`
(equivalently `#{x ∈ A : x + d ∈ A}`; for `d > 0` these agree). -/
def lagCount (A : Finset ℤ) (d : ℤ) : ℕ := (A.filter (fun x => x + d ∈ A)).card

/-- Sidon (Golomb) set: unordered sums of two marks are injective. -/
def SidonSet (A : Finset ℤ) : Prop :=
  ∀ x ∈ A, ∀ y ∈ A, ∀ x' ∈ A, ∀ y' ∈ A, x + y = x' + y' →
    (x = x' ∧ y = y') ∨ (x = y' ∧ y = x')

/-- The mean window count `ā = k·u/T` with `T = N+u-1`. -/
def abar (A : Finset ℤ) (N u : ℕ) : ℚ := (A.card : ℚ) * u / ((N : ℚ) + u - 1)

/-- The increasing-pair sum: `Σ_{x<y ∈ A} (u - (y-x))⁺`, the natural `P(u)`. -/
def pairSum (A : Finset ℤ) (u : ℕ) : ℚ :=
  ∑ x ∈ A, ∑ y ∈ A, (if x < y then ((((u : ℤ) - (y - x)).toNat) : ℚ) else 0)

/-- `P(u)`: the weighted count of used short lags, `Σ_{d=1}^{u-1} (u-d)·lagCount d`. -/
def Pw (A : Finset ℤ) (u : ℕ) : ℚ :=
  ∑ d ∈ lagSet u, ((((u : ℤ) - d : ℤ)) : ℚ) * (lagCount A d : ℚ)

/-- `Δ(u)`: the weighted count of unused short lags, `Σ_{d=1}^{u-1} (u-d)·(1-lagCount d)`. -/
def Delta (A : Finset ℤ) (u : ℕ) : ℚ :=
  ∑ d ∈ lagSet u, ((((u : ℤ) - d : ℤ)) : ℚ) * (1 - (lagCount A d : ℚ))

/-- The bubble variance `V = Σ_t (a_t - ā)²`. -/
def V (A : Finset ℤ) (N u : ℕ) : ℚ :=
  ∑ t ∈ winRange N u, (((bub A u t : ℕ) : ℚ) - abar A N u) ^ 2

/-- The variance carried by the edge windows. -/
def Vedge (A : Finset ℤ) (N u : ℕ) : ℚ :=
  ∑ t ∈ edgeWin N u, (((bub A u t : ℕ) : ℚ) - abar A N u) ^ 2

/-- The variance carried by the interior windows. -/
def Vint (A : Finset ℤ) (N u : ℕ) : ℚ :=
  ∑ t ∈ intWin N u, (((bub A u t : ℕ) : ℚ) - abar A N u) ^ 2

/-- `BOUND(u) = (u-1)²/u - N/u + kT/u`. -/
def BOUND (N u k : ℕ) : ℚ :=
  ((u : ℚ) - 1) ^ 2 / (u : ℚ) - (N : ℚ) / (u : ℚ) + (k : ℚ) * ((N : ℚ) + u - 1) / (u : ℚ)

/-- `EDGE(u) = T·V_edge/u²`. -/
def EDGE (A : Finset ℤ) (N u : ℕ) : ℚ := ((N : ℚ) + u - 1) * Vedge A N u / (u : ℚ) ^ 2

/-- `LAG(u) = 2TΔ/u²`. -/
def LAG (A : Finset ℤ) (N u : ℕ) : ℚ := 2 * (((N : ℚ) + u - 1) * Delta A u) / (u : ℚ) ^ 2

/-- `INTERIOR(u) = T·V_int/u²`. -/
def INTERIOR (A : Finset ℤ) (N u : ℕ) : ℚ := ((N : ℚ) + u - 1) * Vint A N u / (u : ℚ) ^ 2

/-! ## 1. Elementary window facts -/

lemma bub_cast {A : Finset ℤ} (u : ℕ) (t : ℤ) :
    ((bub A u t : ℕ) : ℚ) = ∑ x ∈ A, (if x ∈ win u t then (1 : ℚ) else 0) := by
  have h : bub A u t = (A.filter (fun x => x ∈ win u t)).card := by
    rw [bub, Finset.filter_mem_eq_inter]
  rw [h]
  exact (Finset.sum_boole (R := ℚ) (fun x => x ∈ win u t) A).symm

/-- A mark `x ∈ [0,N-1]` lies in exactly `u` of the `T` windows. -/
lemma sum_win_indicator (N u : ℕ) {x : ℤ} (hx0 : 0 ≤ x) (hxN : x ≤ (N : ℤ) - 1) :
    ∑ t ∈ winRange N u, (if x ∈ win u t then (1 : ℚ) else 0) = (u : ℚ) := by
  rw [Finset.sum_boole]
  have hset : (winRange N u).filter (fun t => x ∈ win u t) = Finset.Icc (x - (u : ℤ) + 1) x := by
    ext t
    simp only [Finset.mem_filter, winRange, win, Finset.mem_Icc]
    omega
  rw [hset, Int.card_Icc]
  have h2 : x + 1 - (x - (u : ℤ) + 1) = (u : ℤ) := by ring
  rw [h2]
  have h3 : ((u : ℤ)).toNat = u := by simp
  rw [h3]

/-- Two marks `x,y ∈ [0,N-1]` lie together in exactly `(u - |y-x|)⁺` windows. -/
lemma pair_win_indicator (N u : ℕ) {x y : ℤ} (hx0 : 0 ≤ x) (hxN : x ≤ (N : ℤ) - 1)
    (hy0 : 0 ≤ y) (hyN : y ≤ (N : ℤ) - 1) :
    ∑ t ∈ winRange N u, (if x ∈ win u t ∧ y ∈ win u t then (1 : ℚ) else 0)
      = (((u : ℤ) - |y - x|).toNat : ℚ) := by
  rw [Finset.sum_boole]
  have hset : (winRange N u).filter (fun t => x ∈ win u t ∧ y ∈ win u t)
      = Finset.Icc (max x y - (u : ℤ) + 1) (min x y) := by
    ext t
    simp only [Finset.mem_filter, winRange, win, Finset.mem_Icc]
    constructor
    · rintro ⟨⟨h1, h2⟩, ⟨h3, h4⟩, ⟨h5, h6⟩⟩
      exact ⟨by omega, by omega⟩
    · rintro ⟨h1, h2⟩
      exact ⟨⟨by omega, by omega⟩, ⟨by omega, by omega⟩, ⟨by omega, by omega⟩⟩
  rw [hset, Int.card_Icc]
  have h2 : min x y + 1 - (max x y - (u : ℤ) + 1) = (u : ℤ) - (max x y - min x y) := by ring
  have h3 : max x y - min x y = |y - x| := by
    rcases le_total y x with h | h
    · rw [max_eq_left h, min_eq_right h, abs_of_nonpos (by omega)]; try ring
    · rw [max_eq_right h, min_eq_left h, abs_of_nonneg (by omega)]; try ring
  rw [h2, h3]

lemma card_winRange (N u : ℕ) (hNu : 1 ≤ N + u) : (winRange N u).card = N + u - 1 := by
  rw [winRange, Int.card_Icc]
  have h : (N : ℤ) - 1 + 1 - (-((u : ℤ) - 1)) = ((N + u - 1 : ℕ) : ℤ) := by
    rw [Nat.cast_sub hNu]; push_cast; try ring
  rw [h]; simp

lemma card_intWin {N u : ℕ} (huN : u ≤ N) : (intWin N u).card = N - u + 1 := by
  rw [intWin, Int.card_Icc]
  have h : (N : ℤ) - u + 1 - 0 = ((N - u + 1 : ℕ) : ℤ) := by
    omega
  rw [h]; simp

lemma intWin_subset_winRange {N u : ℕ} (hu : 1 ≤ u) (huN : u ≤ N) :
    intWin N u ⊆ winRange N u := by
  intro t ht
  simp only [intWin, winRange, Finset.mem_Icc] at ht ⊢
  omega

lemma card_edgeWin {N u : ℕ} (hu : 1 ≤ u) (huN : u ≤ N) : (edgeWin N u).card = 2 * (u - 1) := by
  have hinter : intWin N u ∩ winRange N u = intWin N u :=
    Finset.inter_eq_left.2 (intWin_subset_winRange hu huN)
  rw [edgeWin, Finset.card_sdiff, hinter, card_winRange N u (by omega), card_intWin huN]
  omega

/-! ## 2. F1: the first pair identity `Σ_t a_t = k·u` -/

theorem sum_bub {A : Finset ℤ} {N u : ℕ} (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) :
    ∑ t ∈ winRange N u, ((bub A u t : ℕ) : ℚ) = (A.card : ℚ) * (u : ℚ) := by
  simp only [bub_cast]
  rw [Finset.sum_comm]
  have hinner : ∀ x ∈ A, ∑ t ∈ winRange N u, (if x ∈ win u t then (1 : ℚ) else 0) = (u : ℚ) := by
    intro x hx
    have h := Finset.mem_Icc.1 (hA hx)
    exact sum_win_indicator N u h.1 h.2
  rw [Finset.sum_congr rfl hinner, Finset.sum_const, nsmul_eq_mul]

/-! ## 3. F2: the second pair identity `Σ_t a_t² = k·u + 2P(u)` -/

lemma bub_sq_cast {A : Finset ℤ} (u : ℕ) (t : ℤ) :
    (((bub A u t : ℕ) : ℚ)) ^ 2
      = ∑ x ∈ A, ∑ y ∈ A, (if x ∈ win u t ∧ y ∈ win u t then (1 : ℚ) else 0) := by
  rw [bub_cast, sq, Finset.sum_mul_sum]
  refine Finset.sum_congr rfl (fun x _ => Finset.sum_congr rfl (fun y _ => ?_))
  by_cases hx : x ∈ win u t <;> by_cases hy : y ∈ win u t <;> simp [hx, hy]

/-- The diagonal/above/below split of a double sum, with the below-sum equal to the
above-sum for an even weight (the swap of the two summation indices). -/
lemma swap_double_sum (A : Finset ℤ) (F : ℤ → ℚ) :
    ∑ x ∈ A, ∑ y ∈ A, (if y < x then F (x - y) else 0)
      = ∑ x ∈ A, ∑ y ∈ A, (if x < y then F (y - x) else 0) :=
  Finset.sum_comm

lemma double_sum_split {A : Finset ℤ} (F : ℤ → ℚ) (hF : ∀ d, F (-d) = F d) :
    ∑ x ∈ A, ∑ y ∈ A, F (y - x)
      = (A.card : ℚ) * F 0 + 2 * ∑ x ∈ A, ∑ y ∈ A, (if x < y then F (y - x) else 0) := by
  have hpt : ∀ x ∈ A, ∀ y ∈ A, F (y - x)
      = (if y = x then F (y - x) else 0)
        + ((if y < x then F (y - x) else 0) + (if x < y then F (y - x) else 0)) := by
    intro x _ y _
    rcases lt_trichotomy y x with h | h | h
    · simp [h, ne_of_lt h, lt_asymm h]
    · subst h; simp
    · simp [h, ne_of_gt h, not_lt_of_gt h]
  have hd : ∑ x ∈ A, ∑ y ∈ A, (if y = x then F (y - x) else 0) = (A.card : ℚ) * F 0 := by
    have h1 : ∀ x ∈ A, ∑ y ∈ A, (if y = x then F (y - x) else 0) = F 0 := by
      intro x hx
      rw [← Finset.sum_filter]
      have hf : A.filter (fun y => y = x) = {x} := by
        ext y
        simp only [Finset.mem_filter, Finset.mem_singleton]
        exact ⟨fun hh => hh.2, fun hh => ⟨hh ▸ hx, hh⟩⟩
      rw [hf, Finset.sum_singleton]
      simp
    rw [Finset.sum_congr rfl h1, Finset.sum_const, nsmul_eq_mul]
  have hb : ∑ x ∈ A, ∑ y ∈ A, (if y < x then F (y - x) else 0)
      = ∑ x ∈ A, ∑ y ∈ A, (if x < y then F (y - x) else 0) := by
    have he : ∑ x ∈ A, ∑ y ∈ A, (if y < x then F (y - x) else 0)
        = ∑ x ∈ A, ∑ y ∈ A, (if y < x then F (x - y) else 0) := by
      refine Finset.sum_congr rfl (fun x _ => Finset.sum_congr rfl (fun y _ => ?_))
      by_cases h : y < x
      · rw [if_pos h, if_pos h]
        have h' : y - x = -(x - y) := by ring
        rw [h']; exact hF _
      · rw [if_neg h, if_neg h]
    rw [he, swap_double_sum]
  calc ∑ x ∈ A, ∑ y ∈ A, F (y - x)
      = ∑ x ∈ A, ∑ y ∈ A, ((if y = x then F (y - x) else 0)
          + ((if y < x then F (y - x) else 0) + (if x < y then F (y - x) else 0))) :=
        Finset.sum_congr rfl (fun x hx => Finset.sum_congr rfl (fun y hy => hpt x hx y hy))
    _ = ∑ x ∈ A, ((∑ y ∈ A, (if y = x then F (y - x) else 0))
          + ((∑ y ∈ A, (if y < x then F (y - x) else 0))
            + (∑ y ∈ A, (if x < y then F (y - x) else 0)))) :=
        Finset.sum_congr rfl (fun x _ => by rw [Finset.sum_add_distrib, Finset.sum_add_distrib])
    _ = (∑ x ∈ A, ∑ y ∈ A, (if y = x then F (y - x) else 0))
          + ((∑ x ∈ A, ∑ y ∈ A, (if y < x then F (y - x) else 0))
            + (∑ x ∈ A, ∑ y ∈ A, (if x < y then F (y - x) else 0))) := by
        rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
    _ = _ := by rw [hd, hb]; ring

/-- A nonnegative integer casts to `ℚ` the same as its `toNat`. -/
lemma int_toNat_cast_eq {z : ℤ} (h : 0 ≤ z) : (((z.toNat : ℕ)) : ℚ) = ((z : ℤ) : ℚ) := by
  have h5 : (z.toNat : ℤ) = z := Int.toNat_of_nonneg h
  calc (((z.toNat : ℕ)) : ℚ) = ((((z.toNat : ℕ)) : ℤ) : ℚ) := by push_cast; ring
    _ = ((z : ℤ) : ℚ) := by rw [h5]

/-- Summing a single-term indicator: `Σ_{d ∈ s} [d = a]·c = [a ∈ s]·c`. -/
lemma sum_ite_eq_mem {s : Finset ℤ} {a : ℤ} (f : ℤ → ℚ) :
    ∑ d ∈ s, (if d = a then f d else 0) = (if a ∈ s then f a else 0) := by
  rw [← Finset.sum_filter]
  by_cases h : a ∈ s
  · have hf : s.filter (fun d => d = a) = {a} := by
      ext d
      simp only [Finset.mem_filter, Finset.mem_singleton]
      exact ⟨fun hh => hh.2, fun hh => ⟨hh ▸ h, hh⟩⟩
    rw [hf, Finset.sum_singleton, if_pos h]
  · have hf : s.filter (fun d => d = a) = ∅ := by
      rw [Finset.filter_eq_empty_iff]
      intro d hd heq
      subst heq
      exact h hd
    rw [hf, Finset.sum_empty, if_neg h]

/-- For one mark `x`: the weighted count of the marks above it is the weighted count of the
short lags that start at it. -/
lemma sum_above_eq (A : Finset ℤ) (u : ℕ) (x : ℤ) :
    ∑ y ∈ A, (if x < y then ((((u : ℤ) - (y - x)).toNat) : ℚ) else 0)
      = ∑ d ∈ lagSet u, ((((u : ℤ) - d : ℤ)) : ℚ) * (if x + d ∈ A then (1 : ℚ) else 0) := by
  have hpt : ∀ y ∈ A, (if x < y then ((((u : ℤ) - (y - x)).toNat) : ℚ) else 0)
      = ∑ d ∈ lagSet u, (if d = y - x then ((((u : ℤ) - d : ℤ)) : ℚ) else 0) := by
    intro y _
    by_cases hxy : x < y
    · rw [if_pos hxy, sum_ite_eq_mem (fun d : ℤ => ((((u : ℤ) - d : ℤ)) : ℚ))]
      by_cases hmem : (y - x) ∈ lagSet u
      · rw [if_pos hmem]
        simp only [lagSet, Finset.mem_Icc] at hmem
        have hpos : (0:ℤ) ≤ (u : ℤ) - (y - x) := by omega
        rw [int_toNat_cast_eq hpos]
      · rw [if_neg hmem]
        simp only [lagSet, Finset.mem_Icc, not_and_or, not_le] at hmem
        have hge : (u : ℤ) ≤ y - x := by omega
        have hnonpos : (u : ℤ) - (y - x) ≤ 0 := by omega
        rw [Int.toNat_of_nonpos hnonpos]
        simp
    · rw [if_neg hxy]
      refine (Finset.sum_eq_zero (fun d hd => ?_)).symm
      rw [if_neg]
      intro hcon
      simp only [lagSet, Finset.mem_Icc] at hd
      omega
  rw [Finset.sum_congr rfl hpt, Finset.sum_comm]
  refine Finset.sum_congr rfl (fun d _ => ?_)
  have h1 : ∑ y ∈ A, (if d = y - x then ((((u : ℤ) - d : ℤ)) : ℚ) else 0)
      = ∑ y ∈ A, (if y = x + d then ((((u : ℤ) - d : ℤ)) : ℚ) else 0) := by
    refine Finset.sum_congr rfl (fun y _ => ?_)
    by_cases h : y = x + d
    · rw [if_pos h, if_pos (by omega)]
    · rw [if_neg h, if_neg (by omega)]
  rw [h1, sum_ite_eq_mem (fun _ : ℤ => ((((u : ℤ) - d : ℤ)) : ℚ))]
  by_cases h : x + d ∈ A <;> simp [h]

/-- The increasing-pair sum equals the lag-weighted count (the bridge between the pair form
and the ledger's `P(u) = Σ_{d<u}(u-d) r(d)`). -/
lemma pairSum_eq_lagSum (A : Finset ℤ) (u : ℕ) : pairSum A u = Pw A u := by
  unfold pairSum Pw
  rw [Finset.sum_congr rfl (fun x _ => sum_above_eq A u x), Finset.sum_comm]
  refine Finset.sum_congr rfl (fun d _ => ?_)
  rw [← Finset.mul_sum, Finset.sum_boole, lagCount]
  try ring

theorem sum_bub_sq {A : Finset ℤ} {N u : ℕ} (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) :
    ∑ t ∈ winRange N u, (((bub A u t : ℕ) : ℚ)) ^ 2
      = (A.card : ℚ) * (u : ℚ) + 2 * Pw A u := by
  simp only [bub_sq_cast]
  have hswap : ∑ t ∈ winRange N u, ∑ x ∈ A, ∑ y ∈ A,
        (if x ∈ win u t ∧ y ∈ win u t then (1 : ℚ) else 0)
      = ∑ x ∈ A, ∑ y ∈ A, ∑ t ∈ winRange N u,
        (if x ∈ win u t ∧ y ∈ win u t then (1 : ℚ) else 0) := by
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl (fun x _ => Finset.sum_comm)
  rw [hswap]
  have h2 : ∀ x ∈ A, ∀ y ∈ A,
      ∑ t ∈ winRange N u, (if x ∈ win u t ∧ y ∈ win u t then (1 : ℚ) else 0)
        = ((((u : ℤ) - |y - x|).toNat) : ℚ) := by
    intro x hx y hy
    have hx' := Finset.mem_Icc.1 (hA hx)
    have hy' := Finset.mem_Icc.1 (hA hy)
    exact pair_win_indicator N u hx'.1 hx'.2 hy'.1 hy'.2
  rw [Finset.sum_congr rfl (fun x hx => Finset.sum_congr rfl (fun y hy => h2 x hx y hy))]
  have hds := double_sum_split (A := A) (F := fun d : ℤ => ((((u : ℤ) - |d|).toNat) : ℚ))
    (fun d => by simp)
  rw [hds]
  have hpair : ∑ x ∈ A, ∑ y ∈ A, (if x < y then ((((u : ℤ) - |y - x|).toNat) : ℚ) else 0)
      = pairSum A u := by
    unfold pairSum
    refine Finset.sum_congr rfl (fun x _ => Finset.sum_congr rfl (fun y _ => ?_))
    by_cases h : x < y
    · rw [if_pos h, if_pos h]
      rw [abs_of_nonneg (by omega : (0:ℤ) ≤ y - x)]
    · rw [if_neg h, if_neg h]
  rw [hpair, pairSum_eq_lagSum]
  have hF0 : ((((u : ℤ) - |(0 : ℤ)|).toNat) : ℚ) = (u : ℚ) := by simp
  rw [hF0, Pw]
  try ring

/-! ## 4. F3: lag symmetry, Sidon ⟹ `lagCount d ≤ 1`, and `P + Δ = u(u-1)/2` -/

lemma lagCount_symm (A : Finset ℤ) (d : ℤ) : lagCount A (-d) = lagCount A d := by
  rw [lagCount, lagCount]
  refine Finset.card_bij (fun x _ => x - d) ?_ ?_ ?_
  · intro x hx
    simp only [Finset.mem_filter] at hx ⊢
    exact ⟨by simpa [sub_eq_add_neg] using hx.2, by simpa using hx.1⟩
  · intro x _ x' _ h
    omega
  · intro y hy
    refine ⟨y + d, ?_, by ring⟩
    simp only [Finset.mem_filter] at hy ⊢
    exact ⟨by simpa using hy.2, by simpa using hy.1⟩

lemma lagCount_le_one {A : Finset ℤ} (h : SidonSet A) {d : ℤ} (hd : d ≠ 0) :
    lagCount A d ≤ 1 := by
  rw [lagCount, Finset.card_le_one]
  intro x hx x' hx'
  simp only [Finset.mem_filter] at hx hx'
  have hsum : (x + d) + x' = (x' + d) + x := by ring
  rcases h (x + d) hx.2 x' hx'.1 (x' + d) hx'.2 x hx.1 hsum with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · omega
  · exfalso; omega

/-- Gauss: `Σ_{d=1}^{u-1} (u-d) = u(u-1)/2`. -/
lemma gauss (u : ℕ) : ∑ d ∈ lagSet u, ((((u : ℤ) - d : ℤ)) : ℚ) = (u : ℚ) * ((u : ℚ) - 1) / 2 := by
  induction u with
  | zero => simp [lagSet]
  | succ n ih =>
    rcases Nat.eq_zero_or_pos n with hn | hn
    · subst hn; simp [lagSet]
    · have hins : lagSet (n + 1) = insert (n : ℤ) (lagSet n) := by
        ext d
        have e1 : ((((n + 1 : ℕ)) : ℤ) - 1) = (n : ℤ) := by push_cast; ring
        simp only [lagSet, e1, Finset.mem_Icc, Finset.mem_insert]
        constructor
        · rintro ⟨h1, h2⟩
          rcases eq_or_lt_of_le h2 with h | h
          · exact Or.inl h
          · exact Or.inr ⟨h1, by omega⟩
        · rintro (h | ⟨h1, h2⟩)
          · subst h; exact ⟨by omega, by omega⟩
          · exact ⟨h1, by omega⟩
      have hnot : (n : ℤ) ∉ lagSet n := by simp only [lagSet, Finset.mem_Icc]; omega
      rw [hins, Finset.sum_insert hnot]
      have hshift : ∀ d ∈ lagSet n,
          ((((((n + 1 : ℕ)) : ℤ) - d : ℤ)) : ℚ) = ((((n : ℤ) - d : ℤ)) : ℚ) + 1 := by
        intro d _
        push_cast
        try ring
      rw [Finset.sum_congr rfl hshift, Finset.sum_add_distrib, ih]
      have hone : ((((((n + 1 : ℕ)) : ℤ) - (n : ℤ) : ℤ)) : ℚ) = 1 := by push_cast; try ring
      rw [hone, Finset.sum_const, nsmul_eq_mul]
      have hcard : ((lagSet n).card : ℚ) = (n : ℚ) - 1 := by
        rw [lagSet, Int.card_Icc]
        have h2 : ((n : ℤ) - 1 + 1 - 1) = (((n - 1 : ℕ)) : ℤ) := by
          push_cast [Nat.cast_sub (show 1 ≤ n by omega)]; ring
        rw [h2]
        have h3 : (((n - 1 : ℕ)) : ℤ).toNat = n - 1 := by simp
        rw [h3]
        push_cast [Nat.cast_sub (show 1 ≤ n by omega)]
        try ring
      rw [hcard]
      push_cast
      try ring

theorem Pw_add_Delta {A : Finset ℤ} (h : SidonSet A) (u : ℕ) :
    Pw A u + Delta A u = (u : ℚ) * ((u : ℚ) - 1) / 2 := by
  rw [Pw, Delta, ← Finset.sum_add_distrib]
  have hterm : ∀ d ∈ lagSet u,
      ((((u : ℤ) - d : ℤ)) : ℚ) * (lagCount A d : ℚ)
        + ((((u : ℤ) - d : ℤ)) : ℚ) * (1 - (lagCount A d : ℚ)) = ((((u : ℤ) - d : ℤ)) : ℚ) := by
    intro d hd
    have hd0 : d ≠ 0 := by simp only [lagSet, Finset.mem_Icc] at hd; omega
    have hle : lagCount A d ≤ 1 := lagCount_le_one h hd0
    have h01 : lagCount A d = 0 ∨ lagCount A d = 1 := by omega
    rcases h01 with h0 | h1
    · rw [h0]; push_cast; ring
    · rw [h1]; push_cast; ring
  rw [Finset.sum_congr rfl hterm, gauss]

/-! ## 5. F4: the window counts, `V = V_edge + V_int` -/

theorem V_eq {A : Finset ℤ} {N u : ℕ} (hu : 1 ≤ u) (huN : u ≤ N) :
    V A N u = Vedge A N u + Vint A N u := by
  have h := Finset.sum_sdiff (intWin_subset_winRange (N := N) (u := u) hu huN)
    (f := fun t => (((bub A u t : ℕ) : ℚ) - abar A N u) ^ 2)
  rw [V, Vedge, Vint, edgeWin]
  linarith

/-! ## 6. F5: the exact ledger (Theorem A) -/

/-- The ledger identity, in pure algebra: from the two pair identities and `P + Δ = u(u-1)/2`. -/
theorem ledger_algebra {k u N : ℕ} {T Ve Vi D : ℚ}
    (hu : (u : ℚ) ≠ 0) (hT0 : T ≠ 0) (hT : T = (N : ℚ) + u - 1)
    (hV : Ve + Vi = (k : ℚ) * u + 2 * ((u : ℚ) * ((u : ℚ) - 1) / 2 - D)
      - ((k : ℚ) * u) ^ 2 / T) :
    (k : ℚ) ^ 2 - (N : ℚ)
      = (((u : ℚ) - 1) ^ 2 / (u : ℚ) - (N : ℚ) / (u : ℚ) + (k : ℚ) * T / (u : ℚ))
        - T * Ve / (u : ℚ) ^ 2 - 2 * (T * D) / (u : ℚ) ^ 2 - T * Vi / (u : ℚ) ^ 2 := by
  subst hT
  field_simp at hV ⊢
  linarith [hV]

theorem V_eq_sum {A : Finset ℤ} {N u : ℕ} (hN : 1 ≤ N)
    (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) (hu : 1 ≤ u) :
    V A N u
      = (∑ t ∈ winRange N u, (((bub A u t : ℕ) : ℚ)) ^ 2)
        - ((A.card : ℚ) * u) ^ 2 / ((N : ℚ) + u - 1) := by
  have hT : ((N : ℚ) + u - 1) ≠ 0 := by
    have h1 : (1:ℚ) ≤ (u:ℚ) := by exact_mod_cast hu
    have h2 : (1:ℚ) ≤ (N:ℚ) := by exact_mod_cast hN
    have h3 : (0:ℚ) < (N:ℚ) + u - 1 := by linarith
    exact ne_of_gt h3
  have hs := sum_bub (A := A) (N := N) (u := u) hA
  have hcard : ((winRange N u).card : ℚ) = (N : ℚ) + u - 1 := by
    rw [card_winRange N u (by omega)]
    push_cast [Nat.cast_sub (by omega : 1 ≤ N + u)]
    try ring
  rw [V]
  have hexp : ∀ t ∈ winRange N u,
      (((bub A u t : ℕ) : ℚ) - abar A N u) ^ 2
        = ((((bub A u t : ℕ) : ℚ)) ^ 2 - 2 * abar A N u * ((bub A u t : ℕ) : ℚ))
          + (abar A N u) ^ 2 := by
    intro t _; ring
  rw [Finset.sum_congr rfl hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib]
  rw [show ∑ t ∈ winRange N u, 2 * abar A N u * ((bub A u t : ℕ) : ℚ)
        = 2 * abar A N u * ((A.card : ℚ) * (u : ℚ)) by
    rw [← Finset.mul_sum, hs]]
  rw [Finset.sum_const, nsmul_eq_mul, hcard]
  simp only [abar]
  push_cast
  field_simp
  ring

/-- **Theorem A** (exact window ledger). For a Sidon set `A ⊆ {0,…,N-1}` and every window
length `u ∈ [1,N]`, `k² - N = BOUND(u) - EDGE(u) - LAG(u) - INTERIOR(u)`. -/
theorem ledger {A : Finset ℤ} {N u : ℕ} (hN : 1 ≤ N) (hu : 1 ≤ u) (huN : u ≤ N)
    (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) (hsidon : SidonSet A) :
    (A.card : ℚ) ^ 2 - (N : ℚ) = BOUND N u A.card - EDGE A N u - LAG A N u - INTERIOR A N u := by
  have hu0 : (u : ℚ) ≠ 0 := by
    have h1 : (1:ℚ) ≤ (u:ℚ) := by exact_mod_cast hu
    linarith
  have hT0 : ((N : ℚ) + u - 1) ≠ 0 := by
    have h1 : (1:ℚ) ≤ (u:ℚ) := by exact_mod_cast hu
    have h2 : (1:ℚ) ≤ (N:ℚ) := by exact_mod_cast hN
    have h3 : (0:ℚ) < (N:ℚ) + u - 1 := by linarith
    exact ne_of_gt h3
  have h1 := sum_bub (A := A) (N := N) (u := u) hA
  have h2 := sum_bub_sq (A := A) (N := N) (u := u) hA
  have h3 := Pw_add_Delta hsidon u
  have hV := V_eq_sum (A := A) (N := N) (u := u) hN hA hu
  have hVe := V_eq (A := A) (N := N) (u := u) hu huN
  have h3' : Pw A u = (u : ℚ) * ((u : ℚ) - 1) / 2 - Delta A u := by linarith
  have hkey : Vedge A N u + Vint A N u
      = (A.card : ℚ) * u + 2 * ((u : ℚ) * ((u : ℚ) - 1) / 2 - Delta A u)
          - ((A.card : ℚ) * u) ^ 2 / ((N : ℚ) + u - 1) := by
    rw [← hVe, hV, h2, h3']
    try ring
  have hfin := ledger_algebra (k := A.card) (u := u) (N := N) (T := (N : ℚ) + u - 1)
    (Ve := Vedge A N u) (Vi := Vint A N u) (D := Delta A u) hu0 hT0 rfl hkey
  rw [BOUND, EDGE, LAG, INTERIOR]
  linarith [hfin]

/-! ## 7. Non-negativity of the pieces, the slack identity, and the Erdős–Turán corollary -/

lemma V_nonneg (A : Finset ℤ) (N u : ℕ) : 0 ≤ V A N u :=
  Finset.sum_nonneg (fun t _ => sq_nonneg _)

lemma Vedge_nonneg (A : Finset ℤ) (N u : ℕ) : 0 ≤ Vedge A N u :=
  Finset.sum_nonneg (fun t _ => sq_nonneg _)

lemma Vint_nonneg (A : Finset ℤ) (N u : ℕ) : 0 ≤ Vint A N u :=
  Finset.sum_nonneg (fun t _ => sq_nonneg _)

lemma T_nonneg {N u : ℕ} (hu : 1 ≤ u) : (0 : ℚ) ≤ (N : ℚ) + u - 1 := by
  have h1 : (1:ℚ) ≤ (u:ℚ) := by exact_mod_cast hu
  have h2 : (0:ℚ) ≤ (N:ℚ) := Nat.cast_nonneg N
  linarith

lemma EDGE_nonneg {A : Finset ℤ} {N u : ℕ} (hu : 1 ≤ u) : 0 ≤ EDGE A N u := by
  rw [EDGE]
  exact div_nonneg (mul_nonneg (T_nonneg hu) (Vedge_nonneg A N u)) (by positivity)

lemma INTERIOR_nonneg {A : Finset ℤ} {N u : ℕ} (hu : 1 ≤ u) : 0 ≤ INTERIOR A N u := by
  rw [INTERIOR]
  exact div_nonneg (mul_nonneg (T_nonneg hu) (Vint_nonneg A N u)) (by positivity)

lemma Delta_nonneg {A : Finset ℤ} (h : SidonSet A) (u : ℕ) : 0 ≤ Delta A u := by
  rw [Delta]
  refine Finset.sum_nonneg (fun d hd => ?_)
  have hd1 : (1:ℤ) ≤ d := (Finset.mem_Icc.1 hd).1
  have hd2 : d ≤ (u : ℤ) - 1 := (Finset.mem_Icc.1 hd).2
  have hle : lagCount A d ≤ 1 := lagCount_le_one h (by omega)
  have h1 : (0:ℚ) ≤ ((((u : ℤ) - d : ℤ)) : ℚ) := by
    have hz : (0:ℤ) ≤ (u : ℤ) - d := by omega
    exact_mod_cast hz
  have h2 : (0:ℚ) ≤ 1 - (lagCount A d : ℚ) := by
    have hz : (lagCount A d : ℚ) ≤ 1 := by exact_mod_cast hle
    linarith
  exact mul_nonneg h1 h2

lemma LAG_nonneg {A : Finset ℤ} {N u : ℕ} (h : SidonSet A) (hu : 1 ≤ u) : 0 ≤ LAG A N u := by
  rw [LAG]
  refine div_nonneg ?_ (by positivity)
  exact mul_nonneg (by norm_num) (mul_nonneg (T_nonneg hu) (Delta_nonneg h u))

/-- The whole Erdős–Turán slack is exactly `EDGE + LAG + INTERIOR`. -/
theorem ledger_slack {A : Finset ℤ} {N u : ℕ} (hN : 1 ≤ N) (hu : 1 ≤ u) (huN : u ≤ N)
    (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) (hsidon : SidonSet A) :
    BOUND N u A.card - ((A.card : ℚ) ^ 2 - (N : ℚ))
      = EDGE A N u + LAG A N u + INTERIOR A N u := by
  have hled := ledger hN hu huN hA hsidon
  linarith

/-- The Erdős–Turán / Lindström bound `k² ≤ T(k+u-1)/u`, obtained by dropping the three
non-negative pieces of the ledger (Step 6 of BUILD_TRUE_R1.md §2). -/
theorem erdos_turan {A : Finset ℤ} {N u : ℕ} (hN : 1 ≤ N) (hu : 1 ≤ u) (huN : u ≤ N)
    (hA : A ⊆ Finset.Icc 0 ((N : ℤ) - 1)) (hsidon : SidonSet A) :
    (A.card : ℚ) ^ 2 ≤ ((N : ℚ) + u - 1) * ((A.card : ℚ) + u - 1) / (u : ℚ) := by
  have hled := ledger hN hu huN hA hsidon
  have hE := EDGE_nonneg (A := A) (N := N) (u := u) hu
  have hL := LAG_nonneg (A := A) (N := N) (u := u) hsidon hu
  have hI := INTERIOR_nonneg (A := A) (N := N) (u := u) hu
  have hu0 : (u : ℚ) ≠ 0 := by
    have h1 : (1:ℚ) ≤ (u:ℚ) := by exact_mod_cast hu
    linarith
  have hkey : ((N : ℚ) + u - 1) * ((A.card : ℚ) + u - 1) / (u : ℚ)
      = (N : ℚ) + BOUND N u A.card := by
    rw [BOUND]; field_simp; ring
  rw [hkey]
  linarith [hled, hE, hL, hI]

#print axioms sum_bub
#print axioms sum_bub_sq
#print axioms Pw_add_Delta
#print axioms V_eq
#print axioms ledger_algebra
#print axioms V_eq_sum
#print axioms ledger
#print axioms ledger_slack
#print axioms erdos_turan

end Erdos30
