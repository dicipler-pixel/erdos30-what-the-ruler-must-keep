-- SCRIPT: Bridge.lean
/-
  Theorem 12 (Beasley, "Cyclic Gaps in Singer Difference Sets", v2, §5) and
  Theorem D (our record, `results/lean/referee_logs/TheoremD_ref.txt`) are the
  same double count under two different block systems.  This file proves the
  master double count, derives from it the "at most one block per j-subset"
  form (Theorem 12), and kernel-checks the three-way agreement (window moment =
  collinear j-subsets = Theorem-D weighted interior sum) on the Fano plane
  q = 2, v = 7, k = 3.
-/
import Mathlib

set_option maxRecDepth 100000

open Finset

namespace Erdos30

/-! ## 1. The master double count -/

variable {α : Type*} [DecidableEq α]

/-- **Master double count.**  For any finite point set `A`, any finite family of
blocks `Bs` and any `j`, the sum over blocks of `C(|A ∩ B|, j)` equals the sum
over `j`-element subsets `T` of `A` of the number of blocks that contain `T`.
Theorem D (interval blocks) and Theorem 12 (Singer-line blocks) are the two
instances; they differ only in the multiplicity law. -/
theorem master_double_count (A : Finset α) (Bs : Finset (Finset α)) (j : ℕ) :
    ∑ B ∈ Bs, (A ∩ B).card.choose j
      = ∑ T ∈ A.powerset.filter (fun T => T.card = j),
          (Bs.filter (fun B => T ⊆ B)).card := by
  have step : ∀ B ∈ Bs, (A ∩ B).card.choose j
      = ∑ T ∈ A.powerset.filter (fun T => T.card = j), (if T ⊆ B then (1:ℕ) else 0) := by
    intro B _
    have hfilter : (A.powerset.filter (fun T => T.card = j)).filter (fun T => T ⊆ B)
        = (A ∩ B).powersetCard j := by
      ext T
      rw [Finset.mem_filter, Finset.mem_filter, Finset.mem_powerset, Finset.mem_powersetCard,
        Finset.subset_inter_iff]
      exact ⟨fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩, fun h => ⟨⟨h.1.1, h.2⟩, h.1.2⟩⟩
    rw [← Finset.card_powersetCard, ← hfilter, Finset.sum_boole, Nat.cast_id]
  calc ∑ B ∈ Bs, (A ∩ B).card.choose j
      = ∑ B ∈ Bs, ∑ T ∈ A.powerset.filter (fun T => T.card = j),
          (if T ⊆ B then (1:ℕ) else 0) := Finset.sum_congr rfl step
    _ = ∑ T ∈ A.powerset.filter (fun T => T.card = j),
          ∑ B ∈ Bs, (if T ⊆ B then (1:ℕ) else 0) := Finset.sum_comm
    _ = ∑ T ∈ A.powerset.filter (fun T => T.card = j),
          (Bs.filter (fun B => T ⊆ B)).card := by
        refine Finset.sum_congr rfl (fun T _ => ?_)
        rw [Finset.card_eq_sum_ones, Finset.sum_filter]

/-- `Σ_{x∈s} (if p x then 1 else 0) = #(s.filter p)`. -/
theorem sum_ite_one_eq_card (s : Finset α) (p : α → Prop) [DecidablePred p] :
    (∑ x ∈ s, (if p x then (1:ℕ) else 0)) = (s.filter p).card := by
  rw [Finset.card_eq_sum_ones, Finset.sum_filter]

/-! ## 2. Theorem 12: blocks obeying the planar law `λ ≤ 1` -/

/-- **Theorem 12, abstract form.**  If no `j`-subset of `A` lies in two distinct
blocks, then the `j`-th binomial moment of the block-section sizes is exactly
the number of `j`-subsets contained in some block.  The paper's Theorem 12 is
this with `A = W_r` and `Bs` the `v` lines of `P_u` (two points fix a line, so
uniqueness holds for every `j ≥ 2`). -/
theorem moment_eq_collinear_count (A : Finset α) (Bs : Finset (Finset α)) (j : ℕ)
    (huniq : ∀ T ∈ A.powerset.filter (fun T => T.card = j),
      ∀ B₁ ∈ Bs, T ⊆ B₁ → ∀ B₂ ∈ Bs, T ⊆ B₂ → B₁ = B₂) :
    ∑ B ∈ Bs, (A ∩ B).card.choose j
      = ((A.powerset.filter (fun T => T.card = j)).filter
          (fun T => ∃ B ∈ Bs, T ⊆ B)).card := by
  rw [master_double_count]
  have h1 : ∀ T ∈ A.powerset.filter (fun T => T.card = j),
      (Bs.filter (fun B => T ⊆ B)).card = if (∃ B ∈ Bs, T ⊆ B) then 1 else 0 := by
    intro T hT
    by_cases h : ∃ B ∈ Bs, T ⊆ B
    · obtain ⟨B₀, hB₀, hsub₀⟩ := h
      have hsingle : Bs.filter (fun B => T ⊆ B) = {B₀} := by
        ext B
        simp only [Finset.mem_filter, Finset.mem_singleton]
        exact ⟨fun ⟨hB, hsub⟩ => huniq T hT B hB hsub B₀ hB₀ hsub₀,
               fun hEq => hEq ▸ ⟨hB₀, hsub₀⟩⟩
      rw [hsingle, if_pos ⟨B₀, hB₀, hsub₀⟩]
      simp
    · rw [if_neg h]
      exact Finset.card_eq_zero.mpr (Finset.filter_eq_empty_iff.mpr (fun B hB hsub => h ⟨B, hB, hsub⟩))
  calc ∑ T ∈ A.powerset.filter (fun T => T.card = j), (Bs.filter (fun B => T ⊆ B)).card
      = ∑ T ∈ A.powerset.filter (fun T => T.card = j),
          (if (∃ B ∈ Bs, T ⊆ B) then (1:ℕ) else 0) := Finset.sum_congr rfl h1
    _ = _ := sum_ite_one_eq_card _ _

