-- SCRIPT: lemma2prime.lean
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Real.Basic
import Mathlib.Data.Finset.Interval
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith

/-!
# Erdős #30 — lane d6 (member m15): the Sidon EDGE floor (Lemma 1 + Lemma 2′).

`A ⊆ [0,N-1]` a finite Sidon set of integers, `k = |A|`, window `u`, `T = N+u-1`,
`abar = ku/T`.  `Vedge` is the total squared displacement of the edge window counts
about `abar`; `EDGE = (T/u²)·Vedge`.

* `wcount_left/right`, `endprofile_left/right` : **Lemma 1**, the edge variance is a
  functional of the two end profiles `C(m) = #{a < m}` alone (exact identity).
* `sidon_offdiag_card`, `cpfx_le_sqrt` : Sidon ⟹ `C(m) ≤ √(2m)+1` (distinct differences).
* `tangent_amgm`, `sum_sqrt_sq_lower` : the AM-GM majorant of `√(2x)` turns the edge
  profile into a polynomial sum, giving `Σ (A-√(2m))² ≥ A⁴/24 - O(A²)`.
* `EDGE_floor` : `EDGE ≥ (T/u²)·((abar-1)⁴/12 - 2(abar-1)²)`.
-/

open Finset

namespace Erdos30

/-!
# Erdős #30, lane d6 (member m15): Lemma 2′ (the Sidon EDGE floor).

Stage A: definitions (window count, prefix count) and Lemma 1 (end-profile formula):
the edge variance is a functional of the two end profiles of the ruler only.
-/




/-- Number of marks of `A` in the integer window `[t, t+u-1]`. -/
def wcount (A : Finset ℤ) (u t : ℤ) : ℕ := (A.filter fun a => t ≤ a ∧ a ≤ t + u - 1).card

/-- Prefix count `C(m) = #{a ∈ A : a < m}`. -/
def cpfx (A : Finset ℤ) (m : ℤ) : ℕ := (A.filter fun a => a < m).card

section
variable {A : Finset ℤ} {N u : ℤ}

/-- A left-edge window (`t < 0`) sees exactly the marks below `t+u`. -/
lemma wcount_left (hA0 : ∀ a ∈ A, 0 ≤ a) {t : ℤ} (ht : 1 - u ≤ t) (ht2 : t ≤ -1) :
    wcount A u t = cpfx A (t + u) := by
  unfold wcount cpfx
  congr 1
  ext a
  simp only [Finset.mem_filter]
  constructor
  · rintro ⟨ha, -, h3⟩
    exact ⟨ha, by omega⟩
  · rintro ⟨ha, h3⟩
    have h0 := hA0 a ha
    exact ⟨ha, by omega, by omega⟩

/-- A right-edge window (`t + u - 1 > N - 1`) sees exactly the marks above `t`. -/
lemma wcount_right (hN : ∀ a ∈ A, a ≤ N - 1) (huN : u ≤ N) {t : ℤ}
    (ht : N - u + 1 ≤ t) (ht2 : t ≤ N - 1) :
    wcount A u t = A.card - cpfx A t := by
  have h1 : A.filter (fun a => t ≤ a ∧ a ≤ t + u - 1) = A.filter (fun a => t ≤ a) := by
    apply Finset.filter_congr
    intro a ha
    have h := hN a ha
    constructor
    · intro h'; exact h'.1
    · intro h'; exact ⟨h', by omega⟩
  have h2 : A.filter (fun a => ¬ (t ≤ a)) = A.filter (fun a => a < t) := by
    apply Finset.filter_congr
    intro a _
    omega
  have h3 : (A.filter (fun a => t ≤ a)).card + (A.filter (fun a => ¬ (t ≤ a))).card = A.card :=
    Finset.card_filter_add_card_filter_not (s := A) (fun a => t ≤ a)
  unfold wcount cpfx
  rw [h1, ← h2]
  omega

