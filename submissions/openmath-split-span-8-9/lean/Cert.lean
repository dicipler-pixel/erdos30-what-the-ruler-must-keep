import Mathlib

/-!
# Marks, m*, and machine-checked split certificates

Definitions transcribed from the problem statement:

* a mark set is `k` integers `0 = A[0] < ... < A[k-1] = D`;
* `rec(A,m) = { (i,j) : i < j and A[j]-A[i] <= m }`, a set of index pairs;
* a genuine ruler is a mark set whose `C(k,2)` positive differences are distinct;
* `m*(A)` is the least `m >= 1` such that no genuine ruler `B` with the same
  `(k,D)` satisfies `rec(B,j) = rec(A,j)` for every `j <= m` (`none` = infinite).

Everything below is computable, so the numerical theorems are established by
evaluation and checked by the Lean kernel.
-/

namespace Marks

/-- All `k`-element subsets of `l`, as increasing lists. -/
def choose : ℕ → List ℕ → List (List ℕ)
  | 0, _ => [[]]
  | _ + 1, [] => []
  | k + 1, x :: xs => (choose k xs).map (List.cons x) ++ choose (k + 1) xs

/-- Every endpoint-fixed mark set with `k` marks and span `D`. -/
def marksets (k D : ℕ) : List (List ℕ) :=
  (choose (k - 2) ((List.range (D - 1)).map (fun x => x + 1))).map
    (fun mid => 0 :: (mid ++ [D]))

/-- The `C(k,2)` positive differences, in index-pair order. -/
def diffs (A : List ℕ) : List ℕ :=
  (List.range A.length).flatMap fun i =>
    (List.range A.length).filterMap fun j =>
      if i < j then some (A[j]! - A[i]!) else none

/-- The difference multiset. Two mark sets are homometric iff these are equal. -/
def delta (A : List ℕ) : Multiset ℕ := (diffs A : Multiset ℕ)

/-- Genuine ruler: all positive differences distinct. -/
def isRuler (A : List ℕ) : Bool := (diffs A).eraseDups.length == (diffs A).length

/-- `rec(A,m)`: the index pairs at distance at most `m`, in lexicographic order. -/
def rec (A : List ℕ) (m : ℕ) : List (ℕ × ℕ) :=
  (List.range A.length).flatMap fun i =>
    (List.range A.length).filterMap fun j =>
      if i < j ∧ A[j]! - A[i]! ≤ m then some (i, j) else none

/-- `rec(B,j) = rec(A,j)` for every `j` with `1 ≤ j ≤ m`. -/
def agrees (A B : List ℕ) (m : ℕ) : Bool :=
  (List.range m).all fun t => rec A (t + 1) == rec B (t + 1)

/-- The genuine rulers with `k` marks and span `D`. -/
def rulers (k D : ℕ) : List (List ℕ) := (marksets k D).filter isRuler

/-- `m*` computed against a given ruler list: the least level `1..D` at which no
listed ruler agrees up to that level; `none` when one agrees at every level. -/
def mstarR (R : List (List ℕ)) (D : ℕ) (A : List ℕ) : Option ℕ :=
  (List.range D).findSome? fun t =>
    let m := t + 1
    if R.any (fun B => agrees A B m) then none else some m

/-- `m*(A)`: `mstarR` against the genuine rulers with the same `(k,D)`. -/
def mstar (k D : ℕ) (A : List ℕ) : Option ℕ := mstarR (rulers k D) D A

/-- Reflection `A ↦ D - A` reversed; it preserves the difference multiset. -/
def reflect (A : List ℕ) : List ℕ := (A.map fun x => A.getLast! - x).reverse

/-! ## Sanity checks: the least span carrying a genuine ruler -/

example : (marksets 4 5).length = 6 ∧ (rulers 4 5).length = 0 ∧
    (rulers 4 6).length = 2 ∧ (marksets 5 10).length = 84 ∧
    (rulers 5 10).length = 0 ∧ (rulers 5 11).length = 4 ∧
    (marksets 6 16).length = 1365 ∧ (rulers 6 16).length = 0 ∧
    (rulers 6 17).length = 8 ∧ (marksets 7 24).length = 33649 ∧
    (rulers 7 24).length = 0 ∧ (marksets 7 25).length = 42504 ∧
    (rulers 7 25).length = 10 := by native_decide

