-- SCRIPT: SixPhase.lean
/-
  Erdős #30 — the SIX-PHASE THEOREM (Ordered-Differences dossier, Theorem 3):
  the algebraic core, formalised.

  Lane m13 / swarm smx8gvssk.  Prose companion: ../LANE_REPORT.md.

  The contradiction.  A stationary sequence of unit-modulus phases Z_0,...,Z_5
  whose off-diagonal autocorrelations all equal c forces the 6×6 Gram matrix
  H = (1-c)I + c·J to be positive semidefinite.  For Z_j = exp(3πi(S_j - j)) with
  S_j uniform on [j-1/2, j+1/2] one has c = -2/(3π); then the all-ones vector v
  gives vᵀHv = 6 + 30c = 6 - 20/π < 0.  Contradiction — so the five block laws
  forced by the shared pair capacity cannot all hold.

  Proved here in full:
    * each row of the m-phase Gram matrix sums to 1 + (m-1)c;
    * hence its all-ones quadratic form is m + m(m-1)c;
    * PSD ⟹ 0 ≤ m + m(m-1)c, i.e. c ≥ -1/(m-1): the refutation criterion;
    * c = -2/(3π) meets the criterion at m = 6 (from π < 10/3) and misses it at
      m = 5 (from 3 < π), so six phases is the least usable number at θ = 3/2.

  Not formalised here (audited in LANE_REPORT.md §3): the measure-theoretic part,
  i.e. the passage from the shared-capacity inequality (P1) to the five uniform
  laws law(S_r) = Unif[r-1/2, r+1/2].
-/
import Mathlib.Analysis.Real.Pi.Bounds
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Tactic

namespace Erdos30.SixPhase

open Matrix

/-- The `m × m` Gram matrix of `m` unit-modulus phases with constant off-diagonal
autocorrelation `c`: `1` on the diagonal, `c` elsewhere. -/
def phaseGram (m : ℕ) (c : ℝ) : Matrix (Fin m) (Fin m) ℝ := fun i j => if i = j then 1 else c