/-- **Lemma 1, left end.** The left-edge variance is the prefix-profile variance. -/
lemma endprofile_left (hA0 : ∀ a ∈ A, 0 ≤ a) (hu : 2 ≤ u) (ab : ℝ) :
    (∑ t ∈ Finset.Icc (1 - u) (-1), ((wcount A u t : ℝ) - ab) ^ 2)
      = ∑ m ∈ Finset.Icc 1 (u - 1), ((cpfx A m : ℝ) - ab) ^ 2 := by
  have himg : (Finset.Icc (1 : ℤ) (u - 1)).image (fun m => m - u) = Finset.Icc (1 - u) (-1) := by
    ext x
    simp only [Finset.mem_image, Finset.mem_Icc]
    constructor
    · rintro ⟨m, ⟨h1, h2⟩, rfl⟩
      omega
    · intro hx
      exact ⟨x + u, by omega, by omega⟩
  rw [← himg, Finset.sum_image]
  · apply Finset.sum_congr rfl
    intro m hm
    simp only [Finset.mem_Icc] at hm
    have hw : wcount A u (m - u) = cpfx A m := by
      have h := wcount_left (A := A) (u := u) hA0 (t := m - u) (by omega) (by omega)
      rwa [show m - u + u = m from by omega] at h
    rw [hw]
  · intro x _ y _ hxy
    simp only at hxy
    omega

/-- **Lemma 1, right end.** The right-edge variance is the suffix-profile variance. -/
lemma endprofile_right (hN : ∀ a ∈ A, a ≤ N - 1) (huN : u ≤ N) (ab : ℝ) :
    (∑ t ∈ Finset.Icc (N - u + 1) (N - 1), ((wcount A u t : ℝ) - ab) ^ 2)
      = ∑ m ∈ Finset.Icc (N - u + 1) (N - 1), (((A.card : ℝ) - (cpfx A m : ℝ)) - ab) ^ 2 := by
  apply Finset.sum_congr rfl
  intro t ht
  simp only [Finset.mem_Icc] at ht
  have hc : cpfx A t ≤ A.card := Finset.card_filter_le _ _
  rw [wcount_right (A := A) (N := N) (u := u) hN huN (t := t) (by omega) (by omega),
    Nat.cast_sub hc]

end


section
variable {A : Finset ℤ}

/-- A Sidon set in `ℤ`: all pairwise sums are attained uniquely up to order. -/
def SidonSet (A : Finset ℤ) : Prop :=
  ∀ a ∈ A, ∀ b ∈ A, ∀ c ∈ A, ∀ d ∈ A, a + b = c + d → (a = c ∧ b = d) ∨ (a = d ∧ b = c)

variable {A : Finset ℤ}

