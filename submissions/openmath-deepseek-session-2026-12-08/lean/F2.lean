/-
  F2 — THE TWELVE-MARK EXTREMAL WITNESS.

  The set  A = {0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85}  is the standard Golomb
  ruler of order 12 and length 85, and — the point of the "extremal witness" — its 66
  positive differences cover every integer 1..47 and miss 48.  (Optimality of the length
  85 among all twelve-mark rulers is a classical fact and is *not* proved here.)

  Everything below is a *decidable* proposition about explicit lists, discharged by
  `decide`.  No `native_decide`, no `sorry`, no new axiom: the kernel itself runs the
  computation (66-element `List.Nodup`, and 12^4 index tuples for the Sidon statement).

  `set_option maxRecDepth` is only needed because the default elaborator/kernel
  recursion budget (1000) is smaller than the depth of the `Finset` computations;
  it changes no logic.
-/
import Mathlib

set_option maxRecDepth 1000000

namespace F2

/-! ## The witness and the difference list -/

/-- The twelve marks. -/
def A : List Nat := [0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76, 85]

/-- The eleven marks obtained from `A` by dropping the last one. -/
def A11 : List Nat := [0, 2, 6, 24, 29, 40, 43, 55, 68, 75, 76]

/-- `diffsFrom l` lists `b - a` for every pair `a` before `b` in `l`
(in the order in which the marks occur). -/
def diffsFrom : List Nat → List Nat
  | [] => []
  | a :: t => t.map (fun b => b - a) ++ diffsFrom t

/-- The list of positive differences of a list of marks. -/
def diffs (l : List Nat) : List Nat := diffsFrom l

/-- The difference set of `A`, as a `Finset`. -/
def D : Finset Nat := (diffs A).toFinset

/-- The same difference set, computed instead as a `Finset` comprehension,
`{b - a | a ∈ A, b ∈ A, a < b}`.  Two independent computations of the same set. -/
def Dset : Finset Nat :=
  A.toFinset.biUnion fun a => (A.toFinset.filter (fun b => a < b)).image (fun b => b - a)

/-- The expected difference set: all of `1..47`, plus nineteen values in `49..85`. -/
def E : Finset Nat :=
  Finset.Icc 1 47 ∪
    {49, 51, 52, 53, 55, 56, 61, 62, 66, 68, 69, 70, 73, 74, 75, 76, 79, 83, 85}

/-- The perturbed twelve-mark set `A11 ++ [84]`, used by `control_perturbed`. -/
def A12 : List Nat := A11 ++ [84]

/-! ## (i) `A` has twelve elements -/

theorem A_nodup : A.Nodup := by decide

theorem A_length : A.length = 12 := by decide

theorem A_card : A.toFinset.card = 12 := by decide

/-! ## (ii) the 66 positive differences are pairwise distinct -/

/-- There are `12 * 11 / 2 = 66` of them. -/
theorem diffs_length : (diffs A).length = 66 := by decide

theorem choose_two : Nat.choose 12 2 = 66 := by decide

/-- Pairwise distinct. -/
theorem diffs_nodup : (diffs A).Nodup := by decide

/-- Hence the difference *set* has 66 elements. -/
theorem D_card : D.card = 66 := by
  rw [D, List.toFinset_card_of_nodup diffs_nodup, diffs_length]

/-- The two independent computations of the difference set agree:
the recursive difference list really is `{b - a | a ∈ A, b ∈ A, a < b}`. -/
theorem D_eq_Dset : D = Dset := by decide

/-- The complete computation: the difference set is `1..47` together with the
nineteen listed values.  In particular only nineteen of the 66 differences exceed 47. -/
theorem D_eq_E : D = E := by decide

/-- Cross-check of the enumeration: the expected set also has 66 elements. -/
theorem E_card : E.card = 66 := by decide

/-- A second, `Bool`-level computation of the coverage: the list of booleans
`"n + 1 ∈ D"` for `n = 0, …, 46` is all `true`. -/
theorem covers_bool : (List.range 47).all (fun n => decide (n + 1 ∈ D)) = true := by decide

/-! ## (iii) every integer `1..47` occurs -/

theorem covers : ∀ n, 1 ≤ n → n ≤ 47 → n ∈ D := by decide

/-- The same, derived from the `Bool`-level `covers_bool` rather than by deciding the
`Prop` directly.  (`List.all_eq_true` bridges `Bool` to `Prop`.) -/
theorem covers' : ∀ n, 1 ≤ n → n ≤ 47 → n ∈ D := by
  intro n h1 h2
  have hall := List.all_eq_true.mp covers_bool
  have hlt : n - 1 < 47 := by omega
  have h := hall (n - 1) (List.mem_range.mpr hlt)
  have h' : decide (n ∈ D) = true := by rwa [Nat.sub_add_cancel h1] at h
  exact of_decide_eq_true h'

/-- Restated with `Finset`. -/
theorem Icc_subset : Finset.Icc 1 47 ⊆ D := by decide

/-! ## (iv) `48` does not occur -/

