import Mathlib

open MeasureTheory
open scoped Convolution

namespace Repair

/-- Reflection of a real function about zero. -/
def reflect (f : ℝ → ℝ) : ℝ → ℝ := fun x => f (-x)

/-- The continuous convolution-adjoint identity used to pass from
`⟨f, w * t⟩` to `⟨f * w~, t⟩`.  The product-integrability hypothesis is
exactly what justifies the interchange of the two integrals. -/
theorem integral_mul_convolution_eq_integral_convolution_reflect_mul
    (f w t : ℝ → ℝ)
    (hInt : Integrable
      (fun p : ℝ × ℝ => f p.1 * (w (p.1 - p.2) * t p.2))
      (volume.prod volume)) :
    ∫ x, f x * (w ⋆ t) x = ∫ z, (f ⋆ reflect w) z * t z := by
  calc
    ∫ x, f x * (w ⋆ t) x =
        ∫ x, ∫ z, f x * (w (x - z) * t z) := by
      apply integral_congr_ae
      filter_upwards [] with x
      rw [convolution_lsmul_swap]
      simp only [smul_eq_mul]
      rw [integral_const_mul]
    _ = ∫ z, ∫ x, f x * (w (x - z) * t z) := by
      exact integral_integral_swap hInt
    _ = ∫ z, (f ⋆ reflect w) z * t z := by
      apply integral_congr_ae
      filter_upwards [] with z
      rw [convolution_lsmul]
      simp only [smul_eq_mul, reflect, neg_sub]
      simp_rw [← mul_assoc]
      rw [integral_mul_const]

lemma convolution_reflect_apply (f w : ℝ → ℝ) (z : ℝ) :
    (f ⋆ reflect w) z = ∫ x, f x * w (x - z) := by
  simp [convolution_lsmul, reflect, smul_eq_mul, neg_sub]

/-- Squared `L²` norm of a cross-correlation as the pairing of the two
autocorrelations.  The three named hypotheses are precisely the Fubini
interchanges used in the proof; translation invariance of volume handles
all changes of variable. -/
theorem integral_convolution_reflect_sq (f w : ℝ → ℝ)
    (h₁ : Integrable
      (fun p : ℝ × ℝ =>
        (f p.2 * w (p.2 - p.1)) * (f ⋆ reflect w) p.1)
      (volume.prod volume))
    (h₂ : ∀ x : ℝ, Integrable
      (fun p : ℝ × ℝ =>
        (f x * w (x - p.1)) * (f p.2 * w (p.2 - p.1)))
      (volume.prod volume))
    (h₃ : Integrable
      (fun p : ℝ × ℝ =>
        f p.1 * f (p.1 - p.2) * (w ⋆ reflect w) p.2)
      (volume.prod volume)) :
    ∫ z, ((f ⋆ reflect w) z)^2 =
      ∫ u, (f ⋆ reflect f) u * (w ⋆ reflect w) u := by
  have hInner (x y : ℝ) :
      (∫ z, (f x * w (x - z)) * (f y * w (y - z))) =
        f x * f y * (w ⋆ reflect w) (x - y) := by
    calc
      (∫ z, (f x * w (x - z)) * (f y * w (y - z))) =
          ∫ z, f x * f y * (w (x - z) * w (y - z)) := by
        apply integral_congr_ae
        filter_upwards [] with z
        ring
      _ = f x * f y * (∫ z, w (x - z) * w (y - z)) := by
        rw [integral_const_mul]
      _ = f x * f y * (∫ z, w (x - z) * w ((x - z) - (x - y))) := by
        congr 1
        apply integral_congr_ae
        filter_upwards [] with z
        congr 2
        ring
      _ = f x * f y * (∫ z, w z * w (z - (x - y))) := by
        rw [integral_sub_left_eq_self
          (fun z => w z * w (z - (x - y))) volume x]
      _ = f x * f y * (w ⋆ reflect w) (x - y) := by
        rw [convolution_reflect_apply]

  calc
    ∫ z, ((f ⋆ reflect w) z)^2 =
        ∫ z, ∫ x, (f x * w (x - z)) * (f ⋆ reflect w) z := by
      apply integral_congr_ae
      filter_upwards [] with z
      rw [pow_two]
      nth_rewrite 1 [convolution_reflect_apply]
      rw [integral_mul_const]
    _ = ∫ x, ∫ z, (f x * w (x - z)) * (f ⋆ reflect w) z := by
      exact integral_integral_swap h₁
    _ = ∫ x, ∫ z, ∫ y,
        (f x * w (x - z)) * (f y * w (y - z)) := by
      apply integral_congr_ae
      filter_upwards [] with x
      apply integral_congr_ae
      filter_upwards [] with z
      rw [convolution_reflect_apply, integral_const_mul]
    _ = ∫ x, ∫ y, ∫ z,
        (f x * w (x - z)) * (f y * w (y - z)) := by
      apply integral_congr_ae
      filter_upwards [] with x
      exact integral_integral_swap (h₂ x)
    _ = ∫ x, ∫ y, f x * f y * (w ⋆ reflect w) (x - y) := by
      apply integral_congr_ae
      filter_upwards [] with x
      apply integral_congr_ae
      filter_upwards [] with y
      exact hInner x y
    _ = ∫ x, ∫ u, f x * f (x - u) * (w ⋆ reflect w) u := by
      apply integral_congr_ae
      filter_upwards [] with x
      let F : ℝ → ℝ := fun u => f x * f u * (w ⋆ reflect w) (x - u)
      have h := integral_sub_left_eq_self F volume x
      dsimp [F] at h
      rw [← h]
      apply integral_congr_ae
      filter_upwards [] with u
      congr 2
      ring
    _ = ∫ u, ∫ x, f x * f (x - u) * (w ⋆ reflect w) u := by
      exact integral_integral_swap h₃
    _ = ∫ u, (f ⋆ reflect f) u * (w ⋆ reflect w) u := by
      apply integral_congr_ae
      filter_upwards [] with u
      rw [integral_mul_const, convolution_reflect_apply f f u]