/-- A genuine ruler has no `m*`: it agrees with itself at every level. -/
example : isRuler [0, 1, 4, 10, 18, 23, 25] = true ∧
    mstar 7 25 [0, 1, 4, 10, 18, 23, 25] = none := by native_decide

/-! ## The four `k = 7` split classes

For each class: the four members are mark sets of the stated span, they share one
difference multiset, they are non-rulers, and their `m*` values are `t,t-1,t-1,t`.
The first and last members are reflections of each other, and so are the middle
two, so the class is two reflection orbits; `m*` is constant on each orbit.
-/

/-- **Span 25**: `m*` values `2, 1, 1, 2`. -/
example : (let R := rulers 7 25;
    mstarR R 25 [0, 3, 7, 10, 15, 16, 25] = some 2 ∧
    mstarR R 25 [0, 3, 9, 10, 13, 18, 25] = some 1 ∧
    mstarR R 25 [0, 7, 12, 15, 16, 22, 25] = some 1 ∧
    mstarR R 25 [0, 9, 10, 15, 18, 22, 25] = some 2 ∧
    delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 3, 9, 10, 13, 18, 25] ∧
    delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 7, 12, 15, 16, 22, 25] ∧
    delta [0, 3, 7, 10, 15, 16, 25] = delta [0, 9, 10, 15, 18, 22, 25] ∧
    isRuler [0, 3, 7, 10, 15, 16, 25] = false ∧
    reflect [0, 3, 7, 10, 15, 16, 25] = [0, 9, 10, 15, 18, 22, 25] ∧
    reflect [0, 3, 9, 10, 13, 18, 25] = [0, 7, 12, 15, 16, 22, 25] ∧
    [0, 3, 7, 10, 15, 16, 25] ∈ marksets 7 25) := by native_decide

/-- **Span 29, first class**: `m*` values `3, 2, 2, 3`. -/
example : (let R := rulers 7 29;
    mstarR R 29 [0, 3, 9, 14, 17, 18, 29] = some 3 ∧
    mstarR R 29 [0, 3, 11, 14, 15, 20, 29] = some 2 ∧
    mstarR R 29 [0, 9, 14, 15, 18, 26, 29] = some 2 ∧
    mstarR R 29 [0, 11, 12, 15, 20, 26, 29] = some 3 ∧
    delta [0, 3, 9, 14, 17, 18, 29] = delta [0, 3, 11, 14, 15, 20, 29] ∧
    delta [0, 3, 9, 14, 17, 18, 29] = delta [0, 9, 14, 15, 18, 26, 29] ∧
    delta [0, 3, 9, 14, 17, 18, 29] = delta [0, 11, 12, 15, 20, 26, 29] ∧
    isRuler [0, 3, 9, 14, 17, 18, 29] = false ∧
    reflect [0, 3, 9, 14, 17, 18, 29] = [0, 11, 12, 15, 20, 26, 29]) := by native_decide

/-- **Span 29, second class**: `m*` values `3, 2, 2, 3`. -/
example : (let R := rulers 7 29;
    mstarR R 29 [0, 4, 5, 9, 17, 20, 29] = some 3 ∧
    mstarR R 29 [0, 4, 9, 12, 13, 24, 29] = some 2 ∧
    mstarR R 29 [0, 5, 16, 17, 20, 25, 29] = some 2 ∧
    mstarR R 29 [0, 9, 12, 20, 24, 25, 29] = some 3 ∧
    delta [0, 4, 5, 9, 17, 20, 29] = delta [0, 4, 9, 12, 13, 24, 29] ∧
    delta [0, 4, 5, 9, 17, 20, 29] = delta [0, 5, 16, 17, 20, 25, 29] ∧
    delta [0, 4, 5, 9, 17, 20, 29] = delta [0, 9, 12, 20, 24, 25, 29] ∧
    isRuler [0, 4, 5, 9, 17, 20, 29] = false ∧
    reflect [0, 4, 5, 9, 17, 20, 29] = [0, 9, 12, 20, 24, 25, 29]) := by native_decide