/-- **Sidon prefix bound (counting form).** The `C(C-1)` ordered differences of marks
below `m` are distinct (Sidon) and lie in `[-(m-1), m-1]`. -/
lemma sidon_offdiag_card (hS : SidonSet A) (hA0 : ∀ a ∈ A, 0 ≤ a) {m : ℤ} (hm : 1 ≤ m) :
    cpfx A m * cpfx A m - cpfx A m ≤ (2 * m - 1).toNat := by
  set S : Finset ℤ := A.filter (fun a => a < m) with hSdef
  have hSsub : ∀ x ∈ S, x ∈ A := by intro x hx; rw [hSdef, Finset.mem_filter] at hx; exact hx.1
  have hSlt : ∀ x ∈ S, x < m := by intro x hx; rw [hSdef, Finset.mem_filter] at hx; exact hx.2
  have hprodcard : (S ×ˢ S).card = S.card * S.card := Finset.card_product S S
  have hdiagcard : ((S ×ˢ S).filter (fun p : ℤ × ℤ => ¬ p.1 ≠ p.2)).card = S.card := by
    refine Finset.card_bij (fun p (_ : p ∈ (S ×ˢ S).filter (fun p : ℤ × ℤ => ¬ p.1 ≠ p.2)) => p.1) ?_ ?_ ?_
    · intro p hp
      rw [Finset.mem_filter, Finset.mem_product] at hp
      exact hp.1.1
    · intro p hp q hq hpq
      rw [Finset.mem_filter, Finset.mem_product] at hp hq
      have h1 : p.1 = q.1 := hpq
      have h2 : p.1 = p.2 := not_not.mp hp.2
      have h3 : q.1 = q.2 := not_not.mp hq.2
      exact Prod.ext h1 (by rw [← h2, h1, h3])
    · intro b hb
      exact ⟨(b, b), by rw [Finset.mem_filter, Finset.mem_product]; exact ⟨⟨hb, hb⟩, by simp⟩, rfl⟩
  have hoff : ((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)).card = S.card * S.card - S.card := by
    have h := Finset.card_filter_add_card_filter_not (s := S ×ˢ S) (fun p : ℤ × ℤ => p.1 ≠ p.2)
    rw [hprodcard, hdiagcard] at h
    omega
  set φ : ℤ × ℤ → ℤ := fun p => p.2 - p.1 with hφ
  have hinj : Set.InjOn φ ↑((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)) := by
    intro p hp q hq hpq
    simp only [Finset.coe_filter, Set.mem_ofPred_eq, Finset.mem_product] at hp hq
    obtain ⟨⟨hpa, hpm⟩, hpne⟩ := hp
    obtain ⟨⟨hqa, hqm⟩, hqne⟩ := hq
    have hsum : p.1 + q.2 = q.1 + p.2 := by
      have hh := hpq; simp only [hφ] at hh; omega
    rcases hS p.1 (hSsub p.1 hpa) q.2 (hSsub q.2 hqm) q.1 (hSsub q.1 hqa) p.2 (hSsub p.2 hpm) hsum
      with ⟨h1, h2⟩ | ⟨h1, h2⟩
    · exact Prod.ext h1 h2.symm
    · exact absurd h1 hpne
  have hsub : ((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)).image φ ⊆ Finset.Icc (1 - m) (m - 1) := by
    intro x hx
    simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_product] at hx
    obtain ⟨p, ⟨⟨hpa, hpm⟩, _⟩, rfl⟩ := hx
    have h1 := hA0 p.1 (hSsub p.1 hpa)
    have h2 := hA0 p.2 (hSsub p.2 hpm)
    have h3 := hSlt p.1 hpa
    have h4 := hSlt p.2 hpm
    simp only [hφ, Finset.mem_Icc]
    omega
  have hcard : ((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)).card
      = (((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)).image φ).card := by
    rw [Finset.card_image_of_injOn hinj]
  have hle : (((S ×ˢ S).filter (fun p : ℤ × ℤ => p.1 ≠ p.2)).image φ).card
      ≤ (Finset.Icc (1 - m) (m - 1)).card := Finset.card_le_card hsub
  have hIcc : (Finset.Icc (1 - m) (m - 1)).card = (2 * m - 1).toNat := by
    rw [Int.card_Icc]
    congr 1
    ring
  have hmain : S.card * S.card - S.card ≤ (2 * m - 1).toNat := by
    rw [← hoff, hcard]
    rw [hIcc] at hle
    exact hle
  have hcs : S.card = cpfx A m := rfl
  rw [hcs] at hmain
  exact hmain

/-- The same bound over `ℝ`. -/
lemma sidon_prefix_real (hS : SidonSet A) (hA0 : ∀ a ∈ A, 0 ≤ a) {m : ℤ} (hm : 1 ≤ m) :
    (cpfx A m : ℝ) * ((cpfx A m : ℝ) - 1) ≤ 2 * (m : ℝ) - 1 := by
  have h := sidon_offdiag_card hS hA0 hm
  have hnn : (0:ℤ) ≤ 2 * m - 1 := by omega
  have hZ : ((2 * m - 1).toNat : ℤ) = 2 * m - 1 := Int.toNat_of_nonneg hnn
  have h2 : ((2 * m - 1).toNat : ℝ) = 2 * (m : ℝ) - 1 := by exact_mod_cast hZ
  have h3 : ((cpfx A m * cpfx A m - cpfx A m : ℕ) : ℝ) ≤ 2 * (m : ℝ) - 1 := by
    rw [← h2]
    exact_mod_cast h
  have hcast : ((cpfx A m * cpfx A m - cpfx A m : ℕ) : ℝ)
      = (cpfx A m : ℝ) * (cpfx A m : ℝ) - (cpfx A m : ℝ) := by
    rcases Nat.eq_zero_or_pos (cpfx A m) with h0 | h0
    · rw [h0]; simp
    · rw [Nat.cast_sub (Nat.le_mul_self _), Nat.cast_mul]
  rw [hcast] at h3
  nlinarith [h3]

