-- SCRIPT: FlatSpectra.lean
import Mathlib

/-!
# Lane m16 (direction 14): the two formal cores of Singer-dilate blindness.
-/

open Finset

/-- The nontrivial geometric sum over the `N`-th roots of unity vanishes.  This is the
only non-bookkeeping step in `|F_D(ξ)|² = Σ_{d,e} ζ^{(d-e)ξ} = k + Σ_{t≠0} Λ(t)ζ^{tξ} = k - λ`. -/
theorem flat_spectra_core {N : ℕ} {ζ : ℂ} (hζ : ζ ^ N = 1) (h1 : ζ ≠ 1) :
    (Finset.range N).sum (fun i => ζ ^ i) = 0 := by
  have h := geom_sum_eq h1 N
  rw [hζ, sub_self, zero_div] at h
  exact h

/-- Vanishing for a power, needing only that the power is a non-trivial `N`-th root. -/
theorem flat_spectra_core_pow {N ξ : ℕ} {ζ : ℂ} (hζ : ζ ^ N = 1) (h1 : ζ ^ ξ ≠ 1) :
    (Finset.range N).sum (fun i => (ζ ^ ξ) ^ i) = 0 := by
  refine flat_spectra_core ?_ h1
  rw [← pow_mul, mul_comm ξ N, pow_mul, hζ, one_pow]

section DiffCount

variable {N : ℕ} [NeZero N]

/-- Number of ordered pairs `(a,b) ∈ D × D` with `a - b = t`. -/
def diffCount (D : Finset (ZMod N)) (t : ZMod N) : ℕ :=
  (((D ×ˢ D).filter (fun p => p.1 - p.2 = t))).card

/-- Dilation by a unit moves the difference multiset: the difference-`t` count of the dilated
set is the difference-`u⁻¹t` count of the original set. -/
theorem diffCount_dilate (u : (ZMod N)ˣ) (D : Finset (ZMod N)) (t : ZMod N) :
    diffCount (D.image (fun x => (u : ZMod N) * x)) t =
      diffCount D ((u⁻¹ : (ZMod N)ˣ) * t) := by
  have hinj : Function.Injective (fun x : ZMod N => (u : ZMod N) * x) := by
    intro a b hab
    have h := congrArg (fun y => ((u⁻¹ : (ZMod N)ˣ) : ZMod N) * y) hab
    simpa [mul_assoc] using h
  have hu : ((u : ZMod N)) * ((u⁻¹ : (ZMod N)ˣ) : ZMod N) = 1 := by simp
  unfold diffCount
  refine (Finset.card_bij
    (fun p (_ : p ∈ ((D ×ˢ D).filter (fun p => p.1 - p.2 = (u⁻¹ : (ZMod N)ˣ) * t))) =>
      ((u : ZMod N) * p.1, (u : ZMod N) * p.2)) ?_ ?_ ?_).symm
  · rintro ⟨a, b⟩ hp
    simp only [Finset.mem_filter, Finset.mem_product] at hp ⊢
    obtain ⟨⟨ha, hb⟩, hab⟩ := hp
    exact ⟨⟨Finset.mem_image_of_mem _ ha, Finset.mem_image_of_mem _ hb⟩, by
      show (u : ZMod N) * a - (u : ZMod N) * b = t
      rw [← mul_sub, hab, ← mul_assoc, hu, one_mul]⟩
  · rintro ⟨a, b⟩ _ ⟨a', b'⟩ _ h
    simp only [Prod.mk.injEq] at h
    exact Prod.ext (hinj h.1) (hinj h.2)
  · rintro ⟨x, y⟩ hq
    simp only [Finset.mem_filter, Finset.mem_product, Finset.mem_image] at hq
    obtain ⟨⟨⟨a, ha, rfl⟩, ⟨b, hb, rfl⟩⟩, hab⟩ := hq
    refine ⟨(a, b), ?_, rfl⟩
    simp only [Finset.mem_filter, Finset.mem_product]
    refine ⟨⟨ha, hb⟩, ?_⟩
    have h2 : (u : ZMod N) * a - (u : ZMod N) * b = t := hab
    have h3 : (u : ZMod N) * (a - b) = t := by rw [mul_sub]; exact h2
    have h4 := congrArg (fun y => ((u⁻¹ : (ZMod N)ˣ) : ZMod N) * y) h3
    simpa [mul_assoc] using h4

/-- Planarity is preserved by dilation: this is the first clause of the paper's Corollary 8,
proved from `diffCount_dilate` rather than from flatness. -/
theorem planar_dilate (u : (ZMod N)ˣ) (D : Finset (ZMod N))
    (h : ∀ t : ZMod N, t ≠ 0 → diffCount D t = 1) :
    ∀ t : ZMod N, t ≠ 0 → diffCount (D.image (fun x => (u : ZMod N) * x)) t = 1 := by
  intro t ht
  rw [diffCount_dilate]
  refine h _ ?_
  intro hc
  apply ht
  have h1 : ((u : (ZMod N)ˣ) : ZMod N) * ((u⁻¹ : (ZMod N)ˣ) * t) = t := by
    rw [← mul_assoc, Units.mul_inv, one_mul]
  rw [← h1, hc, mul_zero]

#print axioms flat_spectra_core
#print axioms flat_spectra_core_pow
#print axioms diffCount_dilate
#print axioms planar_dilate

end DiffCount