/-- **Span 31**: `m*` values `4, 3, 3, 4`. -/
example : (let R := rulers 7 31;
    mstarR R 31 [0, 4, 7, 11, 19, 20, 31] = some 4 ∧
    mstarR R 31 [0, 4, 11, 12, 15, 24, 31] = some 3 ∧
    mstarR R 31 [0, 7, 16, 19, 20, 27, 31] = some 3 ∧
    mstarR R 31 [0, 11, 12, 20, 24, 27, 31] = some 4 ∧
    delta [0, 4, 7, 11, 19, 20, 31] = delta [0, 4, 11, 12, 15, 24, 31] ∧
    delta [0, 4, 7, 11, 19, 20, 31] = delta [0, 7, 16, 19, 20, 27, 31] ∧
    delta [0, 4, 7, 11, 19, 20, 31] = delta [0, 11, 12, 20, 24, 27, 31] ∧
    isRuler [0, 4, 7, 11, 19, 20, 31] = false ∧
    reflect [0, 4, 7, 11, 19, 20, 31] = [0, 11, 12, 20, 24, 27, 31]) := by native_decide

/-- **A machine-checked split**: two non-rulers of span 25 with one difference
multiset and different `m*`. -/
theorem split_at_25 : ∃ A B : List ℕ, A ∈ marksets 7 25 ∧ B ∈ marksets 7 25 ∧
    delta A = delta B ∧ isRuler A = false ∧ isRuler B = false ∧
    mstar 7 25 A = some 2 ∧ mstar 7 25 B = some 1 := by
  refine ⟨[0, 3, 7, 10, 15, 16, 25], [0, 3, 9, 10, 13, 18, 25], ?_⟩
  native_decide


/-! ## Why `k = 6` is not settled by reflection invariance

Homometric non-rulers already exist at six marks, so the `k = 6` case of Q1 is not
vacuous; a class can have two reflection orbits and still not split.
-/

/-- Two homometric non-rulers at span 11 (`k = 6`), where no genuine ruler exists,
so both have `m* = 1`: the class does not split. -/
example : (rulers 6 11).length = 0 ∧
    delta [0, 1, 2, 6, 8, 11] = delta [0, 1, 6, 7, 9, 11] ∧
    isRuler [0, 1, 2, 6, 8, 11] = false ∧
    isRuler [0, 1, 6, 7, 9, 11] = false ∧
    mstar 6 11 [0, 1, 2, 6, 8, 11] = some 1 ∧
    mstar 6 11 [0, 1, 6, 7, 9, 11] = some 1 := by native_decide

/-- A two-orbit non-ruler class at `k = 6` that does **not** split: span 22, four
non-rulers with one difference multiset, `m* = 2` on every member. -/
example : (let R := rulers 6 22;
    (rulers 6 22).length = 202 ∧
    delta [0, 2, 4, 12, 16, 22] = delta [0, 2, 12, 14, 18, 22] ∧
    delta [0, 2, 4, 12, 16, 22] = delta [0, 4, 8, 10, 20, 22] ∧
    delta [0, 2, 4, 12, 16, 22] = delta [0, 6, 10, 18, 20, 22] ∧
    reflect [0, 2, 4, 12, 16, 22] = [0, 6, 10, 18, 20, 22] ∧
    reflect [0, 2, 12, 14, 18, 22] = [0, 4, 8, 10, 20, 22] ∧
    isRuler [0, 2, 4, 12, 16, 22] = false ∧
    mstarR R 22 [0, 2, 4, 12, 16, 22] = some 2 ∧
    mstarR R 22 [0, 2, 12, 14, 18, 22] = some 2 ∧
    mstarR R 22 [0, 4, 8, 10, 20, 22] = some 2 ∧
    mstarR R 22 [0, 6, 10, 18, 20, 22] = some 2) := by native_decide

end Marks
