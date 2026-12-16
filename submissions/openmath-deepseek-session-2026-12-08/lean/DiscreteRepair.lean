import Mathlib

/-!
# A finite cyclic analogue of the reviewer’s repair

This file is deliberately a *discrete model*, not a proof of the continuous
Theorem 6.1. Functions are real-valued functions on a finite additive
commutative group. Convolution, reflection, correlation, energy and pairing
are defined by finite sums. There are no measure-theoretic or probabilistic
assumptions hidden in the notation.
-/

open scoped BigOperators

namespace DiscreteRepair

variable {G : Type*} [Fintype G] [AddCommGroup G] [DecidableEq G]

/-- Reflection of a function on the group. -/
def reflect (f : G → ℝ) : G → ℝ := fun x => f (-x)

/-- Cyclic convolution. -/
def conv (f g : G → ℝ) : G → ℝ := fun x => ∑ y, f y * g (x - y)

/-- Cross-correlation, equal to convolution with the reflected second function. -/
def corr (f w : G → ℝ) : G → ℝ := conv f (reflect w)

/-- Autocorrelation. -/
def auto (f : G → ℝ) : G → ℝ := corr f f

/-- Squared Euclidean norm in the finite model. -/
def energy (f : G → ℝ) : ℝ := ∑ x, (f x) ^ 2

/-- Pairing of two functions in the finite model. -/
def pairing (a K : G → ℝ) : ℝ := ∑ x, a x * K x

@[simp] lemma corr_apply (f w : G → ℝ) (x : G) :
    corr f w x = ∑ y, f y * w (y - x) := by
  simp [corr, conv, reflect, neg_sub]

@[simp] lemma auto_apply (f : G → ℝ) (x : G) :
    auto f x = ∑ y, f y * f (y - x) := by
  exact corr_apply f f x

/-- STEP 1 in the finite cyclic model. -/
theorem auto_mono {f₀ f : G → ℝ}
    (hf₀ : ∀ x, 0 ≤ f₀ x) (hle : ∀ x, f₀ x ≤ f x) (x : G) :
    auto f₀ x ≤ auto f x := by
  rw [auto_apply, auto_apply]
  apply Finset.sum_le_sum
  intro y _hy
  exact mul_le_mul (hle y) (hle (y - x)) (hf₀ (y - x))
    ((hf₀ y).trans (hle y))

/-- Monotonicity of the pairing with a nonnegative second factor. -/
theorem pairing_mono_left {a b K : G → ℝ}
    (hK : ∀ x, 0 ≤ K x) (hab : ∀ x, a x ≤ b x) :
    pairing a K ≤ pairing b K := by
  unfold pairing
  apply Finset.sum_le_sum
  intro x _hx
  exact mul_le_mul_of_nonneg_right (hab x) (hK x)

/-- STEP 2's comparison in the finite model, at the level of pairings. -/
theorem pairing_auto_le {f₀ f K : G → ℝ}
    (hf₀ : ∀ x, 0 ≤ f₀ x) (hle : ∀ x, f₀ x ≤ f x)
    (hK : ∀ x, 0 ≤ K x) :
    pairing (auto f₀) K ≤ pairing (auto f) K :=
  pairing_mono_left hK (auto_mono hf₀ hle)

/-- A common reindexed form of the two sides of the energy identity. -/
def tripleEnergy (f w : G → ℝ) : ℝ :=
  ∑ a, ∑ b, ∑ c, f a * f b * w c * w (b - a + c)