/-- **Sidon prefix bound (√ form).** `C(m) ≤ √(2m) + 1`. -/
lemma cpfx_le_sqrt (hS : SidonSet A) (hA0 : ∀ a ∈ A, 0 ≤ a) {m : ℤ} (hm : 1 ≤ m) :
    (cpfx A m : ℝ) ≤ Real.sqrt (2 * (m : ℝ)) + 1 := by
  have h := sidon_prefix_real hS hA0 hm
  have hs0 : 0 ≤ Real.sqrt (2 * (m : ℝ)) := Real.sqrt_nonneg _
  have hsq : Real.sqrt (2 * (m : ℝ)) ^ 2 = 2 * (m : ℝ) := Real.sq_sqrt (by positivity)
  by_contra hcon
  rw [not_le] at hcon
  have hpos : 0 < (cpfx A m : ℝ) - 1 - Real.sqrt (2 * (m : ℝ)) := by linarith
  have hpos2 : 0 < (cpfx A m : ℝ) - 1 + Real.sqrt (2 * (m : ℝ)) := by linarith
  have hstep : 0 < ((cpfx A m : ℝ) - 1 - Real.sqrt (2 * (m : ℝ)))
      * ((cpfx A m : ℝ) - 1 + Real.sqrt (2 * (m : ℝ))) := mul_pos hpos hpos2
  nlinarith [hstep, hsq, h]


/-- **Per-term domination.** For `m ≥ 1` with `2m ≤ (ab-1)²`, the prefix deviation
dominates the deviation of the AM-GM polynomial. -/
lemma term_ge_sqrt (hS : SidonSet A) (hA0 : ∀ a ∈ A, 0 ≤ a) {m : ℤ} (hm : 1 ≤ m) {ab : ℝ}
    (hab : 1 ≤ ab) (h2m : 2 * (m : ℝ) ≤ (ab - 1) ^ 2) :
    (ab - 1 - Real.sqrt (2 * (m : ℝ))) ^ 2 ≤ ((cpfx A m : ℝ) - ab) ^ 2 := by
  have hc := cpfx_le_sqrt hS hA0 hm
  have hs : Real.sqrt (2 * (m : ℝ)) ≤ ab - 1 := by
    rw [Real.sqrt_le_left (by linarith)]
    linarith
  have hc' : (cpfx A m : ℝ) ≤ ab := by linarith
  have h0 : 0 ≤ ab - 1 - Real.sqrt (2 * (m : ℝ)) := by linarith
  have h1 : ab - 1 - Real.sqrt (2 * (m : ℝ)) ≤ ab - (cpfx A m : ℝ) := by linarith
  calc (ab - 1 - Real.sqrt (2 * (m : ℝ))) ^ 2
      ≤ (ab - (cpfx A m : ℝ)) ^ 2 := pow_le_pow_left₀ h0 h1 2
    _ = ((cpfx A m : ℝ) - ab) ^ 2 := by ring

/-- **AM-GM tangent majorant.** On `2x ≤ A²`, `√(2x) ≤ (x + A²/2)/A`, hence
`(A - √(2x))² ≥ ((A²/2 - x)/A)²`. -/
lemma tangent_amgm (A x : ℝ) (hA : 0 < A) (hx0 : 0 ≤ x) (hx : 2 * x ≤ A ^ 2) :
    ((A ^ 2 / 2 - x) / A) ^ 2 ≤ (A - Real.sqrt (2 * x)) ^ 2 := by
  have hs : Real.sqrt (2 * x) ≤ (x + A ^ 2 / 2) / A := by
    rw [Real.sqrt_le_iff]
    constructor
    · positivity
    · rw [div_pow, le_div_iff₀ (by positivity)]
      nlinarith [sq_nonneg (x - A ^ 2 / 2)]
  have hle : (x + A ^ 2 / 2) / A ≤ A := by
    rw [div_le_iff₀ hA]
    linarith
  have h0 : 0 ≤ A - (x + A ^ 2 / 2) / A := by linarith
  have h1 : A - (x + A ^ 2 / 2) / A ≤ A - Real.sqrt (2 * x) := by linarith
  have h2 : (A - (x + A ^ 2 / 2) / A) ^ 2 ≤ (A - Real.sqrt (2 * x)) ^ 2 :=
    pow_le_pow_left₀ h0 h1 2
  have heq : A - (x + A ^ 2 / 2) / A = (A ^ 2 / 2 - x) / A := by
    field_simp
    ring
  rwa [heq] at h2