/-- Each row of the phase Gram matrix sums to `1 + (m-1)c`. -/
theorem phaseGram_rowSum (m : ℕ) (c : ℝ) (i : Fin m) :
    ∑ j : Fin m, phaseGram m c i j = 1 + ((m : ℝ) - 1) * c := by
  have key : ∀ j : Fin m, phaseGram m c i j = c + (if i = j then (1 - c) else 0) := by
    intro j
    unfold phaseGram
    by_cases h : i = j
    · rw [ite_eq_left h, ite_eq_left h]; ring
    · rw [ite_eq_right h, ite_eq_right h]; ring
  calc ∑ j : Fin m, phaseGram m c i j
      = ∑ j : Fin m, (c + (if i = j then (1 - c) else 0)) :=
        Finset.sum_congr rfl fun j _ => key j
    _ = 1 + ((m : ℝ) - 1) * c := by
        rw [Finset.sum_add_distrib, Finset.sum_const,
            Finset.sum_ite_eq Finset.univ i (fun _ => (1 - c))]
        simp only [Finset.mem_univ, ite_true, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        ring

/-- The all-ones vector is an eigenvector of the phase Gram matrix, with eigenvalue
`1 + (m-1)c`. -/
theorem phaseGram_mulVec_one (m : ℕ) (c : ℝ) :
    phaseGram m c *ᵥ (fun _ => (1 : ℝ)) = fun _ => 1 + ((m : ℝ) - 1) * c := by
  funext i
  simp only [mulVec, dotProduct, mul_one]
  exact phaseGram_rowSum m c i

/-- The all-ones quadratic form of the phase Gram matrix: `m + m(m-1)c`. -/
theorem phaseGram_form_one (m : ℕ) (c : ℝ) :
    (fun _ => (1 : ℝ)) ⬝ᵥ (phaseGram m c *ᵥ (fun _ => (1 : ℝ)))
      = (m : ℝ) + (m : ℝ) * ((m : ℝ) - 1) * c := by
  rw [phaseGram_mulVec_one]
  simp only [dotProduct, one_mul, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul]
  ring

/-- **The Gram obstruction.**  A positive semidefinite `m`-phase Gram matrix forces
`m + m(m-1)c ≥ 0`, i.e. `c ≥ -1/(m-1)`. -/
theorem phase_posSemidef_nonneg (m : ℕ) (c : ℝ) (h : (phaseGram m c).PosSemidef) :
    0 ≤ (m : ℝ) + (m : ℝ) * ((m : ℝ) - 1) * c := by
  have h1 := h.dotProduct_mulVec_nonneg (fun _ => (1 : ℝ))
  rwa [star_trivial, phaseGram_form_one] at h1

/-- Contrapositive form: if `m + m(m-1)c < 0` the Gram matrix is not PSD, so no
stationary phase process can have all off-diagonal autocorrelations equal to `c`. -/
theorem no_phases_of_negative (m : ℕ) (c : ℝ)
    (h : (m : ℝ) + (m : ℝ) * ((m : ℝ) - 1) * c < 0) : ¬ (phaseGram m c).PosSemidef :=
  fun hpsd => absurd (phase_posSemidef_nonneg m c hpsd) (not_le.mpr h)

/-! ### The numerical instance `c = -2/(3π)` -/

/-- `π < 10/3`. -/
theorem pi_lt_ten_thirds : Real.pi < 10 / 3 := by
  have := Real.pi_lt_d2
  linarith

/-- `1/5 < 2/(3π)`, i.e. `c = -2/(3π) < -1/5`. -/
theorem one_fifth_lt_two_over_three_pi : (1 : ℝ) / 5 < 2 / (3 * Real.pi) := by
  have hp : (0:ℝ) < 3 * Real.pi := by have := Real.pi_pos; linarith
  rw [div_lt_div_iff₀ (by norm_num : (0:ℝ) < 5) hp]
  nlinarith [pi_lt_ten_thirds]

/-- The six-phase criterion: `c = -2/(3π) < -1/5`. -/
theorem six_phase_criterion : -(2 / (3 * Real.pi)) < -(1 / 5) := by
  have := one_fifth_lt_two_over_three_pi
  linarith

/-- `6 - 20/π < 0`, the six-phase quadratic contradiction. -/
theorem six_phase_form_negative :
    (6 : ℝ) + 6 * ((6 : ℝ) - 1) * (-(2 / (3 * Real.pi))) < 0 := by
  have hp := Real.pi_pos
  have h : (6 : ℝ) + 6 * ((6 : ℝ) - 1) * (-(2 / (3 * Real.pi))) = 6 - 20 / Real.pi := by
    field_simp
    ring
  rw [h, show (6 : ℝ) - 20 / Real.pi = (6 * Real.pi - 20) / Real.pi by field_simp]
  apply div_neg_of_neg_of_pos
  · nlinarith [pi_lt_ten_thirds]
  · exact hp

/-- **Six phases refute**: the stationary six-phase Gram matrix with every
off-diagonal autocorrelation `-2/(3π)` is not positive semidefinite. -/
theorem six_phase_not_posSemidef :
    ¬ (phaseGram 6 (-(2 / (3 * Real.pi)))).PosSemidef :=
  no_phases_of_negative 6 _ six_phase_form_negative

/-- **Five phases do not refute** at this phase: that would need `2/(3π) > 1/4`,
i.e. `π < 8/3`, which fails since `3 < π`.  So at `θ = 3/2` the dossier's use of
exactly six phases is minimal. -/
theorem five_phase_criterion_fails : ¬ (-(2 / (3 * Real.pi)) < -(1 / 4)) := by
  have h3 := Real.pi_gt_three
  have hp : (0:ℝ) < 3 * Real.pi := by have := Real.pi_pos; linarith
  intro hlt
  have hq : (1:ℝ) / 4 < 2 / (3 * Real.pi) := by linarith
  rw [div_lt_div_iff₀ (by norm_num : (0:ℝ) < 4) hp] at hq
  nlinarith [Real.pi_gt_three]

#print axioms phaseGram_rowSum
#print axioms phaseGram_mulVec_one
#print axioms phaseGram_form_one
#print axioms phase_posSemidef_nonneg
#print axioms no_phases_of_negative
#print axioms pi_lt_ten_thirds
#print axioms one_fifth_lt_two_over_three_pi
#print axioms six_phase_criterion
#print axioms six_phase_form_negative
#print axioms six_phase_not_posSemidef
#print axioms five_phase_criterion_fails

end Erdos30.SixPhase
