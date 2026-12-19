import Mathlib

open scoped Convolution
open MeasureTheory

namespace StepThreeCounterexample

/-- A nonnegative kernel of mass one supported in `[0,1]`. -/
noncomputable def w : ℝ → ℝ :=
  (Set.Icc 0 (1 / 2 : ℝ)).indicator (fun _ => 2)

/-- A test function equal to one on `(0,1)` and supported in `[-1,1]`. -/
noncomputable def t : ℝ → ℝ :=
  (Set.Ioo 0 (1 : ℝ)).indicator (fun _ => 1)

lemma w_nonneg (x : ℝ) : 0 ≤ w x := by
  simp only [w, Set.indicator_apply]
  split_ifs <;> norm_num

lemma t_nonneg (x : ℝ) : 0 ≤ t x := by
  simp only [t, Set.indicator_apply]
  split_ifs <;> norm_num

lemma integral_w : ∫ x, w x = 1 := by
  rw [w, integral_indicator_const _ measurableSet_Icc]
  norm_num [Measure.real, Real.volume_Icc]

lemma integral_t : ∫ x, t x = 1 := by
  rw [t, integral_indicator_const _ measurableSet_Ioo]
  norm_num [Measure.real, Real.volume_Ioo]

lemma support_w_subset : Function.support w ⊆ Set.Icc 0 1 := by
  intro x hx
  have hx' : x ∈ Set.Icc (0 : ℝ) (1 / 2 : ℝ) := by
    by_contra h
    exact hx (Set.indicator_of_notMem h _)
  constructor <;> norm_num at hx' ⊢ <;> linarith [hx'.1, hx'.2]

lemma support_t_subset : Function.support t ⊆ Set.Icc (-1) 1 := by
  intro x hx
  have hx' : x ∈ Set.Ioo (0 : ℝ) 1 := by
    by_contra h
    exact hx (by simp [t, h])
  constructor <;> norm_num at hx' ⊢ <;> linarith [hx'.1, hx'.2]

lemma t_eq_one_on {x : ℝ} (hx : x ∈ Set.Ioo (0 : ℝ) 1) : t x = 1 := by
  simp [t, hx]

lemma integrable_w : Integrable w := by
  rw [w, integrable_indicator_iff measurableSet_Icc]
  exact integrableOn_const measure_Icc_lt_top.ne

lemma integrable_t : Integrable t := by
  rw [t, integrable_indicator_iff measurableSet_Ioo]
  exact integrableOn_const measure_Ioo_lt_top.ne

/-- On the first half of `(0,1)`, the convolution loses the part of `w`
which is evaluated against `t` on the negative axis. -/
lemma convolution_w_t {x : ℝ} (hx0 : 0 ≤ x) (hx : x < (1 / 2 : ℝ)) :
    (w ⋆ t : ℝ → ℝ) x = 2 * x := by
  rw [convolution_lsmul]
  simp only [smul_eq_mul]
  have hfun : (fun y : ℝ => w y * t (x - y)) =
      (Set.Ico 0 x).indicator (fun _ => 2) := by
    funext y
    by_cases hy : y ∈ Set.Ico (0 : ℝ) x
    · have hyI : y ∈ Set.Icc (0 : ℝ) (1 / 2) := by
        exact ⟨hy.1, by linarith [hy.2]⟩
      have hxyI : x - y ∈ Set.Ioo (0 : ℝ) 1 := by
        exact ⟨by linarith [hy.2], by linarith [hy.1]⟩
      simp only [w, t, Set.indicator_of_mem hy, Set.indicator_of_mem hyI,
        Set.indicator_of_mem hxyI]
      norm_num
    · by_cases hyI : y ∈ Set.Icc (0 : ℝ) (1 / 2)
      · have hxyI : x - y ∉ Set.Ioo (0 : ℝ) 1 := by
          intro hxy
          exact hy ⟨hyI.1, by linarith [hxy.1]⟩
        simp only [w, t, Set.indicator_of_notMem hy, Set.indicator_of_mem hyI,
          Set.indicator_of_notMem hxyI]
        norm_num
      · simp only [w, t, Set.indicator_of_notMem hy, Set.indicator_of_notMem hyI, zero_mul]
  rw [hfun, integral_indicator_const _ measurableSet_Ico]
  norm_num [Measure.real, Real.volume_Ico, hx0]
  ring