theorem forty_eight : (48 : Nat) ∉ D := by decide

/-- Sharpness: `1..48` is not covered. -/
theorem not_covers_48 : ¬ (∀ n, 1 ≤ n → n ≤ 48 → n ∈ D) := by decide

/-- The exact content of (iii)+(iv) together: `48` is the *least* positive integer that is
not a difference of `A`. -/
theorem least_missing : (48 : Nat) ∉ D ∧ ∀ n, 1 ≤ n → n < 48 → n ∈ D :=
  ⟨forty_eight, fun n h1 h2 => covers n h1 (by omega)⟩

/-! ## Supporting facts: positivity, span, and the index form of the Golomb property -/

/-- Every difference is positive (the marks are increasing). -/
theorem diffs_pos : ∀ d ∈ D, 1 ≤ d := by decide

/-- Every difference is at most the span `85 - 0`. -/
theorem diffs_le_span : ∀ d ∈ D, d ≤ 85 := by decide

theorem span_is_a_difference : (85 : Nat) ∈ D := by decide

/-- The Golomb (Sidon) property in index form: equal differences of two pairs of marks
force the pairs of indices to be equal. -/
theorem sidon :
    ∀ i j k l : Fin 12, i < j → k < l →
      A.get j - A.get i = A.get l - A.get k → i = k ∧ j = l := by decide

/-- The witness is rigid in its last mark: among the sixteen twelve-mark sets that agree
with `A` on the first eleven marks and place the twelfth in `80..95`, only `v = 85`
gives 66 distinct differences covering `1..47`. -/
theorem last_mark_rigid :
    ∀ v : Fin 16,
      (diffs (A11 ++ [80 + (v : Nat)])).Nodup →
        (∀ n, 1 ≤ n → n ≤ 47 → n ∈ (diffs (A11 ++ [80 + (v : Nat)])).toFinset) →
          v = 5 := by decide

/-! ## The packaged statement -/

/-- Fact F2, all four parts at once. -/
theorem all_parts :
    A.Nodup ∧ A.length = 12 ∧ (diffs A).length = 66 ∧ (diffs A).Nodup ∧
      D = E ∧ (∀ n, 1 ≤ n → n ≤ 47 → n ∈ D) ∧ (48 : Nat) ∉ D :=
  ⟨A_nodup, A_length, diffs_length, diffs_nodup, D_eq_E, covers, forty_eight⟩

/-! ## Controls: deliberately false companions

Each of these is the negation of a claim that is *false*, so each must be provable,
and the computation has to notice.  These are the checks that the `decide` proofs
above are not vacuous. -/

/-- "`48` is one of the differences" — false. -/
theorem control_48_occurs : ¬ ((48 : Nat) ∈ D) := by decide

/-- "`47` is missing" — false. -/
theorem control_47_missing : ¬ ((47 : Nat) ∉ D) := by decide

/-- "the 66 differences are not pairwise distinct" — false. -/
theorem control_duplicate : ¬ ¬ (diffs A).Nodup := by decide

/-- "`A` has 13 elements" — false. -/
theorem control_card_13 : ¬ A.length = 13 := by decide

/-- "the span is at most 84" — false, `85 - 0 = 85` is a difference. -/
theorem control_span_84 : ¬ (∀ d ∈ D, d ≤ 84) := by decide

/-- "`A` has a repeated mark" — false. -/
theorem control_not_nodup : ¬ ¬ A.Nodup := by decide

/-- "the difference set has 65 elements" — false, it has 66. -/
theorem control_card_65 : ¬ D.card = 65 := by decide

/-- "`0` is a difference" — false, all marks are distinct so all differences are positive. -/
theorem control_zero : ¬ ((0 : Nat) ∈ D) := by decide

/-- Control of a different kind: the *perturbed* twelve-mark set with last mark `84`
instead of `85` both repeats a difference and misses part of `1..47`, so the witness is
not a generic property of twelve marks — `85` is special. -/
theorem control_perturbed :
    ¬ (diffs A12).Nodup ∧ ¬ (∀ n, 1 ≤ n → n ≤ 47 → n ∈ (diffs A12).toFinset) := by
  decide

/-! ## Axiom receipts -/

#print axioms A_nodup
#print axioms A_length
#print axioms A_card
#print axioms diffs_length
#print axioms choose_two
#print axioms diffs_nodup
#print axioms D_card
#print axioms D_eq_Dset
#print axioms D_eq_E
#print axioms E_card
#print axioms covers_bool
#print axioms covers
#print axioms covers'
#print axioms Icc_subset
#print axioms forty_eight
#print axioms not_covers_48
#print axioms least_missing
#print axioms diffs_pos
#print axioms diffs_le_span
#print axioms span_is_a_difference
#print axioms sidon
#print axioms last_mark_rigid
#print axioms all_parts
#print axioms control_48_occurs
#print axioms control_47_missing
#print axioms control_duplicate
#print axioms control_card_13
#print axioms control_span_84
#print axioms control_not_nodup
#print axioms control_card_65
#print axioms control_zero
#print axioms control_perturbed

end F2