/-- Expanding and reindexing gives the energy side of the Parseval identity. -/
lemma energy_corr_eq_triple (f w : G → ℝ) :
    energy (corr f w) = tripleEnergy f w := by
  calc
    energy (corr f w) = ∑ z, ∑ a, ∑ b,
        f a * w (a - z) * (f b * w (b - z)) := by
      simp only [energy, corr_apply, pow_two, Finset.sum_mul, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro z _hz
      rw [Finset.sum_comm]
    _ = ∑ a, ∑ z, ∑ b,
        f a * w (a - z) * (f b * w (b - z)) := by
      rw [Finset.sum_comm]
    _ = ∑ a, ∑ b, ∑ z,
        f a * w (a - z) * (f b * w (b - z)) := by
      apply Finset.sum_congr rfl
      intro a _ha
      rw [Finset.sum_comm]
    _ = ∑ a, ∑ b, ∑ z,
        (fun c => f a * f b * w c * w (b - a + c)) ((Equiv.subLeft a) z) := by
      apply Finset.sum_congr rfl
      intro a _ha
      apply Finset.sum_congr rfl
      intro b _hb
      apply Finset.sum_congr rfl
      intro z _hz
      have hidx : b - a + (a - z) = b - z := by abel
      change f a * w (a - z) * (f b * w (b - z)) =
        f a * f b * w (a - z) * w (b - a + (a - z))
      rw [hidx]
      ring
    _ = tripleEnergy f w := by
      unfold tripleEnergy
      apply Finset.sum_congr rfl
      intro a _ha
      apply Finset.sum_congr rfl
      intro b _hb
      exact (Equiv.subLeft a).sum_comp
        (fun c => f a * f b * w c * w (b - a + c))

/-- Expanding and reindexing gives the autocorrelation-pairing side. -/
lemma pairing_auto_eq_triple (f w : G → ℝ) :
    pairing (auto f) (auto w) = tripleEnergy f w := by
  calc
    pairing (auto f) (auto w) = ∑ x, ∑ a, ∑ c,
        (f a * f (a - x)) * (w c * w (c - x)) := by
      simp only [pairing, auto_apply, Finset.sum_mul, Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro x _hx
      rw [Finset.sum_comm]
    _ = ∑ a, ∑ x, ∑ c,
        (f a * f (a - x)) * (w c * w (c - x)) := by
      rw [Finset.sum_comm]
    _ = ∑ a, ∑ x,
        (fun b => ∑ c, f a * f b * w c * w (b - a + c)) ((Equiv.subLeft a) x) := by
      apply Finset.sum_congr rfl
      intro a _ha
      apply Finset.sum_congr rfl
      intro x _hx
      apply Finset.sum_congr rfl
      intro c _hc
      have hidx : a - x - a + c = c - x := by abel
      change f a * f (a - x) * (w c * w (c - x)) =
        f a * f (a - x) * w c * w (a - x - a + c)
      rw [hidx]
      ring
    _ = tripleEnergy f w := by
      unfold tripleEnergy
      apply Finset.sum_congr rfl
      intro a _ha
      exact (Equiv.subLeft a).sum_comp
        (fun b => ∑ c, f a * f b * w c * w (b - a + c))

/-- The finite cyclic Parseval identity for correlation and autocorrelation. -/
theorem energy_corr (f w : G → ℝ) :
    energy (corr f w) = pairing (auto f) (auto w) := by
  rw [energy_corr_eq_triple, pairing_auto_eq_triple]

/-- The finite-sum adjoint identity used to rewrite the Step 3 pairing. -/
theorem pairing_conv_eq_pairing_corr (f w t : G → ℝ) :
    pairing f (conv w t) = pairing (corr f w) t := by
  calc
    pairing f (conv w t) = ∑ x, ∑ y, f x * (w y * t (x - y)) := by
      simp only [pairing, conv, Finset.mul_sum]
    _ = ∑ x, ∑ y,
        (fun z => f x * (w (x - z) * t z)) ((Equiv.subLeft x) y) := by
      apply Finset.sum_congr rfl
      intro x _hx
      apply Finset.sum_congr rfl
      intro y _hy
      have hidx : x - (x - y) = y := by abel
      change f x * (w y * t (x - y)) = f x * (w (x - (x - y)) * t (x - y))
      rw [hidx]
    _ = ∑ x, ∑ z, f x * (w (x - z) * t z) := by
      apply Finset.sum_congr rfl
      intro x _hx
      exact (Equiv.subLeft x).sum_comp (fun z => f x * (w (x - z) * t z))
    _ = ∑ z, ∑ x, f x * (w (x - z) * t z) := by
      rw [Finset.sum_comm]
    _ = pairing (corr f w) t := by
      simp only [pairing, corr_apply, Finset.sum_mul]
      apply Finset.sum_congr rfl
      intro z _hz
      apply Finset.sum_congr rfl
      intro x _hx
      ring

lemma energy_nonneg (f : G → ℝ) : 0 ≤ energy f := by
  unfold energy
  exact Finset.sum_nonneg (fun x _hx => sq_nonneg (f x))

/-- Ordinary finite-dimensional Cauchy--Schwarz in the model's notation. -/
theorem pairing_sq_le_energy_mul_energy (a b : G → ℝ) :
    pairing a b ^ 2 ≤ energy a * energy b := by
  simpa only [pairing, energy, Finset.sum_const_zero] using
    (Finset.sum_mul_sq_le_sq_mul_sq Finset.univ a b)

/-- The Step 3 + Cauchy--Schwarz interface, with the lower pairing kept explicit.

No support or plateau argument for `hcross` is asserted here.
-/
theorem sq_le_energy_mul_of_pairing_lower {f₀ w t : G → ℝ} {μ A : ℝ}
    (hμ : 0 ≤ μ) (hcross : μ ≤ pairing f₀ (conv w t))
    (ht : energy t ≤ A) :
    μ ^ 2 ≤ energy (corr f₀ w) * A := by
  have hcross' : μ ≤ pairing (corr f₀ w) t := by
    rwa [← pairing_conv_eq_pairing_corr]
  have hsquare : μ ^ 2 ≤ pairing (corr f₀ w) t ^ 2 :=
    pow_le_pow_left₀ hμ hcross' 2
  calc
    μ ^ 2 ≤ pairing (corr f₀ w) t ^ 2 := hsquare
    _ ≤ energy (corr f₀ w) * energy t := pairing_sq_le_energy_mul_energy _ _
    _ ≤ energy (corr f₀ w) * A :=
      mul_le_mul_of_nonneg_left ht (energy_nonneg _)

/-- A finite weighted ensemble. No normalization is needed for the algebraic identities. -/
def expected {Ω : Type*} [Fintype Ω] (ρ : Ω → ℝ) (F : Ω → ℝ) : ℝ :=
  ∑ ω, ρ ω * F ω

/-- The ensemble autocorrelation kernel `K = E[w*w~]`. -/
def meanAuto {Ω : Type*} [Fintype Ω] (ρ : Ω → ℝ) (w : Ω → G → ℝ) : G → ℝ :=
  fun x => expected ρ (fun ω => auto (w ω) x)

/-- Taking expectations preserves the proved energy--autocorrelation identity. -/
theorem expected_energy_corr {Ω : Type*} [Fintype Ω]
    (ρ : Ω → ℝ) (w : Ω → G → ℝ) (f : G → ℝ) :
    expected ρ (fun ω => energy (corr f (w ω))) =
      pairing (auto f) (meanAuto ρ w) := by
  simp only [expected, meanAuto, pairing, energy_corr, Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _hx
  apply Finset.sum_congr rfl
  intro ω _hω
  ring

/-- STEP 2 for a finite weighted ensemble, including truncation and the WT `(v)` sign. -/
theorem expected_energy_mono {Ω : Type*} [Fintype Ω]
    {ρ : Ω → ℝ} {w : Ω → G → ℝ} {f₀ f : G → ℝ}
    (hf₀ : ∀ x, 0 ≤ f₀ x) (hle : ∀ x, f₀ x ≤ f x)
    (hK : ∀ x, 0 ≤ meanAuto ρ w x) :
    expected ρ (fun ω => energy (corr f₀ (w ω))) ≤
      expected ρ (fun ω => energy (corr f (w ω))) := by
  calc
    expected ρ (fun ω => energy (corr f₀ (w ω))) =
        pairing (auto f₀) (meanAuto ρ w) := expected_energy_corr ρ w f₀
    _ ≤ pairing (auto f) (meanAuto ρ w) := pairing_auto_le hf₀ hle hK
    _ = expected ρ (fun ω => energy (corr f (w ω))) :=
      (expected_energy_corr ρ w f).symm

/-- Restriction to a finite set, the discrete analogue of multiplication by `1_I`. -/
def truncate (S : Finset G) (f : G → ℝ) : G → ℝ := fun x =>
  if x ∈ S then f x else 0

lemma truncate_nonneg {S : Finset G} {f : G → ℝ} (hf : ∀ x, 0 ≤ f x) :
    ∀ x, 0 ≤ truncate S f x := by
  intro x
  simp only [truncate]
  split_ifs
  · exact hf x
  · exact le_rfl

lemma truncate_le {S : Finset G} {f : G → ℝ} (hf : ∀ x, 0 ≤ f x) :
    ∀ x, truncate S f x ≤ f x := by
  intro x
  simp only [truncate]
  split_ifs
  · exact le_rfl
  · exact hf x

/-- STEP 1 specialised to `f₀ = f * 1_S` in the finite model. -/
theorem auto_truncate_le {S : Finset G} {f : G → ℝ}
    (hf : ∀ x, 0 ≤ f x) (x : G) :
    auto (truncate S f) x ≤ auto f x :=
  auto_mono (truncate_nonneg hf) (truncate_le hf) x

/-- STEP 2 specialised to the truncation `f₀ = f * 1_S`. -/
theorem expected_energy_truncate_mono {Ω : Type*} [Fintype Ω]
    {ρ : Ω → ℝ} {w : Ω → G → ℝ} {S : Finset G} {f : G → ℝ}
    (hf : ∀ x, 0 ≤ f x) (hK : ∀ x, 0 ≤ meanAuto ρ w x) :
    expected ρ (fun ω => energy (corr (truncate S f) (w ω))) ≤
      expected ρ (fun ω => energy (corr f (w ω))) :=
  expected_energy_mono (truncate_nonneg hf) (truncate_le hf) hK

/-- Abstract two-factor AM–GM consequence; no analytic hypothesis occurs here. -/
theorem two_mul_le_add_of_sq_le_mul {x y m : ℝ}
    (hx : 0 < x) (hy : 0 < y) (hm : 0 ≤ m) (hsq : m ^ 2 ≤ x * y) :
    2 * m ≤ x + y := by
  have hsqrt : m ≤ Real.sqrt (x * y) := by
    rw [show m = Real.sqrt (m ^ 2) by rw [Real.sqrt_sq hm]]
    exact Real.sqrt_le_sqrt hsq
  have hmul : Real.sqrt (x * y) = Real.sqrt x * Real.sqrt y := by
    rw [Real.sqrt_mul hx.le]
  have hgm : 2 * (Real.sqrt x * Real.sqrt y) ≤ x + y := by
    have hx' : Real.sqrt x ^ 2 = x := Real.sq_sqrt hx.le
    have hy' : Real.sqrt y ^ 2 = y := Real.sq_sqrt hy.le
    nlinarith [sq_nonneg (Real.sqrt x - Real.sqrt y)]
  rw [hmul] at hsqrt
  linarith

/-- The exact requested arithmetic instantiation. -/
theorem alpha_add_beta_ge {α β μ ν σ : ℝ}
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hsq : μ ^ 2 ≤ (ν + β) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  have h := two_mul_le_add_of_sq_le_mul hνβ hσα hμ hsq
  linarith

/-- The complete conditional chain in the finite model.

`hsq` is the named Step 3/Cauchy--Schwarz interface. `hbound` is the model's
version of hypothesis `(ii)`; `hK` is precisely WT `(v)`. Steps 1 and 2 and
the arithmetic after these inputs are proved, not assumed.
-/
theorem repaired_bound_of_sq_interface {Ω : Type*} [Fintype Ω]
    {ρ : Ω → ℝ} {w : Ω → G → ℝ} {f₀ f : G → ℝ}
    {α β μ ν σ : ℝ}
    (hf₀ : ∀ x, 0 ≤ f₀ x) (hle : ∀ x, f₀ x ≤ f x)
    (hK : ∀ x, 0 ≤ meanAuto ρ w x)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hbound : expected ρ (fun ω => energy (corr f (w ω))) ≤ ν + β)
    (hsq : μ ^ 2 ≤
      expected ρ (fun ω => energy (corr f₀ (w ω))) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  apply alpha_add_beta_ge hνβ hσα hμ
  have henergy : expected ρ (fun ω => energy (corr f₀ (w ω))) ≤ ν + β :=
    (expected_energy_mono hf₀ hle hK).trans hbound
  exact hsq.trans (mul_le_mul_of_nonneg_right henergy hσα.le)

/-- The same chain with hypothesis `(ii)` and the ensemble norm bound kept separate. -/
theorem repaired_bound_of_separate_energy_bounds {Ω : Type*} [Fintype Ω]
    {ρ : Ω → ℝ} {w : Ω → G → ℝ} {f₀ f : G → ℝ}
    {α β μ ν σ : ℝ}
    (hf₀ : ∀ x, 0 ≤ f₀ x) (hle : ∀ x, f₀ x ≤ f x)
    (hK : ∀ x, 0 ≤ meanAuto ρ w x)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hii : expected ρ (fun ω => energy (corr f (w ω))) ≤
      ν + expected ρ (fun ω => energy (w ω)))
    (hw : expected ρ (fun ω => energy (w ω)) ≤ β)
    (hsq : μ ^ 2 ≤
      expected ρ (fun ω => energy (corr f₀ (w ω))) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β := by
  apply repaired_bound_of_sq_interface hf₀ hle hK hνβ hσα hμ _ hsq
  exact hii.trans (by linarith)

/-- The chained theorem specialised to truncation by a finite set. -/
theorem repaired_bound_truncate_of_sq_interface {Ω : Type*} [Fintype Ω]
    {ρ : Ω → ℝ} {w : Ω → G → ℝ} {S : Finset G} {f : G → ℝ}
    {α β μ ν σ : ℝ}
    (hf : ∀ x, 0 ≤ f x) (hK : ∀ x, 0 ≤ meanAuto ρ w x)
    (hνβ : 0 < ν + β) (hσα : 0 < σ + α) (hμ : 0 ≤ μ)
    (hbound : expected ρ (fun ω => energy (corr f (w ω))) ≤ ν + β)
    (hsq : μ ^ 2 ≤
      expected ρ (fun ω => energy (corr (truncate S f) (w ω))) * (σ + α)) :
    2 * μ - ν - σ ≤ α + β :=
  repaired_bound_of_sq_interface (truncate_nonneg hf) (truncate_le hf)
    hK hνβ hσα hμ hbound hsq

end DiscreteRepair

#print axioms DiscreteRepair.corr_apply
#print axioms DiscreteRepair.auto_apply
#print axioms DiscreteRepair.auto_mono
#print axioms DiscreteRepair.pairing_mono_left
#print axioms DiscreteRepair.pairing_auto_le
#print axioms DiscreteRepair.energy_corr_eq_triple
#print axioms DiscreteRepair.pairing_auto_eq_triple
#print axioms DiscreteRepair.energy_corr
#print axioms DiscreteRepair.pairing_conv_eq_pairing_corr
#print axioms DiscreteRepair.energy_nonneg
#print axioms DiscreteRepair.pairing_sq_le_energy_mul_energy
#print axioms DiscreteRepair.sq_le_energy_mul_of_pairing_lower
#print axioms DiscreteRepair.expected_energy_corr
#print axioms DiscreteRepair.expected_energy_mono
#print axioms DiscreteRepair.truncate_nonneg
#print axioms DiscreteRepair.truncate_le
#print axioms DiscreteRepair.auto_truncate_le
#print axioms DiscreteRepair.expected_energy_truncate_mono
#print axioms DiscreteRepair.two_mul_le_add_of_sq_le_mul
#print axioms DiscreteRepair.alpha_add_beta_ge
#print axioms DiscreteRepair.repaired_bound_of_sq_interface
#print axioms DiscreteRepair.repaired_bound_of_separate_energy_bounds
#print axioms DiscreteRepair.repaired_bound_truncate_of_sq_interface