lemma convolution_w_t_lt_one {x : ℝ} (hx0 : 0 < x) (hx : x < (1 / 2 : ℝ)) :
    (w ⋆ t : ℝ → ℝ) x < 1 := by
  rw [convolution_w_t hx0.le hx]
  linarith

lemma integral_t_sq : ∫ x, (t x) ^ 2 = 1 := by
  have hsq : (fun x => (t x) ^ 2) = t := by
    funext x
    simp only [t, Set.indicator_apply]
    split_ifs <;> norm_num
  rw [hsq, integral_t]

lemma integral_w_sq : ∫ x, (w x) ^ 2 = 2 := by
  have hsq : (fun x => (w x) ^ 2) = fun x => 2 * w x := by
    funext x
    simp only [w, Set.indicator_apply]
    split_ifs <;> norm_num
  rw [hsq, integral_const_mul, integral_w]
  norm_num

/-- For a deterministic nonnegative kernel, its autocorrelation is nonnegative.
The example satisfies WT (v) as well. -/
lemma deterministic_K_nonneg (x : ℝ) :
    0 ≤ (w ⋆ (fun z => w (-z)) : ℝ → ℝ) x := by
  rw [convolution_lsmul]
  simp only [smul_eq_mul, neg_sub]
  exact integral_nonneg (fun y => mul_nonneg (w_nonneg y) (w_nonneg (y - x)))

/-- Without WT (vi), the pointwise lower bound can fail at `x = 1/4`.
This example does not satisfy (vi) and is not offered as a WT witness. -/
lemma without_vi_pointwise_lower_bound_can_fail :
    ¬ ∀ ⦃x : ℝ⦄, x ∈ Set.Ioo (0 : ℝ) 1 → 1 ≤ (w ⋆ t : ℝ → ℝ) x := by
  intro h
  have hle := h (x := (1 / 4 : ℝ)) (by norm_num [Set.mem_Ioo])
  have hlt := convolution_w_t_lt_one (x := (1 / 4 : ℝ)) (by norm_num) (by norm_num)
  linarith

/-- A nonnegative mass-one test function concentrated in `(0,1/4)`.
It is unchanged by truncation to `(0,1)`. -/
noncomputable def f0 : ℝ → ℝ :=
  (Set.Ioo 0 (1 / 4 : ℝ)).indicator (fun _ => 4)

lemma f0_nonneg (x : ℝ) : 0 ≤ f0 x := by
  simp only [f0, Set.indicator_apply]
  split_ifs <;> norm_num

lemma integral_f0 : ∫ x, f0 x = 1 := by
  rw [f0, integral_indicator_const _ measurableSet_Ioo]
  norm_num [Measure.real, Real.volume_Ioo]

lemma f0_eq_truncation :
    f0 = f0 * (Set.Ioo (0 : ℝ) 1).indicator 1 := by
  funext x
  by_cases hx : x ∈ Set.Ioo (0 : ℝ) (1 / 4)
  · have hx' : x ∈ Set.Ioo (0 : ℝ) 1 := ⟨hx.1, by linarith [hx.2]⟩
    simp [f0, hx']
  · simp only [f0, Set.indicator_of_notMem hx, Pi.mul_apply, zero_mul]

lemma support_f0_subset : Function.support f0 ⊆ Set.Ioo (0 : ℝ) 1 := by
  intro x hx
  have hx' : x ∈ Set.Ioo (0 : ℝ) (1 / 4) := by
    by_contra h
    exact hx (Set.indicator_of_notMem h _)
  exact ⟨hx'.1, by linarith [hx'.2]⟩

lemma integral_f0_on_I : ∫ x in Set.Ioo (0 : ℝ) 1, f0 x = 1 := by
  have hind : (Set.Ioo (0 : ℝ) 1).indicator f0 = f0 := by
    funext x
    by_cases hx : x ∈ Set.Ioo (0 : ℝ) 1
    · rw [Set.indicator_of_mem hx]
    · rw [Set.indicator_of_notMem hx, f0, Set.indicator_of_notMem]
      intro hx'
      exact hx ⟨hx'.1, by linarith [hx'.2]⟩
  rw [← integral_indicator measurableSet_Ioo, hind, integral_f0]

lemma integrable_f0 : Integrable f0 := by
  rw [f0, integrable_indicator_iff measurableSet_Ioo]
  exact integrableOn_const measure_Ioo_lt_top.ne

