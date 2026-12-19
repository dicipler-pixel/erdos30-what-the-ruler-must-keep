import Mathlib

open MeasureTheory

namespace Theorem61Repair

/-- The integral form of step 3, with WT condition (vi) as `hvi`.  Here `v`
represents `E[w*t]`.  The only analytical input is integrability of the larger
nonnegative integrand, needed for real Bochner integral monotonicity. -/
theorem integral_lower_bound_of_condition_vi
    (f0 v : ℝ → ℝ) (I : Set ℝ)
    (hf0 : 0 ≤ f0) (hsupport : Function.support f0 ⊆ I)
    (hvi : ∀ x ∈ I, 1 ≤ v x)
    (hint : Integrable (fun x => f0 x * v x)) :
    (∫ x, f0 x) ≤ ∫ x, f0 x * v x := by
  apply integral_mono_of_nonneg
  · filter_upwards with x
    exact hf0 x
  · exact hint
  · filter_upwards with x
    by_cases hx : x ∈ I
    · simpa using mul_le_mul_of_nonneg_left (hvi x hx) (hf0 x)
    · have hf0x : f0 x = 0 := by
        by_contra hne
        exact hx (hsupport hne)
      simp [hf0x]

/-- Step 3 for the averaged inner product.  `hinner` is the linearity/Fubini
identity `E⟨f0,w*t⟩ = ∫ f0 * E[w*t]`; `hvi` is precisely WT condition (vi).
The last hypothesis includes `∫_I f0 = ∫_I f ≥ μ`. -/
theorem step3_of_condition_vi
    (avgInner : ℝ) (f0 v : ℝ → ℝ) (I : Set ℝ) (μ : ℝ)
    (hf0 : 0 ≤ f0) (hsupport : Function.support f0 ⊆ I)
    (hvi : ∀ x ∈ I, 1 ≤ v x)
    (hint : Integrable (fun x => f0 x * v x))
    (hinner : avgInner = ∫ x, f0 x * v x)
    (hμ : μ ≤ ∫ x, f0 x) :
    μ ≤ avgInner := by
  rw [hinner]
  exact hμ.trans (integral_lower_bound_of_condition_vi f0 v I hf0 hsupport hvi hint)

end Theorem61Repair

#print axioms Theorem61Repair.integral_lower_bound_of_condition_vi
#print axioms Theorem61Repair.step3_of_condition_vi