/-- Sum of the first `M` squares. -/
lemma sum_range_sq_real (M : ℕ) :
    ∑ j ∈ Finset.range M, ((j : ℝ)) ^ 2 = ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / 6 := by
  induction M with
  | zero => simp
  | succ n ih => rw [Finset.sum_range_succ, ih]; push_cast; ring

/-- The same sum with a descending index. -/
lemma sum_range_desc_sq_real (M : ℕ) :
    ∑ j ∈ Finset.range M, ((M : ℝ) - ((j : ℝ) + 1)) ^ 2
      = ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / 6 := by
  rw [← sum_range_sq_real M]
  rw [← Finset.sum_range_reflect (fun j : ℕ => ((j : ℝ)) ^ 2) M]
  apply Finset.sum_congr rfl
  intro j hj
  rw [Finset.mem_range] at hj
  have h1 : j ≤ M - 1 := by omega
  have h2 : ((M - 1 - j : ℕ) : ℝ) = (M : ℝ) - 1 - (j : ℝ) := by
    rw [Nat.cast_sub h1, Nat.cast_sub (show 1 ≤ M by omega)]
    push_cast
    ring
  rw [h2]
  ring

/-- **Polynomial edge-profile bound.** For `A > 0`, `2M ≤ A²`:
`Σ_{m=1}^{M}(A - √(2m))² ≥ (M-1)M(2M-1)/(6A²)`. -/
lemma sum_sqrt_sq_lower (A : ℝ) (hA : 0 < A) (M : ℕ) (hM2 : 2 * (M : ℝ) ≤ A ^ 2) :
    ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * A ^ 2)
      ≤ ∑ j ∈ Finset.range M, (A - Real.sqrt (2 * ((j : ℝ) + 1))) ^ 2 := by
  have hpt : ∀ j ∈ Finset.range M,
      ((A ^ 2 / 2 - ((j : ℝ) + 1)) / A) ^ 2
        ≤ (A - Real.sqrt (2 * ((j : ℝ) + 1))) ^ 2 := by
    intro j hj
    rw [Finset.mem_range] at hj
    refine tangent_amgm A _ hA (by positivity) ?_
    have hjM : (j : ℝ) + 1 ≤ (M : ℝ) := by
      have := Nat.succ_le_of_lt hj
      push_cast
      exact_mod_cast this
    linarith
  have hstep1 : ∑ j ∈ Finset.range M, (((M : ℝ) - ((j : ℝ) + 1)) / A) ^ 2
      ≤ ∑ j ∈ Finset.range M, ((A ^ 2 / 2 - ((j : ℝ) + 1)) / A) ^ 2 := by
    apply Finset.sum_le_sum
    intro j hj
    rw [Finset.mem_range] at hj
    have hjM : (j : ℝ) + 1 ≤ (M : ℝ) := by
      have := Nat.succ_le_of_lt hj
      push_cast
      exact_mod_cast this
    have hj1 : 0 ≤ (M : ℝ) - ((j : ℝ) + 1) := by linarith
    have hle : (M : ℝ) - ((j : ℝ) + 1) ≤ A ^ 2 / 2 - ((j : ℝ) + 1) := by nlinarith
    have h2 := pow_le_pow_left₀ hj1 hle 2
    have hA2 : (0:ℝ) < A ^ 2 := by positivity
    have h3 := div_le_div_of_nonneg_right h2 (le_of_lt hA2)
    simpa [div_pow] using h3
  have hval : ∑ j ∈ Finset.range M, (((M : ℝ) - ((j : ℝ) + 1)) / A) ^ 2
      = ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * A ^ 2) := by
    have hsplit : ∀ j, (((M : ℝ) - ((j : ℝ) + 1)) / A) ^ 2
        = (((M : ℝ) - ((j : ℝ) + 1)) ^ 2) * (1 / A ^ 2) := by
      intro j
      rw [div_pow]
      ring
    simp only [hsplit]
    rw [← Finset.sum_mul, sum_range_desc_sq_real M]
    ring
  rw [← hval]
  exact le_trans hstep1 (Finset.sum_le_sum hpt)

