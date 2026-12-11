-- Combined deliverable; generated from the five checked component files.
import Mathlib

/-! ## Source: Arithmetic.lean -/

/-- The arithmetic step: a Cauchy--Schwarz upper bound on `m^2` yields
`2*m ≤ x + y`. -/
theorem repair_two_mul_le_add_of_sq_le_mul {x y m : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hm : 0 ≤ m) (h : m ^ 2 ≤ x * y) :
    2 * m ≤ x + y := by
  have hxy : 0 ≤ x + y := by positivity
  have hsq : (2 * m) ^ 2 ≤ (x + y) ^ 2 := by
    nlinarith [sq_nonneg (x - y)]
  exact (sq_le_sq₀ (by positivity) hxy).mp hsq

/-- The endpoint with `x = ν + β` and `y = σ + α`. -/
theorem repair_alpha_add_beta_ge {α β ν σ μ : ℝ}
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (h : μ ^ 2 ≤ (ν + β) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  have h' := repair_two_mul_le_add_of_sq_le_mul hνβ hσα hμ h
  linarith

/-- Final assembly of steps 2--4.  `A` is the averaged inner product from
step 3, `E` is the truncated energy from step 2, and `ET` is the `L²` energy of
`t`.  Cauchy--Schwarz is the explicitly named hypothesis `hCS`. -/
theorem repair_final_of_cauchy_schwarz {A E ET α β ν σ μ : ℝ}
    (hμ : 0 ≤ μ) (hA : μ ≤ A) (hCS : A ^ 2 ≤ E * ET)
    (hET : 0 ≤ ET)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α)
    (hEbound : E ≤ ν + β) (hETbound : ET ≤ σ + α) :
    2 * μ - ν - σ ≤ α + β := by
  apply repair_alpha_add_beta_ge hνβ hσα hμ
  have hA0 : 0 ≤ A := hμ.trans hA
  have hμA : μ ^ 2 ≤ A ^ 2 := (sq_le_sq₀ hμ hA0).2 hA
  exact hμA.trans (hCS.trans (mul_le_mul hEbound hETbound hET hνβ.le))

#print axioms repair_two_mul_le_add_of_sq_le_mul
#print axioms repair_alpha_add_beta_ge
#print axioms repair_final_of_cauchy_schwarz

/-! ## Source: Autocorrelation.lean -/

open MeasureTheory
open scoped Convolution

namespace Theorem61Repair

/-- Reflection of a real function. -/
def reflect (f : ℝ → ℝ) : ℝ → ℝ := fun x => f (-x)

/-- Autocorrelation as an extended nonnegative Lebesgue integral.  This version
also has the correct value `∞` when the nonnegative integrand is not integrable. -/
noncomputable def autoLintegral (f : ℝ → ℝ) (x : ℝ) : ENNReal :=
  ∫⁻ t, ENNReal.ofReal (f t * reflect f (x - t))

