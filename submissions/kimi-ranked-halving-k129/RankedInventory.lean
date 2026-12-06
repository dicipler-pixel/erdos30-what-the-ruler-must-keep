-- SCRIPT: RankedInventory.lean -- literal M=210 integer witness checks.
-- Exact replay of the literal M=210 integer witness.
-- The LP optimality and integer-maximality proofs are in the exact Python package,
-- not in this Lean file; no broader theorem is asserted by this witness check.
set_option maxRecDepth 65536

namespace RankedInventory

def witness : List Nat := [1, 2, 4, 7, 11, 13, 22, 25, 26, 43, 44, 45, 47, 49, 50, 51, 52, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 86, 87, 88, 89, 90, 91, 93, 94, 95, 97, 98, 99, 100, 101, 102, 103, 104, 105, 107, 109, 111, 113, 115, 117, 119, 121, 123, 125, 126, 127, 129, 130, 131, 133, 134, 135, 137, 138, 139, 141, 142, 143, 145, 146, 147, 149, 150, 151, 153, 154, 155, 157, 158, 159, 161, 162, 163, 165, 166, 167, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 181, 182, 183, 185, 186, 187, 188, 189, 190, 191, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204, 205, 206, 207, 208, 209, 210]
def thresholds : List Nat := [1, 2, 4, 7, 11, 16, 22, 29, 37, 46, 56, 67, 79, 92, 106, 121, 137, 154, 172, 191]
def target : Nat := 16513

#eval witness.length
#eval witness.sum
#eval target

theorem witness_size : witness.length = 129 := by decide
theorem witness_sum : witness.sum = 16538 := by decide
theorem witness_distinct : witness.Pairwise (· ≠ ·) := by decide
theorem witness_positive : ∀ x ∈ witness, 1 <= x := by decide
theorem witness_cap : ∀ x ∈ witness, x <= 210 := by decide

set_option maxRecDepth 65536

/-- Halving closure is checked by exact reduction on all 129 literal values.
Raising elaboration depth merely permits this bounded enumeration; no proof hole is used. -/
theorem witness_halving : ∀ x ∈ witness, x % 2 = 0 → x / 2 ∈ witness := by decide

/-- The 20 rank rows are explicit closed propositions, so there are no free
rank or pair binders in the exact witness computation. -/
theorem witness_rank_row : (witness.filter (· ≤ 1)).length >= 1
  ∧ (witness.filter (· ≤ 2)).length >= 2
  ∧ (witness.filter (· ≤ 4)).length >= 3
  ∧ (witness.filter (· ≤ 7)).length >= 4
  ∧ (witness.filter (· ≤ 11)).length >= 5
  ∧ (witness.filter (· ≤ 16)).length >= 6
  ∧ (witness.filter (· ≤ 22)).length >= 7
  ∧ (witness.filter (· ≤ 29)).length >= 8
  ∧ (witness.filter (· ≤ 37)).length >= 9
  ∧ (witness.filter (· ≤ 46)).length >= 10
  ∧ (witness.filter (· ≤ 56)).length >= 11
  ∧ (witness.filter (· ≤ 67)).length >= 12
  ∧ (witness.filter (· ≤ 79)).length >= 13
  ∧ (witness.filter (· ≤ 92)).length >= 14
  ∧ (witness.filter (· ≤ 106)).length >= 15
  ∧ (witness.filter (· ≤ 121)).length >= 16
  ∧ (witness.filter (· ≤ 137)).length >= 17
  ∧ (witness.filter (· ≤ 154)).length >= 18
  ∧ (witness.filter (· ≤ 172)).length >= 19
  ∧ (witness.filter (· ≤ 191)).length >= 20 := by decide

#print axioms witness_size
#print axioms witness_sum
#print axioms witness_distinct
#print axioms witness_positive
#print axioms witness_cap
#print axioms witness_halving
#print axioms witness_rank_row

end RankedInventory