/-- Total squared displacement of the edge window counts about `abar`. -/
noncomputable def Vedge (A : Finset ℤ) (N u : ℤ) (ab : ℝ) : ℝ :=
  (∑ t ∈ Finset.Icc (1 - u) (-1), ((wcount A u t : ℝ) - ab) ^ 2)
    + ∑ t ∈ Finset.Icc (N - u + 1) (N - 1), ((wcount A u t : ℝ) - ab) ^ 2

/-- `EDGE = (T/u²)·Vedge`, `T = N+u-1`. -/
noncomputable def EDGE (A : Finset ℤ) (N u : ℤ) (ab : ℝ) : ℝ :=
  (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2) * Vedge A N u ab

/-- Reindex a `ℤ`-interval sum as a `ℕ`-range sum. -/
lemma sum_Icc_int_eq_sum_range {M : ℕ} (f : ℤ → ℝ) :
    ∑ m ∈ Finset.Icc (1 : ℤ) (M : ℤ), f m = ∑ j ∈ Finset.range M, f ((j : ℤ) + 1) := by
  have himg : (Finset.range M).image (fun j : ℕ => ((j : ℤ) + 1)) = Finset.Icc (1 : ℤ) (M : ℤ) := by
    ext x
    simp only [Finset.mem_image, Finset.mem_range, Finset.mem_Icc]
    constructor
    · rintro ⟨j, hj, rfl⟩
      omega
    · rintro ⟨h1, h2⟩
      have hx : ((x - 1).toNat : ℤ) = x - 1 := Int.toNat_of_nonneg (by omega)
      exact ⟨(x - 1).toNat, by omega, by omega⟩
  have hinj : Set.InjOn (fun j : ℕ => ((j : ℤ) + 1)) ↑(Finset.range M) := by
    intro x _ y _ hxy
    simp only at hxy
    omega
  rw [← himg, Finset.sum_image (f := f) hinj]

/-- **Lemma 2′ (Sidon EDGE floor), exact finite form.**
For a Sidon set `A ⊆ [0,N-1]`, window `2 ≤ u ≤ N`, `T = N+u-1`, `abar = ku/T`, and any
cut `M` with `2M ≤ (abar-1)²`, `(abar-1)²/2 - 1 ≤ M`, `M ≤ u-1` and `(abar-1)² ≥ 4`:

  `EDGE ≥ (T/u²)·((abar-1)⁴/12 - 2(abar-1)²)`.

