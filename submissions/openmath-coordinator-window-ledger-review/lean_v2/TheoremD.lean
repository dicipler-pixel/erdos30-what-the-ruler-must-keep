-- SCRIPT: TheoremD.lean
/-
  Theorem D of the Erdős-30 campaign, BUILD_TRUE_R1.md §3.4: *window moments are labels at
  separations*, formalised in Lean 4.

  Lane d10, swarm smx5pk3zn, member m9.  Prose statement (exact hypotheses, proof, sourcing,
  independent numerical verification): `TheoremD_prose.md`, same directory.

  MAIN STATEMENT (`window_moment`).  For `A : Finset ℤ` finite non-empty, `u ≥ 1`, `r ≥ 2`, with
  `win A u t = A ∩ [t, t+u−1]`, `act A u t = #(win A u t)`, and the window set
  `starts A u hA = [min A − (u−1), max A] ∩ ℤ`:

      ∑ t ∈ starts, (act A u t).choose r
        = ∑ p ∈ (A ×ˢ A).filter (fun p => p.1 < p.2),
            (u − (p.2 − p.1))⁺ · (#(A ∩ (p.1, p.2))).choose (r − 2)

  where `z⁺ = z.toNat`, so a term with `p.2 − p.1 ≥ u` is automatically `0`.  No Sidon
  hypothesis is used: the identity is a double count and holds for every finite set of integers.
  The `r = 2` case (`window_second_moment`) is the pair identity `P(u)` of Theorem A, and
  `sum_act` is the `r = 1` case `∑ a_t = k·u`.

  Proof shape, as in prose:
    (1) ∑_t C(a_t,r) = ∑_S #(windows containing S)   [count the pairs (t,S), swap the sums]
    (2) #(windows containing S) = (u − (max S − min S))⁺   [the window starts form an Icc]
    (3) #(S ⊆ A, |S| = r, min S = i, max S = j) = C(#(A ∩ (i,j)), r−2)   [S ↦ S \ {i,j}]
-/
import Mathlib.Data.Int.Interval
import Mathlib.Data.Finset.Card
import Mathlib.Data.Finset.Filter
import Mathlib.Data.Finset.Basic
import Mathlib.Data.Finset.Max
import Mathlib.Data.Finset.Powerset
import Mathlib.Data.Finset.Prod
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Group.Finset.Sigma
import Mathlib.Order.Interval.Finset.Defs
import Lean.Elab.Tactic.Omega

open Finset
open scoped BigOperators

set_option maxHeartbeats 1000000
set_option maxRecDepth 1000000
set_option linter.unusedVariables false

namespace Erdos30

/-! ### Junk-valued endpoints and the window-start weight -/

/-- The endpoints of a finite set of integers; junk value `(0,0)` for the empty set. -/
noncomputable def ends (S : Finset ℤ) : ℤ × ℤ :=
  if h : S.Nonempty then (S.min' h, S.max' h) else (0, 0)

/-- `(u − (max S − min S))⁺`, the number of windows of length `u` containing `S`; `0` if `S = ∅`. -/
noncomputable def spanWeight (u : ℕ) (S : Finset ℤ) : ℕ :=
  if h : S.Nonempty then ((u : ℤ) - (S.max' h - S.min' h)).toNat else 0

lemma ends_of_nonempty {S : Finset ℤ} (h : S.Nonempty) : ends S = (S.min' h, S.max' h) := by
  unfold ends
  exact dif_pos h

lemma spanWeight_of_nonempty {u : ℕ} {S : Finset ℤ} (h : S.Nonempty) :
    spanWeight u S = ((u : ℤ) - (S.max' h - S.min' h)).toNat := by
  unfold spanWeight
  exact dif_pos h

/-- On a nonempty set the span weight is the weight of its endpoint pair. -/
lemma spanWeight_eq_ends {u : ℕ} {S : Finset ℤ} (h : S.Nonempty) :
    spanWeight u S = ((u : ℤ) - ((ends S).2 - (ends S).1)).toNat := by
  rw [spanWeight_of_nonempty h, ends_of_nonempty h]

/-! ### Windows -/

variable (A : Finset ℤ) (u : ℕ)

/-- The window of length `u` starting at `t`: `A ∩ [t, t+u−1]`. -/
def win (t : ℤ) : Finset ℤ := A.filter (fun x => t ≤ x ∧ x ≤ t + (u : ℤ) - 1)

/-- The window count `a_t = #(A ∩ [t, t+u−1])`. -/
def act (t : ℤ) : ℕ := (win A u t).card

/-- The window set: a superset of all `t` with `A ∩ [t, t+u−1] ≠ ∅`, i.e.
`[min A − (u−1), max A] ∩ ℤ`.  Every window meeting `A` has its start here, and the
interval may also contain starts whose window is empty (e.g. `A = {0,100}`, `u = 1`,
`t = 50`); an empty window contributes `0` to the sums below, so the identities are
unaffected.  Correction record: the earlier docstring called this interval *exactly*
the set of window starts meeting `A`, which is false without a gap hypothesis
(statement-audit finding, swarm `smxde2yq7` m4). -/
def starts (hA : A.Nonempty) : Finset ℤ :=
  Finset.Icc (A.min' hA - ((u : ℤ) - 1)) (A.max' hA)

lemma mem_win {t x : ℤ} : x ∈ win A u t ↔ x ∈ A ∧ t ≤ x ∧ x ≤ t + (u : ℤ) - 1 := by
  simp [win]

lemma win_subset (t : ℤ) : win A u t ⊆ A := fun x hx => ((mem_win A u).mp hx).1

/-- A set is contained in a window iff it lies between the window's ends. -/
lemma subset_win_iff {S : Finset ℤ} (hSA : S ⊆ A) (hS : S.Nonempty) (t : ℤ) :
    S ⊆ win A u t ↔ t ≤ S.min' hS ∧ S.max' hS ≤ t + (u : ℤ) - 1 := by
  constructor
  · intro h
    exact ⟨((mem_win A u).mp (h (Finset.min'_mem S hS))).2.1,
      ((mem_win A u).mp (h (Finset.max'_mem S hS))).2.2⟩
  · rintro ⟨h1, h2⟩ x hx
    exact (mem_win A u).mpr ⟨hSA hx, le_trans h1 (Finset.min'_le S x hx),
      le_trans (Finset.le_max' S x hx) h2⟩

/-- The window starts hosting a nonempty `S ⊆ A` form an interval. -/
lemma filter_starts_eq {S : Finset ℤ} (hA : A.Nonempty) (hSA : S ⊆ A) (hS : S.Nonempty) :
    (starts A u hA).filter (fun t => S ⊆ win A u t)
      = Finset.Icc (S.max' hS - ((u : ℤ) - 1)) (S.min' hS) := by
  have hmin : A.min' hA ≤ S.min' hS := Finset.min'_le A _ (hSA (Finset.min'_mem S hS))
  have hmax : S.max' hS ≤ A.max' hA := Finset.le_max' A _ (hSA (Finset.max'_mem S hS))
  have hmm : S.min' hS ≤ S.max' hS := Finset.min'_le S _ (Finset.max'_mem S hS)
  ext t
  simp only [starts, Finset.mem_filter, Finset.mem_Icc, subset_win_iff A u hSA hS t]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3, h4⟩
    exact ⟨by omega, h3⟩
  · rintro ⟨h1, h2⟩
    exact ⟨⟨by omega, by omega⟩, h2, by omega⟩

/-- How many windows of length `u` contain a nonempty `S ⊆ A`: `(u − (max S − min S))⁺`. -/
lemma card_filter_starts {S : Finset ℤ} (hA : A.Nonempty) (hSA : S ⊆ A) (hS : S.Nonempty) :
    ((starts A u hA).filter (fun t => S ⊆ win A u t)).card = spanWeight u S := by
  rw [filter_starts_eq A u hA hSA hS, Int.card_Icc, spanWeight_of_nonempty hS]
  have h : S.min' hS + 1 - (S.max' hS - ((u : ℤ) - 1)) = (u : ℤ) - (S.max' hS - S.min' hS) := by
    omega
  rw [h]

/-- The `r`-subsets of a window are exactly the `r`-subsets of `A` sitting inside it. -/
lemma powersetCard_win_eq (t : ℤ) (r : ℕ) :
    (A.powersetCard r).filter (fun S => S ⊆ win A u t) = (win A u t).powersetCard r := by
  ext S
  simp only [Finset.mem_filter, Finset.mem_powersetCard]
  constructor
  · rintro ⟨⟨h1, h2⟩, h3⟩
    exact ⟨h3, h2⟩
  · rintro ⟨h1, h2⟩
    exact ⟨⟨fun x hx => win_subset A u t (h1 hx), h2⟩, h1⟩

/-- **Steps 1 + 2 of the proof.** The moment sum is the sum over `r`-subsets of `A` of the number
of windows containing that subset (double count of the pairs `(t, S)`). -/
lemma sum_choose_eq_sum_windows (hA : A.Nonempty) (r : ℕ) :
    ∑ t ∈ starts A u hA, (act A u t).choose r
      = ∑ S ∈ A.powersetCard r, ((starts A u hA).filter (fun t => S ⊆ win A u t)).card := by
  have hterm : ∀ t ∈ starts A u hA,
      (act A u t).choose r = ∑ S ∈ A.powersetCard r, (if S ⊆ win A u t then 1 else 0) := by
    intro t _
    have h1 : ((win A u t).card).choose r = ((win A u t).powersetCard r).card :=
      (Finset.card_powersetCard r (win A u t)).symm
    rw [show act A u t = (win A u t).card from rfl, h1, ← powersetCard_win_eq A u t r,
      Finset.card_eq_sum_ones, Finset.sum_filter]
  calc ∑ t ∈ starts A u hA, (act A u t).choose r
      = ∑ t ∈ starts A u hA, ∑ S ∈ A.powersetCard r, (if S ⊆ win A u t then 1 else 0) :=
        Finset.sum_congr rfl hterm
    _ = ∑ S ∈ A.powersetCard r, ∑ t ∈ starts A u hA, (if S ⊆ win A u t then 1 else 0) :=
        Finset.sum_comm
    _ = ∑ S ∈ A.powersetCard r, ((starts A u hA).filter (fun t => S ⊆ win A u t)).card := by
        refine Finset.sum_congr rfl ?_
        intro S _
        rw [Finset.card_eq_sum_ones, Finset.sum_filter]

/-! ### Step 3: subsets with prescribed smallest and largest element -/

/-- An `r`-element subset of `A` with smallest element `i` and largest element `j` exists only
when `i < j`; the number of them is `C(#(A ∩ (i,j)), r−2)`, by `S ↦ S \ {i,j}`. -/
lemma card_ends_fibre {r : ℕ} (hr : 2 ≤ r) {i j : ℤ} (hi : i ∈ A) (hj : j ∈ A) (hij : i < j) :
    ((A.powersetCard r).filter (fun S => ends S = (i, j))).card
      = ((A.filter (fun x => i < x ∧ x < j)).card).choose (r - 2) := by
  set B : Finset ℤ := A.filter (fun x => i < x ∧ x < j) with hB
  -- the forward map `S ↦ S \ {i,j}`
  have hmap : ∀ S ∈ (A.powersetCard r).filter (fun S => ends S = (i, j)),
      S \ {i, j} ∈ B.powersetCard (r - 2) := by
    intro S hS
    simp only [Finset.mem_filter, Finset.mem_powersetCard] at hS
    obtain ⟨⟨hSA, hcard⟩, hends⟩ := hS
    have hne : S.Nonempty := Finset.card_pos.mp (by omega)
    rw [ends_of_nonempty hne] at hends
    simp only [Prod.mk.injEq] at hends
    obtain ⟨hmin, hmax⟩ := hends
    have hiS : i ∈ S := by rw [← hmin]; exact Finset.min'_mem S hne
    have hjS : j ∈ S := by rw [← hmax]; exact Finset.max'_mem S hne
    rw [Finset.mem_powersetCard]
    refine ⟨?_, ?_⟩
    · intro x hx
      rw [Finset.mem_sdiff] at hx
      obtain ⟨hxS, hxnot⟩ := hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hxnot
      push_neg at hxnot
      obtain ⟨hxi, hxj⟩ := hxnot
      have hle1 : S.min' hne ≤ x := Finset.min'_le S x hxS
      have hle2 : x ≤ S.max' hne := Finset.le_max' S x hxS
      exact Finset.mem_filter.mpr ⟨hSA hxS, by omega, by omega⟩
    · have hpair : ({i, j} : Finset ℤ) ∩ S = {i, j} := by
        apply Finset.inter_eq_left.mpr
        intro x hx
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx ⊢
        rcases hx with rfl | rfl
        · exact hiS
        · exact hjS
      have hcard2 : ({i, j} : Finset ℤ).card = 2 := by
        rw [Finset.card_insert_of_notMem (by simp [hij.ne]), Finset.card_singleton]
      rw [Finset.card_sdiff, hpair, hcard2, hcard]
  -- injectivity: `S` is recovered from `S \ {i,j}` together with `i` and `j`
  have hrec : ∀ S : Finset ℤ, S ∈ (A.powersetCard r).filter (fun S => ends S = (i, j)) →
      insert i (insert j (S \ {i, j})) = S := by
    intro S hS
    simp only [Finset.mem_filter, Finset.mem_powersetCard] at hS
    obtain ⟨⟨hSA, hcard⟩, hends⟩ := hS
    have hne : S.Nonempty := Finset.card_pos.mp (by omega)
    rw [ends_of_nonempty hne] at hends
    simp only [Prod.mk.injEq] at hends
    obtain ⟨hmin, hmax⟩ := hends
    rw [← hmin, ← hmax]
    ext x
    constructor
    · intro hx
      simp only [Finset.mem_insert, Finset.mem_sdiff, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl | ⟨hx, _⟩
      · exact Finset.min'_mem S hne
      · exact Finset.max'_mem S hne
      · exact hx
    · intro hx
      simp only [Finset.mem_insert, Finset.mem_sdiff, Finset.mem_singleton]
      by_cases h1 : x = S.min' hne
      · exact Or.inl h1
      by_cases h2 : x = S.max' hne
      · exact Or.inr (Or.inl h2)
      · exact Or.inr (Or.inr ⟨hx, by simp [h1, h2]⟩)
  have hinj : ∀ S₁ ∈ (A.powersetCard r).filter (fun S => ends S = (i, j)),
      ∀ S₂ ∈ (A.powersetCard r).filter (fun S => ends S = (i, j)),
      S₁ \ {i, j} = S₂ \ {i, j} → S₁ = S₂ := by
    intro S₁ hS1 S₂ hS2 heq
    rw [← hrec S₁ hS1, ← hrec S₂ hS2, heq]
  -- surjectivity: `T ↦ insert i (insert j T)`
  have hsurj : ∀ T ∈ B.powersetCard (r - 2), ∃ S, ∃ (_ : S ∈ (A.powersetCard r).filter
      (fun S => ends S = (i, j))), S \ {i, j} = T := by
    intro T hT
    rw [Finset.mem_powersetCard] at hT
    obtain ⟨hTB, hTcard⟩ := hT
    have hxB : ∀ x ∈ T, x ∈ A ∧ i < x ∧ x < j := by
      intro x hx
      have h1 : x ∈ B := hTB hx
      rw [hB] at h1
      exact Finset.mem_filter.mp h1
    have hTsub : ∀ x ∈ T, i < x ∧ x < j := fun x hx => (hxB x hx).2
    have hiT : i ∉ T := fun h => absurd (hTsub i h).1 (lt_irrefl i)
    have hjT : j ∉ T := fun h => absurd (hTsub j h).2 (lt_irrefl j)
    refine ⟨insert i (insert j T), ?_, ?_⟩
    · simp only [Finset.mem_filter, Finset.mem_powersetCard]
      have hinsA : insert i (insert j T) ⊆ A := by
        intro x hx
        simp only [Finset.mem_insert, Finset.mem_singleton] at hx
        rcases hx with rfl | rfl | hx
        · exact hi
        · exact hj
        · exact (hxB x hx).1
      have hiins : i ∉ insert j T := by simp [hiT, hij.ne]
      have hcardS : (insert i (insert j T)).card = r := by
        rw [Finset.card_insert_of_notMem hiins, Finset.card_insert_of_notMem hjT, hTcard]
        omega
      refine ⟨⟨hinsA, hcardS⟩, ?_⟩
      have hSne : (insert i (insert j T)).Nonempty := ⟨i, Finset.mem_insert_self i (insert j T)⟩
      rw [ends_of_nonempty hSne]
      have hmin : (insert i (insert j T)).min' hSne = i := by
        apply le_antisymm
        · exact Finset.min'_le _ i (Finset.mem_insert_self i (insert j T))
        · rw [Finset.le_min'_iff]
          intro y hy
          simp only [Finset.mem_insert, Finset.mem_singleton] at hy
          rcases hy with rfl | rfl | hy
          · exact le_rfl
          · exact le_of_lt hij
          · exact le_of_lt (hTsub y hy).1
      have hmax : (insert i (insert j T)).max' hSne = j := by
        apply le_antisymm
        · rw [Finset.max'_le_iff]
          intro y hy
          simp only [Finset.mem_insert, Finset.mem_singleton] at hy
          rcases hy with rfl | rfl | hy
          · exact le_of_lt hij
          · exact le_rfl
          · exact le_of_lt (hTsub y hy).2
        · exact Finset.le_max' _ j (Finset.mem_insert_of_mem (Finset.mem_insert_self j T))
      rw [hmin, hmax]
    · ext x
      simp only [Finset.mem_sdiff, Finset.mem_insert, Finset.mem_singleton, not_or]
      constructor
      · rintro ⟨hx, hxi, hxj⟩
        rcases hx with rfl | rfl | hx
        · exact absurd rfl hxi
        · exact absurd rfl hxj
        · exact hx
      · intro hx
        exact ⟨Or.inr (Or.inr hx), (hTsub x hx).1.ne', (hTsub x hx).2.ne⟩
  exact (Finset.card_bij (fun S _ => S \ {i, j}) hmap hinj hsurj).trans
    (Finset.card_powersetCard (r - 2) B)

/-! ### Assembling the pair sum -/

/-- **Step 3, summed.** The sum over the `r`-subsets of `A` of the number of windows containing
them is the sum over endpoint pairs `i < j` of `C(#(A ∩ (i,j)), r−2)` times the pair's span. -/
lemma sum_windows_eq_sum_pairs (hA : A.Nonempty) {r : ℕ} (hr : 2 ≤ r) :
    ∑ S ∈ A.powersetCard r, ((starts A u hA).filter (fun t => S ⊆ win A u t)).card
      = ∑ p ∈ (A.product A).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((A.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2) := by
  have hstep : ∑ S ∈ A.powersetCard r, ((starts A u hA).filter (fun t => S ⊆ win A u t)).card
      = ∑ S ∈ A.powersetCard r, spanWeight u S := by
    refine Finset.sum_congr rfl ?_
    intro S hS
    rw [Finset.mem_powersetCard] at hS
    exact card_filter_starts A u hA hS.1 (Finset.card_pos.mp (by omega))
  rw [hstep]
  -- classify the `r`-subsets by their endpoint pair
  have hmap : ∀ S ∈ A.powersetCard r, ends S ∈ (A.product A).filter (fun p => p.1 < p.2) := by
    intro S hS
    rw [Finset.mem_powersetCard] at hS
    obtain ⟨hSA, hcard⟩ := hS
    have hne : S.Nonempty := Finset.card_pos.mp (by omega)
    obtain ⟨x, hx, y, hy, hxy⟩ := Finset.one_lt_card.mp (by omega : 1 < S.card)
    have hlt : S.min' hne < S.max' hne := Finset.min'_lt_max' S hx hy hxy
    rw [Finset.mem_filter, ends_of_nonempty hne]
    exact ⟨Finset.mem_product.mpr ⟨hSA (Finset.min'_mem S hne),
      hSA (Finset.max'_mem S hne)⟩, hlt⟩
  have hfib := Finset.sum_fiberwise_of_maps_to (s := A.powersetCard r)
    (t := (A.product A).filter (fun p => p.1 < p.2)) (g := ends)
    (f := fun S => spanWeight u S) hmap
  rw [← hfib]
  refine Finset.sum_congr rfl ?_
  rintro ⟨i, j⟩ hp
  rw [Finset.mem_filter] at hp
  obtain ⟨hpA, hplt⟩ := hp
  obtain ⟨hiA, hjA⟩ := Finset.mem_product.mp hpA
  have hij : i < j := hplt
  have hconst : ∀ S ∈ (A.powersetCard r).filter (fun S => ends S = (i, j)),
      spanWeight u S = ((u : ℤ) - (j - i)).toNat := by
    intro S hS
    rw [Finset.mem_filter] at hS
    obtain ⟨hS1, hS2⟩ := hS
    rw [Finset.mem_powersetCard] at hS1
    have hne : S.Nonempty := Finset.card_pos.mp (by omega)
    rw [spanWeight_eq_ends hne, hS2]
  rw [Finset.sum_congr rfl hconst, Finset.sum_const, nsmul_eq_mul,
    card_ends_fibre A hr hiA hjA hij]
  exact Nat.mul_comm _ _

/-! ### Theorem D -/

/-- **Theorem D, pair form** (BUILD_TRUE_R1.md §3.4): for a finite non-empty `A ⊆ ℤ`, a window
length `u ≥ 1` and `r ≥ 2`, the `r`-th window moment is the endpoint-pair sum
`∑ (u − (j−i))⁺ · C(#(A ∩ (i,j)), r−2)`. -/
theorem window_moment (hA : A.Nonempty) (hu : 1 ≤ u) {r : ℕ} (hr : 2 ≤ r) :
    ∑ t ∈ starts A u hA, (act A u t).choose r
      = ∑ p ∈ (A.product A).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((A.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2) :=
  (sum_choose_eq_sum_windows A u hA r).trans (sum_windows_eq_sum_pairs A u hA hr)

/-- **Theorem D, `r = 2`**: the second window moment is the pair count weighted by the number of
windows through each pair — the ledger's `P(u)`.  Terms with lag `≥ u` drop out. -/
theorem window_second_moment (hA : A.Nonempty) (hu : 1 ≤ u) :
    ∑ t ∈ starts A u hA, (act A u t).choose 2
      = ∑ p ∈ (A.product A).filter (fun p => p.1 < p.2 ∧ p.2 - p.1 < (u : ℤ)),
          ((u : ℤ) - (p.2 - p.1)).toNat := by
  have hmain : ∑ t ∈ starts A u hA, (act A u t).choose 2
      = ∑ p ∈ (A.product A).filter (fun p => p.1 < p.2), ((u : ℤ) - (p.2 - p.1)).toNat := by
    have h := window_moment A u hA hu (r := 2) (le_refl 2)
    simpa using h
  rw [hmain]
  refine (Finset.sum_subset ?_ ?_).symm
  · intro p hp
    simp only [Finset.mem_filter] at hp ⊢
    exact ⟨hp.1, hp.2.1⟩
  · intro p hp hpnot
    simp only [Finset.mem_filter] at hp hpnot
    have hge : (u : ℤ) ≤ p.2 - p.1 := by
      by_contra h
      push_neg at h
      exact hpnot ⟨hp.1, hp.2, h⟩
    exact Int.toNat_of_nonpos (by omega)

/-- **Theorem D, `r = 1`**: each mark lies ∈ exactly `u` windows, so `∑_t a_t = k·u`. -/
theorem sum_act (hA : A.Nonempty) (hu : 1 ≤ u) :
    ∑ t ∈ starts A u hA, act A u t = A.card * u := by
  have hterm : ∀ t ∈ starts A u hA,
      act A u t = ∑ x ∈ A, (if t ≤ x ∧ x ≤ t + (u : ℤ) - 1 then 1 else 0) := by
    intro t _
    rw [act, win, Finset.card_eq_sum_ones, Finset.sum_filter]
  calc ∑ t ∈ starts A u hA, act A u t
      = ∑ t ∈ starts A u hA, ∑ x ∈ A, (if t ≤ x ∧ x ≤ t + (u : ℤ) - 1 then 1 else 0) :=
        Finset.sum_congr rfl hterm
    _ = ∑ x ∈ A, ∑ t ∈ starts A u hA, (if t ≤ x ∧ x ≤ t + (u : ℤ) - 1 then 1 else 0) :=
        Finset.sum_comm
    _ = ∑ x ∈ A, u := by
        refine Finset.sum_congr rfl ?_
        intro x hx
        have hmin : A.min' hA ≤ x := Finset.min'_le A x hx
        have hmax : x ≤ A.max' hA := Finset.le_max' A x hx
        have hxe : (starts A u hA).filter (fun t => t ≤ x ∧ x ≤ t + (u : ℤ) - 1)
            = Finset.Icc (x - ((u : ℤ) - 1)) x := by
          ext t
          simp only [starts, Finset.mem_filter, Finset.mem_Icc]
          constructor
          · rintro ⟨⟨h1, h2⟩, h3, h4⟩
            exact ⟨by omega, h3⟩
          · rintro ⟨h1, h2⟩
            exact ⟨⟨by omega, by omega⟩, h2, by omega⟩
        rw [← Finset.sum_filter, ← Finset.card_eq_sum_ones, hxe, Int.card_Icc]
        have harith : x + 1 - (x - ((u : ℤ) - 1)) = (u : ℤ) := by omega
        rw [harith]
        simp
    _ = A.card * u := by
        rw [Finset.sum_const, nsmul_eq_mul]
        simp


/-! ## Kernel-checked concrete instances (the Lean counterpart of `verify_theoremD.py`) -/

/-! ### Axiom footprint -/

#print axioms Erdos30.window_moment
#print axioms Erdos30.window_second_moment
#print axioms Erdos30.sum_act
#print axioms Erdos30.card_ends_fibre

/-! ### The homometric pair of §3.3: `R = {0,2,7,18,22,31}`, `S = {0,2,15,20,24,31}` -/

def Rset : Finset ℤ := {0, 2, 7, 18, 22, 31}
def Sset : Finset ℤ := {0, 2, 15, 20, 24, 31}


/-- The r = 2 moment is blind at `u = 12`: `Σ C(a_t,2) = 34` for both sets. -/
example : (∑ t ∈ starts Rset 12 (⟨0, by decide⟩ : Rset.Nonempty), (act Rset 12 t).choose 2) = 34 := by
  decide

example : (∑ t ∈ starts Sset 12 (⟨0, by decide⟩ : Sset.Nonempty), (act Sset 12 t).choose 2) = 34 := by
  decide

/-- The r = 3 moment separates them at `u = 12` (8 versus 8 is *not* separated here; the
separating windows start at `u = 8` per the ledger, see the next block). -/
example : (∑ t ∈ starts Rset 8 (⟨0, by decide⟩ : Rset.Nonempty), (act Rset 8 t).choose 3) = 1 := by
  decide

example : (∑ t ∈ starts Sset 8 (⟨0, by decide⟩ : Sset.Nonempty), (act Sset 8 t).choose 3) = 0 := by
  decide

/-- The whole ledger list `Σ_t C(a_t,3)` for `u = 2, …, 31` on `R`, as quoted in BUILD §3.4. -/
example : (List.range 30).map (fun i => ∑ t ∈ starts Rset (i + 2) (⟨0, by decide⟩ : Rset.Nonempty),
    (act Rset (i + 2) t).choose 3)
  = [0, 0, 0, 0, 0, 0, 1, 2, 3, 4, 5, 6, 8, 10, 13, 17, 21, 27, 33, 41, 49, 60, 71, 84, 97,
      110, 123, 136, 152, 168] := by
  decide

example : (List.range 30).map (fun i => ∑ t ∈ starts Sset (i + 2) (⟨0, by decide⟩ : Sset.Nonempty),
    (act Sset (i + 2) t).choose 3)
  = [0, 0, 0, 0, 0, 0, 0, 0, 1, 2, 4, 6, 8, 10, 13, 18, 23, 29, 35, 43, 51, 61, 71, 84, 97,
      110, 123, 136, 152, 168] := by
  decide

/-- `Σ_t C(a_t,2)` agrees for the homometric pair at every window length `u = 2, …, 31`
(Theorem D at `r = 2` together with Theorem C: the second moment is the lag multiset). -/
example : ∀ u ∈ ((List.range 30).map (fun i => i + 2)).toFinset,
    (∑ t ∈ starts Rset u (⟨0, by decide⟩ : Rset.Nonempty), (act Rset u t).choose 2)
      = (∑ t ∈ starts Sset u (⟨0, by decide⟩ : Sset.Nonempty), (act Sset u t).choose 2) := by
  decide

/-- `Σ_t C(a_t,3)` separates them at exactly 12 of the 30 window lengths `u = 2, …, 31`. -/
example : ((((List.range 30).map (fun i => i + 2)).toFinset).filter (fun u =>
    (∑ t ∈ starts Rset u (⟨0, by decide⟩ : Rset.Nonempty), (act Rset u t).choose 3)
      ≠ (∑ t ∈ starts Sset u (⟨0, by decide⟩ : Sset.Nonempty), (act Sset u t).choose 3))).card = 12 := by
  decide

/-! ### Exact optimal rulers with 12, 20 and 28 marks (record_witnesses.txt) -/

def Ruler12 : Finset ℤ := {0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85}
def Ruler20 : Finset ℤ := {0, 1, 8, 11, 68, 77, 94, 116, 121, 156, 158, 179, 194, 208, 212, 228,
  240, 253, 259, 283}
def Ruler28 : Finset ℤ := {0, 3, 15, 41, 66, 95, 97, 106, 142, 152, 220, 221, 225, 242, 295, 330,
  338, 354, 382, 388, 402, 415, 486, 504, 523, 546, 553, 585}


/-- Theorem D, both sides computed, on the 12-mark optimal ruler at `u = 3, 7, 9, 27, 42, 85`
(the six window lengths of `check_moment_identity.py`) for `r = 2, 3, 4, 5`. -/
example : ∀ u ∈ ({3, 7, 9, 27, 42, 85} : Finset ℕ), ∀ r ∈ ({2, 3, 4, 5} : Finset ℕ),
    (∑ t ∈ starts Ruler12 u (⟨0, by decide⟩ : Ruler12.Nonempty), (act Ruler12 u t).choose r)
      = ∑ p ∈ (Ruler12.product Ruler12).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((Ruler12.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2) := by
  decide

example : ∀ u ∈ ({3, 7, 16, 94, 141, 283} : Finset ℕ), ∀ r ∈ ({2, 3, 4, 5} : Finset ℕ),
    (∑ t ∈ starts Ruler20 u (⟨0, by decide⟩ : Ruler20.Nonempty), (act Ruler20 u t).choose r)
      = ∑ p ∈ (Ruler20.product Ruler20).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((Ruler20.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2) := by
  decide

example : ∀ u ∈ ({4, 15, 34, 195, 292, 585} : Finset ℕ), ∀ r ∈ ({2, 3, 4, 5} : Finset ℕ),
    (∑ t ∈ starts Ruler28 u (⟨0, by decide⟩ : Ruler28.Nonempty), (act Ruler28 u t).choose r)
      = ∑ p ∈ (Ruler28.product Ruler28).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((Ruler28.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2) := by
  decide

/-- The `r = 1` companion: `∑_t a_t = k·u` on the 28-mark ruler at `u = 585`. -/
example : (∑ t ∈ starts Ruler28 585 (⟨0, by decide⟩ : Ruler28.Nonempty), act Ruler28 585 t)
    = 28 * 585 := by
  decide


end Erdos30
