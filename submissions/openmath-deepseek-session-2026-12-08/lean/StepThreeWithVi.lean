import Mathlib

open scoped Convolution
open MeasureTheory

namespace StepThreeWithVi

/-- Step 3 with WT condition (vi) included among the hypotheses.

`hprod` is the joint-integrability side condition used for Fubini and for
integrability in integral monotonicity. `hsupp` says that the truncated
function vanishes outside `I = (0,σ)`. No sample-wise nonnegativity assumption
on the convolution is needed: ensemble averages and (vi) suffice. -/
theorem expectedPairing_ge_mass
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    (w : Ω → ℝ → ℝ) (t f₀ : ℝ → ℝ) (σ μ : ℝ)
    (hf₀ : Integrable f₀)
    (hf₀_nonneg : ∀ x, 0 ≤ f₀ x)
    (hsupp : Function.support f₀ ⊆ Set.Ioo 0 σ)
    (hprod : Integrable
      (fun p : Ω × ℝ => f₀ p.2 * (w p.1 ⋆ t : ℝ → ℝ) p.2)
      (P.prod MeasureSpace.volume))
    (hvi : ∀ x ∈ Set.Ioo 0 σ, 1 ≤ ∫ ω, (w ω ⋆ t : ℝ → ℝ) x ∂P)
    (hmass : μ ≤ ∫ x in Set.Ioo 0 σ, f₀ x) :
    μ ≤ ∫ ω, ∫ x, f₀ x * (w ω ⋆ t : ℝ → ℝ) x ∂MeasureSpace.volume ∂P := by
  have hind : (Set.Ioo 0 σ).indicator f₀ = f₀ := by
    funext x
    by_cases hx : x ∈ Set.Ioo 0 σ
    · rw [Set.indicator_of_mem hx]
    · rw [Set.indicator_of_notMem hx]
      by_contra hne
      exact hx (hsupp (Ne.symm hne))
  have hmass_global : μ ≤ ∫ x, f₀ x := by
    calc
      μ ≤ ∫ x in Set.Ioo 0 σ, f₀ x := hmass
      _ = ∫ x, (Set.Ioo 0 σ).indicator f₀ x :=
        (integral_indicator measurableSet_Ioo).symm
      _ = ∫ x, f₀ x := by rw [hind]
  have hweighted : Integrable (fun x => f₀ x * ∫ ω, (w ω ⋆ t : ℝ → ℝ) x ∂P) := by
    simpa only [integral_const_mul] using hprod.integral_prod_right
  have hpoint : ∀ x, f₀ x ≤ f₀ x * ∫ ω, (w ω ⋆ t : ℝ → ℝ) x ∂P := by
    intro x
    by_cases hx : x ∈ Set.Ioo 0 σ
    · calc
        f₀ x = f₀ x * 1 := (mul_one _).symm
        _ ≤ f₀ x * ∫ ω, (w ω ⋆ t : ℝ → ℝ) x ∂P :=
          mul_le_mul_of_nonneg_left (hvi x hx) (hf₀_nonneg x)
    · have hz : f₀ x = 0 := by
        by_contra hne
        exact hx (hsupp hne)
      simp [hz]
  calc
    μ ≤ ∫ x, f₀ x := hmass_global
    _ ≤ ∫ x, f₀ x * ∫ ω, (w ω ⋆ t : ℝ → ℝ) x ∂P :=
      integral_mono hf₀ hweighted hpoint
    _ = ∫ x, ∫ ω, f₀ x * (w ω ⋆ t : ℝ → ℝ) x ∂P := by
      apply integral_congr_ae
      filter_upwards with x
      rw [integral_const_mul]
    _ = ∫ ω, ∫ x, f₀ x * (w ω ⋆ t : ℝ → ℝ) x ∂MeasureSpace.volume ∂P :=
      (integral_integral_swap hprod).symm

end StepThreeWithVi

#print axioms StepThreeWithVi.expectedPairing_ge_mass