/-- Pointwise monotonicity of the autocorrelation integrand. -/
theorem autocorrelation_integrand_mono {f g : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (hg : ∀ y, 0 ≤ g y) (hgf : ∀ y, g y ≤ f y)
    (x t : ℝ) :
    g t * reflect g (x - t) ≤ f t * reflect f (x - t) := by
  simp only [reflect, neg_sub]
  exact mul_le_mul (hgf t) (hgf (t - x)) (hg (t - x)) (hf t)

/-- Unconditional monotonicity for extended nonnegative autocorrelations. -/
theorem autoLintegral_mono {f g : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (hg : ∀ y, 0 ≤ g y) (hgf : ∀ y, g y ≤ f y)
    (x : ℝ) : autoLintegral g x ≤ autoLintegral f x := by
  apply lintegral_mono
  intro t
  exact ENNReal.ofReal_le_ofReal (autocorrelation_integrand_mono hf hg hgf x t)

/-- The real-Bochner-integral form of step 1.  The single extra hypothesis is
integrability of the *larger* autocorrelation integrand; it is essential because
Mathlib assigns value zero to the Bochner integral of a nonintegrable function. -/
theorem real_autocorrelation_mono {f g : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (hg : ∀ y, 0 ≤ g y) (hgf : ∀ y, g y ≤ f y)
    (x : ℝ) (hint : Integrable (fun t => f t * reflect f (x - t))) :
    (g ⋆ reflect g) x ≤ (f ⋆ reflect f) x := by
  simp only [convolution_lsmul, smul_eq_mul]
  apply integral_mono_of_nonneg
  · filter_upwards with t
    simp only [reflect, neg_sub]
    exact mul_nonneg (hg t) (hg (t - x))
  · exact hint
  · filter_upwards with t
    exact autocorrelation_integrand_mono hf hg hgf x t

/-- Real autocorrelations are nonnegative, including under Mathlib's
zero-by-definition convention for a nonintegrable Bochner integral. -/
theorem real_autocorrelation_nonneg {f : ℝ → ℝ} (hf : ∀ y, 0 ≤ f y) (x : ℝ) :
    0 ≤ (f ⋆ reflect f) x := by
  simp only [convolution_lsmul, smul_eq_mul]
  apply integral_nonneg
  intro t
  simp only [reflect, neg_sub]
  exact mul_nonneg (hf t) (hf (t - x))

/-- When the real autocorrelation integrand is integrable, the unconditional
extended version is exactly `ENNReal.ofReal` of the real convolution. -/
theorem ofReal_real_autocorrelation_eq_autoLintegral {f : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (x : ℝ)
    (hint : Integrable (fun t => f t * reflect f (x - t))) :
    ENNReal.ofReal ((f ⋆ reflect f) x) = autoLintegral f x := by
  simp only [convolution_lsmul, smul_eq_mul]
  unfold autoLintegral
  apply ofReal_integral_eq_lintegral_ofReal hint
  filter_upwards with t
  simp only [reflect, neg_sub]
  exact mul_nonneg (hf t) (hf (t - x))

/-- Truncating a nonnegative function by an arbitrary set gives `0 ≤ f₀ ≤ f`. -/
theorem indicator_nonneg_and_le {f : ℝ → ℝ} (hf : ∀ y, 0 ≤ f y) (I : Set ℝ) :
    (∀ y, 0 ≤ I.indicator f y) ∧ (∀ y, I.indicator f y ≤ f y) := by
  constructor
  · intro y
    by_cases hy : y ∈ I
    · simp [hy, hf y]
    · simp [hy]
  · intro y
    by_cases hy : y ∈ I
    · simp [hy]
    · simp [hy, hf y]

/-- Step 1 for the actual truncation `f₀ = f * 1_I`, written using
`Set.indicator`.  Integrability of the larger integrand is the only hypothesis
beyond nonnegativity of `f`. -/
theorem truncated_real_autocorrelation_mono {f : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (I : Set ℝ) (x : ℝ)
    (hint : Integrable (fun t => f t * reflect f (x - t))) :
    (I.indicator f ⋆ reflect (I.indicator f)) x ≤ (f ⋆ reflect f) x := by
  obtain ⟨h0, hle⟩ := indicator_nonneg_and_le hf I
  exact real_autocorrelation_mono hf h0 hle x hint

/-- The same truncation statement without any integrability or measurability
assumption, using extended nonnegative autocorrelations. -/
theorem truncated_autoLintegral_mono {f : ℝ → ℝ}
    (hf : ∀ y, 0 ≤ f y) (I : Set ℝ) (x : ℝ) :
    autoLintegral (I.indicator f) x ≤ autoLintegral f x := by
  obtain ⟨h0, hle⟩ := indicator_nonneg_and_le hf I
  exact autoLintegral_mono hf h0 hle x

end Theorem61Repair

#print axioms Theorem61Repair.autocorrelation_integrand_mono
#print axioms Theorem61Repair.autoLintegral_mono
#print axioms Theorem61Repair.real_autocorrelation_mono
#print axioms Theorem61Repair.real_autocorrelation_nonneg
#print axioms Theorem61Repair.ofReal_real_autocorrelation_eq_autoLintegral
#print axioms Theorem61Repair.indicator_nonneg_and_le
#print axioms Theorem61Repair.truncated_real_autocorrelation_mono
#print axioms Theorem61Repair.truncated_autoLintegral_mono

/-! ## Source: Pairing.lean -/

open MeasureTheory

namespace Theorem61Repair

/-- The real pairing occurring in step 2. -/
noncomputable def kPairing (A K : ℝ → ℝ) : ℝ := ∫ x, A x * K x

/-- Monotonicity of the real pairing.  Nonnegativity of `K` alone is not enough
for Bochner integrals: integrability of the larger integrand is also required. -/
theorem kPairing_mono_of_integrable {A B K : ℝ → ℝ}
    (hA : 0 ≤ A) (hAB : A ≤ B) (hK : 0 ≤ K)
    (hint : Integrable (fun x => B x * K x)) :
    kPairing A K ≤ kPairing B K := by
  apply integral_mono_of_nonneg
  · filter_upwards with x
    exact mul_nonneg (hA x) (hK x)
  · exact hint
  · filter_upwards with x
    exact mul_le_mul_of_nonneg_right (hAB x) (hK x)

/-- Step 2, with every ingredient named explicitly.  `energy f` represents
`E ‖f * w~‖₂²`; `autoCorr f` represents `f * f~`.

The two monotonicity inputs highlighted in the review are `hK` (WT condition
(v)) and `hpair_mono`.  The remaining hypotheses are respectively step 1, the
two energy/pairing identities, and hypothesis (ii) together with `E‖w‖₂²≤β`. -/
theorem step2_conditional
    (energy : (ℝ → ℝ) → ℝ) (autoCorr : (ℝ → ℝ) → ℝ → ℝ)
    (f0 f K : ℝ → ℝ) (ν β : ℝ)
    (hK : 0 ≤ K)
    (hpair_mono : 0 ≤ K → autoCorr f0 ≤ autoCorr f →
      kPairing (autoCorr f0) K ≤ kPairing (autoCorr f) K)
    (hauto : autoCorr f0 ≤ autoCorr f)
    (hident0 : energy f0 = kPairing (autoCorr f0) K)
    (hident : energy f = kPairing (autoCorr f) K)
    (hbound : energy f ≤ ν + β) :
    energy f0 ≤ ν + β := by
  calc
    energy f0 = kPairing (autoCorr f0) K := hident0
    _ ≤ kPairing (autoCorr f) K := hpair_mono hK hauto
    _ = energy f := hident.symm
    _ ≤ ν + β := hbound

/-- A more concrete version of step 2 for the actual integral pairing.  The
extra hypotheses `hauto_nonneg` and `hint` are precisely what is needed to
prove its pairing-monotonicity input using `integral_mono_of_nonneg`. -/
theorem step2_real_pairing_conditional
    (energy : (ℝ → ℝ) → ℝ) (autoCorr : (ℝ → ℝ) → ℝ → ℝ)
    (f0 f K : ℝ → ℝ) (ν β : ℝ)
    (hK : 0 ≤ K)
    (hauto_nonneg : 0 ≤ autoCorr f0)
    (hauto : autoCorr f0 ≤ autoCorr f)
    (hint : Integrable (fun x => autoCorr f x * K x))
    (hident0 : energy f0 = kPairing (autoCorr f0) K)
    (hident : energy f = kPairing (autoCorr f) K)
    (hbound : energy f ≤ ν + β) :
    energy f0 ≤ ν + β := by
  apply step2_conditional energy autoCorr f0 f K ν β hK _ hauto hident0 hident hbound
  intro hK' hauto'
  exact kPairing_mono_of_integrable hauto_nonneg hauto' hK' hint

end Theorem61Repair

#print axioms Theorem61Repair.kPairing_mono_of_integrable
#print axioms Theorem61Repair.step2_conditional
#print axioms Theorem61Repair.step2_real_pairing_conditional

/-! ## Source: Step3.lean -/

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

/-! ## Source: Step3Counterexample.lean -/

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
