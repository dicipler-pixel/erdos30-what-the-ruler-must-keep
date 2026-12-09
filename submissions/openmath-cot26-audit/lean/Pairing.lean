import Mathlib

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
