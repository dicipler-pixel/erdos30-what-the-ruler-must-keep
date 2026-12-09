import Mathlib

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
