-- SCRIPT: TheoremA.lean
/-
Theorem A: the exact Erdős–Turán window ledger, formalised in Lean 4.

  k^2 - N = BOUND - EDGE - LAG - INTERIOR

with  BOUND = (u-1)^2/u - N/u + k*T/u,  EDGE = T*V_edge/u^2,
      LAG = 2*T*Delta/u^2,  INTERIOR = T*V_int/u^2,  T = N+u-1.

Content of this file: the algebraic core.  The two double counts
  (i)  sum_t a_t = k*u                (each mark lies in u windows),
  (ii) sum_t a_t^2 = k*u + 2*P        (a pair at lag d < u lies in u-d windows)
are NOT reproved here (they are the Foundation lane's); they enter as explicit
hypotheses (h1), (h2), together with P + Delta = u(u-1)/2 and V_edge + V_int = V.
All numbers are rational: the identity is exact.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Card
import Mathlib.Data.Rat.Defs
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.LinearCombination
import Mathlib.Tactic.NormNum

namespace Erdos30
open Finset

/-- The Erdős–Turán / Lindström bound piece (the bound itself is this minus k^2). -/
def BOUND (k N u T : ℚ) : ℚ := (u - 1) ^ 2 / u - N / u + k * T / u

/-- The variance carried by the 2(u-1) windows sticking out past an end. -/
def EDGE (u T Vedge : ℚ) : ℚ := T * Vedge / u ^ 2

/-- The weight of the short lags that are never used. -/
def LAG (u T Delta : ℚ) : ℚ := 2 * T * Delta / u ^ 2

/-- The variance carried by the N-u+1 windows fully inside. -/
def INTERIOR (u T Vint : ℚ) : ℚ := T * Vint / u ^ 2

/-- Variance identity: the sum of squared deviations from the mean. -/
lemma sum_sq_sub_mean {ι : Type*} [Fintype ι] (a : ι → ℚ) (m : ℚ) :
    ∑ t, (a t - m) ^ 2 = (∑ t, (a t) ^ 2) - 2 * m * (∑ t, a t) + (Fintype.card ι : ℚ) * m ^ 2 := by
  have h : ∀ t, (a t - m) ^ 2 = (a t) ^ 2 - 2 * m * (a t) + m ^ 2 := by
    intro t; ring
  rw [Finset.sum_congr rfl (fun t _ => h t), Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum]
  simp only [Finset.sum_const, Finset.card_univ, nsmul_eq_mul]

/-- Bookkeeping: with T = N+u-1, T*(u-1) - N*u = (u-1)^2 - N. -/
lemma bookkeeping (N u T : ℚ) (hT : T = N + u - 1) :
    T * (u - 1) - N * u = (u - 1) ^ 2 - N := by
  rw [hT]; ring

/-- Step 3 of the ledger: the bubble variance in terms of the two double counts. -/
lemma variance_eq {ι : Type*} [Fintype ι] [Nonempty ι] (a : ι → ℚ) (k u T P : ℚ)
    (hcard : (Fintype.card ι : ℚ) = T)
    (h1 : ∑ t, a t = k * u) (h2 : ∑ t, (a t) ^ 2 = k * u + 2 * P) :
    ∑ t, (a t - k * u / T) ^ 2 = k * u + 2 * P - (k * u) ^ 2 / T := by
  have hT0 : T ≠ 0 := by
    rw [← hcard]
    have : 0 < Fintype.card ι := Fintype.card_pos
    exact_mod_cast this.ne'
  rw [sum_sq_sub_mean, h1, h2, hcard]
  field_simp
  ring

/-- The polynomial core: (k^2)*u^2 expressed through the ledger pieces. -/
lemma poly_core (k u T P Delta Vedge Vint : ℚ) (hT0 : T ≠ 0)
    (h3 : P + Delta = u * (u - 1) / 2)
    (hVe : Vedge + Vint = k * u + 2 * P - (k * u) ^ 2 / T) :
    k ^ 2 * u ^ 2 = k * T * u + T * (u - 1) * u - 2 * T * Delta - T * (Vedge + Vint) := by
  rw [hVe]
  field_simp
  linear_combination (2 * T) * h3

/-- **Theorem A** (the exact ledger identity). -/
theorem ledger_identity {ι : Type*} [Fintype ι] [Nonempty ι]
    (a : ι → ℚ) (k N u T P Delta Vedge Vint : ℚ)
    (hu : u ≠ 0) (hT : T = N + u - 1) (hcard : (Fintype.card ι : ℚ) = T)
    (h1 : ∑ t, a t = k * u) (h2 : ∑ t, (a t) ^ 2 = k * u + 2 * P)
    (h3 : P + Delta = u * (u - 1) / 2)
    (hV : Vedge + Vint = ∑ t, (a t - k * u / T) ^ 2) :
    k ^ 2 - N = BOUND k N u T - EDGE u T Vedge - LAG u T Delta - INTERIOR u T Vint := by
  have hT0 : T ≠ 0 := by
    rw [← hcard]
    have : 0 < Fintype.card ι := Fintype.card_pos
    exact_mod_cast this.ne'
  have hVe : Vedge + Vint = k * u + 2 * P - (k * u) ^ 2 / T := by
    rw [hV, variance_eq a k u T P hcard h1 h2]
  have hpoly := poly_core k u T P Delta Vedge Vint hT0 h3 hVe
  have hbook : T * (u - 1) - N * u = (u - 1) ^ 2 - N := bookkeeping N u T hT
  rw [BOUND, EDGE, LAG, INTERIOR]
  field_simp
  linear_combination hpoly + (u:ℚ) * hbook

/-! ## The campaign's five verified instances, machine-checked

The data (k, N, u, T, V_edge, Delta, V_int) are the exact values that
`verify_ledger.py` recomputes from the definitions in exact rational arithmetic;
each line below is the identity of Theorem A evaluated on one of them. -/

/-- A = {0,1,4} (Sidon), N = 5, u = 2, T = 6: EDGE = LAG = 0, V_int = 2, k^2-N = 4. -/
example : (3:ℚ)^2 - 5 = BOUND 3 5 2 6 - EDGE 2 6 0 - LAG 2 6 0 - INTERIOR 2 6 2 := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- A = {0,4,5,7,20}, N = 21, u = 5, T = 25: EDGE = LAG = 0, V_int = 20, k^2-N = 4. -/
example : (5:ℚ)^2 - 21 = BOUND 5 21 5 25 - EDGE 5 25 0 - LAG 5 25 0 - INTERIOR 5 25 20 := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- A = {0,4,5,17,19,25,28,35}, N = 36, u = 5, T = 40: EDGE = LAG = 0, V_int = 20, k^2-N = 28. -/
example : (8:ℚ)^2 - 36 = BOUND 8 36 5 40 - EDGE 5 40 0 - LAG 5 40 0 - INTERIOR 5 40 20 := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- A = {0,6,7,10,15,27,38,40,56}, N = 57, u = 7, T = 63: EDGE = LAG = 0, V_int = 42, k^2-N = 24. -/
example : (9:ℚ)^2 - 57 = BOUND 9 57 7 63 - EDGE 7 63 0 - LAG 7 63 0 - INTERIOR 7 63 42 := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- The m4 counterexample: A = {0,1,23,30,33,35,41,50,54}, N = 55, u = 14, T = 68,
V_edge = 2365/578, Delta = 0, V_int = 40713/578, i.e. EDGE = 2365/1666, INTERIOR = 40713/1666. -/
example : (9:ℚ)^2 - 55
    = BOUND 9 55 14 68 - EDGE 14 68 (2365/578) - LAG 14 68 0 - INTERIOR 14 68 (40713/578) := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- Non-vacuity: the shipped example A = {0,1,4} (Sidon, N = 5, u = 2, T = 6, k = 3,
P = 1, Delta = 0, V_edge = 0, V_int = 2) satisfies the ledger identity: 4 = 7 - 0 - 0 - 3. -/
example : (3 : ℚ) ^ 2 - 5 = BOUND 3 5 2 6 - EDGE 2 6 0 - LAG 2 6 0 - INTERIOR 2 6 2 := by
  norm_num [BOUND, EDGE, LAG, INTERIOR]

/-- **Theorem A, literal form**: the edge and interior variances are sums over the
disjoint Finsets of outer and interior window positions. -/
theorem ledger_identity_split {ι : Type*} [Fintype ι] [Nonempty ι] [DecidableEq ι]
    (e ei : Finset ι) (a : ι → ℚ) (k N u T P Delta : ℚ)
    (hu : u ≠ 0) (hT : T = N + u - 1) (hcard : (Fintype.card ι : ℚ) = T)
    (hdisj : Disjoint e ei) (hcover : e ∪ ei = univ)
    (h1 : ∑ t, a t = k * u) (h2 : ∑ t, (a t) ^ 2 = k * u + 2 * P)
    (h3 : P + Delta = u * (u - 1) / 2) :
    k ^ 2 - N = BOUND k N u T - EDGE u T (e.sum fun t => (a t - k * u / T) ^ 2)
      - LAG u T Delta - INTERIOR u T (ei.sum fun t => (a t - k * u / T) ^ 2) := by
  refine ledger_identity a k N u T P Delta _ _ hu hT hcard h1 h2 h3 ?_
  rw [← hcover, Finset.sum_union hdisj]


/-- **Erdős–Turán skeleton** (corollary): with the three pieces non-negative, dropping them
gives k^2 - N <= BOUND(u), i.e. the whole N^(1/4) error of the 1941 bound is
EDGE + LAG + INTERIOR. -/
theorem ledger_ineq {ι : Type*} [Fintype ι] [Nonempty ι]
    (a : ι → ℚ) (k N u T P Delta Vedge Vint : ℚ)
    (hu : u ≠ 0) (hT : T = N + u - 1) (hTn : 0 < T) (hcard : (Fintype.card ι : ℚ) = T)
    (h1 : ∑ t, a t = k * u) (h2 : ∑ t, (a t) ^ 2 = k * u + 2 * P)
    (h3 : P + Delta = u * (u - 1) / 2)
    (hV : Vedge + Vint = ∑ t, (a t - k * u / T) ^ 2)
    (hDe : 0 ≤ Delta) (hVe : 0 ≤ Vedge) (hVi : 0 ≤ Vint) :
    k ^ 2 - N ≤ BOUND k N u T := by
  have h := ledger_identity a k N u T P Delta Vedge Vint hu hT hcard h1 h2 h3 hV
  have hE : 0 ≤ EDGE u T Vedge :=
    div_nonneg (mul_nonneg hTn.le hVe) (sq_nonneg u)
  have hL : 0 ≤ LAG u T Delta :=
    div_nonneg (mul_nonneg (by linarith : (0:ℚ) ≤ 2 * T) hDe) (sq_nonneg u)
  have hI : 0 ≤ INTERIOR u T Vint :=
    div_nonneg (mul_nonneg hTn.le hVi) (sq_nonneg u)
  rw [h]
  linarith

#print axioms ledger_identity
#print axioms ledger_identity_split
#print axioms ledger_ineq

end Erdos30
