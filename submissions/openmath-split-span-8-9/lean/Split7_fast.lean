import Cert

/-!
## No split below the least ruler span, machine-checked at `k = 7` — fast form

`Split7.lean` writes the second conjunct as
`∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1`, which **recomputes**
`rulers 7 D` (a full filter of all `C(D-1,5)` mark sets) once per `A`.
The cost is therefore quadratic in the number of mark sets. Measured on this
machine: killed at 150 s and at 600 s, and reported killed after four hours.

Mathematically the conjunct is immediate: with no ruler to compare against, the
first level already separates, so `m* = 1`. Below, the ruler list is rewritten
to `[]` first, so the remaining evaluation is linear in the number of mark sets.
-/

open Marks

/-- For every span `D <= 24` at `k = 7`: there is no genuine ruler, and every mark
set of that span has `m* = 1` (so no class of those spans can split). -/
theorem no_split_below_25 :
    (∀ D ∈ List.range 25, rulers 7 D = []) ∧
      (∀ D ∈ List.range 25, ∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1) := by
  have h : ∀ D ∈ List.range 25, rulers 7 D = [] := by native_decide
  have h2 : ∀ D ∈ List.range 25,
      (marksets 7 D).all (fun A => mstarR [] D A == some 1) = true := by native_decide
  refine ⟨h, ?_⟩
  intro D hD A hA
  rw [h D hD]
  have := (List.all_eq_true.mp (h2 D hD)) A hA
  simpa using this