(The published constant `1/6` is the sharp value of the Riemann-sum route; the AM-GM
majorant used here costs exactly a factor 2.  See `README`/prose for the comparison.) -/
theorem EDGE_floor (hA0 : ∀ a ∈ A, 0 ≤ a) (hN : ∀ a ∈ A, a ≤ N - 1) (hS : SidonSet A)
    (hu : 2 ≤ u) (huN : u ≤ N) {ab : ℝ} (hab : 1 ≤ ab) (M : ℕ)
    (hM2 : 2 * (M : ℝ) ≤ (ab - 1) ^ 2) (hMlow : (ab - 1) ^ 2 / 2 - 1 ≤ (M : ℝ))
    (hMu : (M : ℤ) ≤ u - 1) (hab4 : 4 ≤ (ab - 1) ^ 2) :
    (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2) * ((ab - 1) ^ 4 / 24 - 2 * (ab - 1) ^ 2)
      ≤ EDGE A N u ab := by
  have hApos : 0 < ab - 1 := by nlinarith
  have h1L := endprofile_left (A := A) (u := u) hA0 hu ab
  have h1R := endprofile_right (A := A) (N := N) (u := u) hN huN ab
  have hsub : Finset.Icc (1 : ℤ) (M : ℤ) ⊆ Finset.Icc (1 : ℤ) (u - 1) := by
    intro x hx
    simp only [Finset.mem_Icc] at hx ⊢
    omega
  have hnn : ∀ m ∈ Finset.Icc (1 : ℤ) (u - 1), m ∉ Finset.Icc (1 : ℤ) (M : ℤ)
      → 0 ≤ ((cpfx A m : ℝ) - ab) ^ 2 := by
    intro m _ _
    positivity
  have hmono := Finset.sum_le_sum_of_subset_of_nonneg hsub hnn
  have hterm : ∑ m ∈ Finset.Icc (1 : ℤ) (M : ℤ), (ab - 1 - Real.sqrt (2 * (m : ℝ))) ^ 2
      ≤ ∑ m ∈ Finset.Icc (1 : ℤ) (M : ℤ), ((cpfx A m : ℝ) - ab) ^ 2 := by
    apply Finset.sum_le_sum
    intro m hm
    simp only [Finset.mem_Icc] at hm
    have hmM : (m : ℝ) ≤ (M : ℝ) := by exact_mod_cast hm.2
    exact term_ge_sqrt hS hA0 (by omega) hab (by linarith)
  have hsum := sum_sqrt_sq_lower (ab - 1) hApos M hM2
  have hconv : ∑ m ∈ Finset.Icc (1 : ℤ) (M : ℤ), (ab - 1 - Real.sqrt (2 * (m : ℝ))) ^ 2
      = ∑ j ∈ Finset.range M, (ab - 1 - Real.sqrt (2 * ((j : ℝ) + 1))) ^ 2 := by
    rw [sum_Icc_int_eq_sum_range]
    exact Finset.sum_congr rfl (fun j _ => by push_cast; ring_nf)
  have hV : ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * (ab - 1) ^ 2)
      ≤ Vedge A N u ab := by
    rw [Vedge, h1L, h1R]
    have hsum_nn : (0:ℝ) ≤ ∑ m ∈ Finset.Icc (N - u + 1) (N - 1),
        (((A.card : ℝ) - (cpfx A m : ℝ)) - ab) ^ 2 :=
      Finset.sum_nonneg (fun i _ => sq_nonneg _)
    have h4 : ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * (ab - 1) ^ 2)
        ≤ ∑ m ∈ Finset.Icc (1 : ℤ) (u - 1), ((cpfx A m : ℝ) - ab) ^ 2 := by
      have hsum' := hsum
      rw [← hconv] at hsum'
      exact le_trans (le_trans hsum' hterm) hmono
    exact le_trans h4 (le_add_of_nonneg_right hsum_nn)
  have harith : (ab - 1) ^ 4 / 24 - 2 * (ab - 1) ^ 2
      ≤ ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * (ab - 1) ^ 2) := by
    set v := ab - 1 with hv
    have hv0 : 0 < v := hApos
    have hv4 : 4 ≤ v ^ 2 := hab4
    have hMm : (1:ℝ) ≤ (M : ℝ) := by nlinarith
    have hkey : v ^ 6 / 4 - 12 * v ^ 4 ≤ ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) := by
      have h1 : 2 * ((M : ℝ) - 1) ^ 3 ≤ ((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) := by
        nlinarith
      have h2 : (v ^ 2 / 2 - 2) ^ 3 ≤ ((M : ℝ) - 1) ^ 3 := by
        apply pow_le_pow_left₀
        · nlinarith [sq_nonneg v]
        · nlinarith
      nlinarith [h1, h2]
    rw [le_div_iff₀ (by positivity)]
    nlinarith [hkey]
  have hTpos : (0:ℝ) < (((N + u - 1 : ℤ)) : ℝ) := by
    have : (0:ℤ) < N + u - 1 := by omega
    exact_mod_cast this
  have hTnn : (0:ℝ) ≤ (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2) := by positivity
  calc (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2) * ((ab - 1) ^ 4 / 24 - 2 * (ab - 1) ^ 2)
      ≤ (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2)
          * (((M : ℝ) - 1) * (M : ℝ) * (2 * (M : ℝ) - 1) / (6 * (ab - 1) ^ 2)) := by
        apply mul_le_mul_of_nonneg_left harith hTnn
    _ ≤ (((N + u - 1 : ℤ)) : ℝ) / ((u : ℝ) ^ 2) * Vedge A N u ab := by
        apply mul_le_mul_of_nonneg_left hV hTnn
    _ = EDGE A N u ab := rfl


end

#print axioms EDGE_floor

end Erdos30