/-- Ensemble-averaged form of the norm/autocorrelation identity.  The last
hypothesis is the single additional Fubini interchange between the ensemble
and the real line. -/
theorem expected_integral_convolution_reflect_sq
    {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [SFinite P] (f : ℝ → ℝ) (w : Ω → ℝ → ℝ)
    (h₁ : ∀ ω, Integrable
      (fun p : ℝ × ℝ =>
        (f p.2 * w ω (p.2 - p.1)) * (f ⋆ reflect (w ω)) p.1)
      (volume.prod volume))
    (h₂ : ∀ ω x, Integrable
      (fun p : ℝ × ℝ =>
        (f x * w ω (x - p.1)) * (f p.2 * w ω (p.2 - p.1)))
      (volume.prod volume))
    (h₃ : ∀ ω, Integrable
      (fun p : ℝ × ℝ =>
        f p.1 * f (p.1 - p.2) * (w ω ⋆ reflect (w ω)) p.2)
      (volume.prod volume))
    (h₄ : Integrable
      (fun p : Ω × ℝ => (f ⋆ reflect f) p.2 *
        (w p.1 ⋆ reflect (w p.1)) p.2)
      (P.prod volume)) :
    (∫ ω, (∫ z, ((f ⋆ reflect (w ω)) z)^2) ∂P) =
      ∫ u, (f ⋆ reflect f) u *
        (∫ ω, (w ω ⋆ reflect (w ω)) u ∂P) := by
  calc
    (∫ ω, (∫ z, ((f ⋆ reflect (w ω)) z)^2) ∂P) =
        ∫ ω, (∫ u, (f ⋆ reflect f) u *
          (w ω ⋆ reflect (w ω)) u) ∂P := by
      apply integral_congr_ae
      filter_upwards [] with ω
      exact integral_convolution_reflect_sq f (w ω) (h₁ ω) (h₂ ω) (h₃ ω)
    _ = ∫ u, ∫ ω, (f ⋆ reflect f) u *
          (w ω ⋆ reflect (w ω)) u ∂P := by
      exact integral_integral_swap h₄
    _ = ∫ u, (f ⋆ reflect f) u *
        (∫ ω, (w ω ⋆ reflect (w ω)) u ∂P) := by
      apply integral_congr_ae
      filter_upwards [] with u
      rw [integral_const_mul]

#print axioms convolution_reflect_apply
#print axioms integral_mul_convolution_eq_integral_convolution_reflect_mul
#print axioms integral_convolution_reflect_sq
#print axioms expected_integral_convolution_reflect_sq

end Repair
