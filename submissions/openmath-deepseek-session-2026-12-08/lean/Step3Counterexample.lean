import Mathlib

open MeasureTheory
open scoped Convolution

namespace Theorem61Repair

/-- The common box function used in the counterexample to the pointwise
assertion in step 3. -/
noncomputable def box : ℝ → ℝ := Set.indicator (Set.Ioo 0 1) 1

theorem box_nonneg (x : ℝ) : 0 ≤ box x := by
  simp only [box, Set.indicator_apply]
  split_ifs <;> norm_num

theorem box_integrable : Integrable box := by
  rw [box, integrable_indicator_iff measurableSet_Ioo]
  exact integrableOn_const (by simp [Real.volume_Ioo])

theorem box_integral : ∫ x, box x = 1 := by
  rw [box, integral_indicator_one measurableSet_Ioo]
  simp [Measure.real, Real.volume_Ioo]

theorem box_sq : (fun x => (box x) ^ 2) = box := by
  funext x
  by_cases hx : x ∈ Set.Ioo (0 : ℝ) 1
  · simp [box, hx]
  · simp [box, hx]

theorem box_sq_integral : ∫ x, (box x) ^ 2 = 1 := by
  rw [box_sq, box_integral]

theorem box_support_subset : Function.support box ⊆ Set.Ioo 0 1 := by
  exact Set.support_indicator_subset

/-- The convolution integrand at `x = 1/2` is the box on `(0,1/2)`. -/
theorem box_convolution_integrand_half :
    (fun y => box y * box (1 / 2 - y)) =
      Set.indicator (Set.Ioo 0 (1 / 2)) (1 : ℝ → ℝ) := by
  funext y
  simp only [box, Set.indicator_apply, Set.mem_Ioo, Pi.one_apply]
  split_ifs with hy hz hyI <;> norm_num at * <;> simp_all <;> linarith

theorem box_convolution_half : (box ⋆ box) (1 / 2) = 1 / 2 := by
  simp only [convolution_lsmul, smul_eq_mul]
  rw [box_convolution_integrand_half, integral_indicator_one measurableSet_Ioo]
  simp [Measure.real, Real.volume_Ioo]

theorem box_autocorrelation_nonneg (x : ℝ) :
    0 ≤ (box ⋆ fun y => box (-y)) x := by
  simp only [convolution_lsmul, smul_eq_mul]
  apply integral_nonneg
  intro y
  exact mul_nonneg (box_nonneg _) (box_nonneg _)

/-- Control for step 3: without WT condition (vi), the other properties do
not imply the pointwise lower bound.  Take `σ = υ = β = 1`, `α = 0`, and the
deterministic ensemble `w = t = box`.  Every displayed hypothesis above is
satisfied, but `(w * t)(1/2) = 1/2 < 1`.  This does not contradict step 3
when condition (vi) is included; it shows only that (vi) is not redundant. -/
theorem step3_pointwise_bound_fails :
    ∃ w t : ℝ → ℝ,
      Integrable w ∧ Function.support w ⊆ Set.Icc 0 1 ∧ (∫ x, w x) = 1 ∧
      Integrable t ∧ Function.support t ⊆ Set.Icc (-1) 1 ∧
      Set.EqOn t 1 (Set.Ioo 0 1) ∧
      (∫ x, (w x) ^ 2) ≤ 1 ∧ (∫ x, (t x) ^ 2) ≤ 1 ∧
      (∀ x, 0 ≤ (w ⋆ fun y => w (-y)) x) ∧
      (w ⋆ t) (1 / 2) < 1 := by
  refine ⟨box, box, box_integrable, ?_, box_integral, box_integrable, ?_, ?_,
    box_sq_integral.le, box_sq_integral.le, box_autocorrelation_nonneg, ?_⟩
  · exact box_support_subset.trans (Set.Ioo_subset_Icc_self)
  · exact box_support_subset.trans (fun x hx => ⟨by linarith [hx.1], hx.2.le⟩)
  · intro x hx
    simp [box, hx]
  · rw [box_convolution_half]
    norm_num

/-- In particular, the explicit box control violates condition (vi). -/
theorem box_does_not_satisfy_condition_vi :
    ¬ ∀ x ∈ Set.Ioo (0 : ℝ) 1, 1 ≤ (box ⋆ box) x := by
  intro hvi
  have h := hvi (1 / 2) (by constructor <;> norm_num)
  rw [box_convolution_half] at h
  norm_num at h

/-- Adding condition (vi) to the binders of the proposed counterexample makes
that existential impossible.  Thus the box example is not a counterexample to
step 3 under the full WT hypotheses. -/
theorem no_step3_counterexample_with_condition_vi :
    ¬ ∃ w t : ℝ → ℝ,
      Integrable w ∧ Function.support w ⊆ Set.Icc 0 1 ∧ (∫ x, w x) = 1 ∧
      Integrable t ∧ Function.support t ⊆ Set.Icc (-1) 1 ∧
      Set.EqOn t 1 (Set.Ioo 0 1) ∧
      (∫ x, (w x) ^ 2) ≤ 1 ∧ (∫ x, (t x) ^ 2) ≤ 1 ∧
      (∀ x, 0 ≤ (w ⋆ fun y => w (-y)) x) ∧
      (∀ x ∈ Set.Ioo (0 : ℝ) 1, 1 ≤ (w ⋆ t) x) ∧
      (w ⋆ t) (1 / 2) < 1 := by
  rintro ⟨w, t, _, _, _, _, _, _, _, _, _, hvi, hfailure⟩
  exact (not_lt_of_ge (hvi (1 / 2) (by constructor <;> norm_num))) hfailure

end Theorem61Repair

#print axioms Theorem61Repair.box_nonneg
#print axioms Theorem61Repair.box_integrable
#print axioms Theorem61Repair.box_integral
#print axioms Theorem61Repair.box_sq
#print axioms Theorem61Repair.box_sq_integral
#print axioms Theorem61Repair.box_support_subset
#print axioms Theorem61Repair.box_convolution_integrand_half
#print axioms Theorem61Repair.box_convolution_half
#print axioms Theorem61Repair.box_autocorrelation_nonneg
#print axioms Theorem61Repair.step3_pointwise_bound_fails
#print axioms Theorem61Repair.box_does_not_satisfy_condition_vi
#print axioms Theorem61Repair.no_step3_counterexample_with_condition_vi