/-! ## 3. Kernel-checked three-way agreement: the Fano plane

`q = 2`, `v = 7`, `k = 3`, Singer set `D = {0,1,3}`.  All arithmetic is `ℕ`
reduced mod 7 so that `decide` can evaluate it in the kernel.  For every unit
`u`, every window length `L = 2..6` and every moment order `j = 2,3`, the
window moment, Theorem 12's collinear-subset count and Theorem D's weighted
interior-point sum agree. -/

namespace Fano

/-- the point set `ℤ/7`. -/
def P : Finset ℕ := {0, 1, 2, 3, 4, 5, 6}

/-- the Singer difference set `{0,1,3}` (planar, `λ = 1`, `2D = D`). -/
def base : Finset ℕ := {0, 1, 3}

/-- the dilate `u·D`. -/
def dil (u : ℕ) : Finset ℕ := base.image (fun d => u * d % 7)

/-- the line `uD − a`. -/
def line (u a : ℕ) : Finset ℕ := (dil u).image (fun d => (d + 7 - a) % 7)

/-- the window `W_L = {0,…,L-1}`. -/
def win (L : ℕ) : Finset ℕ := (Finset.range L).image (fun i => i % 7)

/-- the window count `J_u(a) = |uD ∩ (W_L+a)|`. -/
def cnt (u L a : ℕ) : ℕ := (((win L).image (fun i => (i + a) % 7)) ∩ (dil u)).card

/-- `Σ_a C(J_u(a), j)`, summed over all starts `a ∈ ℤ/7`. -/
def mom (u L j : ℕ) : ℕ := ∑ a ∈ P, (cnt u L a).choose j

/-- Theorem 12's right side: number of `j`-subsets of `W_L` on one line. -/
def collin (u L j : ℕ) : ℕ :=
  ((win L).powersetCard j).filter (fun T => ∃ a ∈ P, T ⊆ line u a) |>.card

/-- points of `uD` strictly inside the arc from `x` to `x+δ`. -/
def interior (u x δ : ℕ) : ℕ :=
  ((dil u).filter (fun z => 0 < (z + 7 - x) % 7 ∧ (z + 7 - x) % 7 < δ)).card

/-- Theorem D's right side over the ordered pairs of `uD`:
`Σ (L − δ)·C(#points inside the lag-δ arc, j−2)`, `δ = (y−x) mod 7`. -/
def tdRHS (u L j : ℕ) : ℕ :=
  ∑ p ∈ (dil u).product (dil u),
    (if p.1 = p.2 then 0
     else if (p.2 + 7 - p.1) % 7 < L
       then (L - (p.2 + 7 - p.1) % 7) * (interior u p.1 ((p.2 + 7 - p.1) % 7)).choose (j - 2)
       else 0)

/-- **The bridge, kernel-checked**: `mom = collin` (Theorem 12) and
`mom = tdRHS` (Theorem D), for all `u ≠ 0`, all `L = 2..6` and all `j = 2,3`. -/
theorem bridge : ∀ u ∈ P, u ≠ 0 → ∀ L ∈ P, 2 ≤ L → ∀ j ∈ P, 2 ≤ j →
    (mom u L j = collin u L j ∧ mom u L j = tdRHS u L j) := by decide

/-- The number of empty windows is `Σ over cyclic gaps g of (g − L)⁺`
(paper Corollary 14, last line), kernel-checked on the same model.  Note the
off-by-one that `decide` caught: with `g` the distance between consecutive
points, the count is `(g − L)⁺`, not `(g − L + 1)⁺`; e.g. on the Fano model the
gap 3 → 0 has `g = 4` and gives `4 − 2 = 2` empty windows of length 2. -/
def gapsum (u L : ℕ) : ℕ :=
  ∑ x ∈ dil u, ∑ y ∈ dil u,
    (if (y + 7 - x) % 7 ≠ 0 ∧ ∀ z ∈ dil u,
          (z + 7 - x) % 7 = 0 ∨ (y + 7 - x) % 7 ≤ (z + 7 - x) % 7
      then (if L ≤ (y + 7 - x) % 7 then (y + 7 - x) % 7 - L else 0) else 0)

theorem empty_window : ∀ u ∈ P, u ≠ 0 → ∀ L ∈ P, 2 ≤ L →
    (P.filter (fun a => cnt u L a = 0)).card = gapsum u L := by decide

end Fano

end Erdos30

/-! ## 4. Axiom audit -/

#print axioms Erdos30.master_double_count
#print axioms Erdos30.moment_eq_collinear_count
#print axioms Erdos30.Fano.bridge
#print axioms Erdos30.Fano.empty_window