lemma integrable_pairing :
    Integrable (fun x => f0 x * (w ⋆ t : ℝ → ℝ) x) := by
  have hfun : (fun x => f0 x * (w ⋆ t : ℝ → ℝ) x) =
      (Set.Ioo 0 (1 / 4 : ℝ)).indicator (fun x => 8 * x) := by
    funext x
    by_cases hx : x ∈ Set.Ioo (0 : ℝ) (1 / 4)
    · simp only [f0, Set.indicator_of_mem hx]
      rw [convolution_w_t hx.1.le (by linarith [hx.2])]
      ring
    · simp only [f0, Set.indicator_of_notMem hx, zero_mul]
  rw [hfun, integrable_indicator_iff measurableSet_Ioo]
  exact ((by fun_prop : Continuous (fun x : ℝ => 8 * x)).integrableOn_Icc).mono_set
    Set.Ioo_subset_Icc_self

/-- The deterministic pairing is at most `1/2`, although `f0` has mass one. -/
lemma pairing_le_half :
    ∫ x, f0 x * (w ⋆ t : ℝ → ℝ) x ≤ 1 / 2 := by
  have hg : Integrable ((Set.Ioo 0 (1 / 4 : ℝ)).indicator (fun _ : ℝ => (2 : ℝ))) := by
    rw [integrable_indicator_iff measurableSet_Ioo]
    exact integrableOn_const measure_Ioo_lt_top.ne
  have hle : (fun x => f0 x * (w ⋆ t : ℝ → ℝ) x) ≤
      (Set.Ioo 0 (1 / 4 : ℝ)).indicator (fun _ : ℝ => (2 : ℝ)) := by
    intro x
    by_cases hx : x ∈ Set.Ioo (0 : ℝ) (1 / 4)
    · simp only [f0, Set.indicator_of_mem hx]
      rw [convolution_w_t hx.1.le (by linarith [hx.2])]
      linarith [hx.2]
    · simp only [f0, Set.indicator_of_notMem hx, zero_mul, le_refl]
  calc
    ∫ x, f0 x * (w ⋆ t : ℝ → ℝ) x
        ≤ ∫ x, (Set.Ioo 0 (1 / 4 : ℝ)).indicator (fun _ : ℝ => (2 : ℝ)) x :=
      integral_mono integrable_pairing hg hle
    _ = 1 / 2 := by
      rw [integral_indicator_const _ measurableSet_Ioo]
      norm_num [Measure.real, Real.volume_Ioo]

/-- Without WT (vi), the integrated pairing bound can likewise fail. -/
lemma without_vi_pairing_lower_bound_can_fail :
    ¬ (∫ x in Set.Ioo (0 : ℝ) 1, f0 x) ≤
      ∫ x, f0 x * (w ⋆ t : ℝ → ℝ) x := by
  rw [integral_f0_on_I]
  exact not_le.mpr (lt_of_le_of_lt pairing_le_half (by norm_num))

end StepThreeCounterexample

#print axioms StepThreeCounterexample.w_nonneg
#print axioms StepThreeCounterexample.t_nonneg
#print axioms StepThreeCounterexample.integral_w
#print axioms StepThreeCounterexample.integral_t
#print axioms StepThreeCounterexample.support_w_subset
#print axioms StepThreeCounterexample.support_t_subset
#print axioms StepThreeCounterexample.t_eq_one_on
#print axioms StepThreeCounterexample.integrable_w
#print axioms StepThreeCounterexample.integrable_t
#print axioms StepThreeCounterexample.convolution_w_t
#print axioms StepThreeCounterexample.convolution_w_t_lt_one
#print axioms StepThreeCounterexample.integral_t_sq
#print axioms StepThreeCounterexample.integral_w_sq
#print axioms StepThreeCounterexample.deterministic_K_nonneg
#print axioms StepThreeCounterexample.without_vi_pointwise_lower_bound_can_fail
#print axioms StepThreeCounterexample.f0_nonneg
#print axioms StepThreeCounterexample.integral_f0
#print axioms StepThreeCounterexample.f0_eq_truncation
#print axioms StepThreeCounterexample.support_f0_subset
#print axioms StepThreeCounterexample.integral_f0_on_I
#print axioms StepThreeCounterexample.integrable_f0
#print axioms StepThreeCounterexample.integrable_pairing
#print axioms StepThreeCounterexample.pairing_le_half
#print axioms StepThreeCounterexample.without_vi_pairing_lower_bound_can_fail
