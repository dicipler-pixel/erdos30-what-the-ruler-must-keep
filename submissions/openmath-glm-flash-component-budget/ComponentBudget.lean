/-
# SCRIPT: ComponentBudget.lean

The **shape-universal component budget** for Sidon sets of integers (the paper's
`thm:compbudget`, proved as Theorem A of the m8 lane, swarm smx9dqfi0, and accepted into
`submissions/openmath-coordinator-window-ledger-review/DISTSUM_FULL_STACK_SCAN.md`):

> A binding `k`-mark Sidon set `A ⊆ {0,…,N-1}` whose close-pair graph (pairs at distance
> `< u`) has `c` components satisfies
> `C(k-c+1,2) + (c-1)u + C(c-1,2) ≤ N-1`.

The mathematics is three lines.  The `k-1` consecutive gaps of `A` are pairwise distinct
differences (`Sidon`); exactly `c-1` of them jump between components, so each is `≥ u` and
they are distinct, summing to at least `(c-1)u + C(c-1,2)`; the `k-c` within-component gaps
are distinct positive integers, summing to at least `C(k-c+1,2)`; and the gaps sum to the
span `max A - min A ≤ N-1`.

What is formalised here, in order:
* `IsSidonOn`, `gap`, `longGapIdx`, `shortGapIdx`, `closePairGraph` — the objects;
* `gap_pos`, `gap_injOn` — the two facts about the gaps that the argument uses;
* `choose_two_card_le_sum`, `card_succ_choose_two_le_sum` — the minimal sum of `m`
  distinct (non-negative, resp. positive) integers, `C(m,2)` resp. `C(m+1,2)`;
* `component_budget_gaps` — the budget with `c-1` written as the number of *long* gaps;
* `card_components` — the bridge `c = 1 + #{long gaps}`, i.e. the components of the
  close-pair graph are exactly the maximal runs of consecutive short gaps (the paper's L2);
* `component_budget` — the refereed statement, in `c` and `N`;
* `no_four_clique` / the instantiation section — the nine recorded four-clique kill rows.
-/
import Mathlib

-- The binding hypothesis of the refereed theorem is kept in the statement (never dropped,
-- as dropping it would strengthen the claim) although the argument does not use it: the
-- budget is shape-universal.  This silences the corresponding linter, once, on purpose.
set_option linter.unusedVariables false

open Finset

namespace ComponentBudget

/-! ## The objects -/

/-- **Sidon on the first `k` marks.**  Among the marks `a 0, …, a (k-1)` all differences
`a j - a i` with `i < j` are distinct: two index pairs at the same distance are the same
pair.  (`A` is the range of `a`, so this is exactly "`A` is a Sidon set".) -/
def IsSidonOn (a : ℕ → ℕ) (k : ℕ) : Prop :=
  ∀ i j i' j', j < k → j' < k → i < j → i' < j' → a j - a i = a j' - a i' → i = i' ∧ j = j'

/-- The `i`-th consecutive gap `a (i+1) - a i`. -/
def gap (a : ℕ → ℕ) (i : ℕ) : ℕ := a (i + 1) - a i

/-- Indices of the **long** gaps, of size `≥ u`: the gaps that jump between components of
the close-pair graph. -/
def longGapIdx (a : ℕ → ℕ) (k u : ℕ) : Finset ℕ :=
  (range (k - 1)).filter fun i => u ≤ gap a i

/-- Indices of the **short** gaps, of size `< u`: the within-component gaps. -/
def shortGapIdx (a : ℕ → ℕ) (k u : ℕ) : Finset ℕ :=
  (range (k - 1)).filter fun i => ¬ u ≤ gap a i

/-- **The close-pair graph** on the `k` marks: `i` and `j` are adjacent when they are
different marks at distance `< u`. -/
def closePairGraph (a : ℕ → ℕ) (k u : ℕ) : SimpleGraph (Fin k) where
  Adj i j := i ≠ j ∧ a (max i.val j.val) - a (min i.val j.val) < u
  symm := ⟨fun i j h => ⟨h.1.symm, by rw [max_comm, min_comm]; exact h.2⟩⟩
  loopless := ⟨fun i h => h.1 rfl⟩

/-! ## The two facts about the gaps -/

variable {a : ℕ → ℕ} {k u : ℕ}

/-- Every consecutive gap of a strictly increasing mark sequence is positive. -/
lemma gap_pos (hmono : StrictMonoOn a (Set.Iio k)) {i : ℕ} (hi : i < k - 1) :
    0 < gap a i := by
  have hk : k ≠ 0 := by rintro rfl; simp at hi
  have hik : i + 1 < k :=
    Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hi) (Nat.sub_one_lt hk)
  have h1 : i ∈ Set.Iio k := by simpa using (by omega : i < k)
  have h2 : i + 1 ∈ Set.Iio k := by simpa using hik
  have hlt := hmono h1 h2 (Nat.lt_succ_self i)
  simp only [gap]
  omega

/-- **The consecutive gaps are pairwise distinct** — this is the only use of the Sidon
hypothesis in the whole argument. -/
lemma gap_injOn (hsidon : IsSidonOn a k) : Set.InjOn (gap a) ↑(range (k - 1)) := by
  intro i hi j hj hij
  simp only [coe_range] at hi hj
  have hk : k ≠ 0 := by rintro rfl; simp at hi
  have h1 : i + 1 < k := Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hi) (Nat.sub_one_lt hk)
  have h2 : j + 1 < k := Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hj) (Nat.sub_one_lt hk)
  have h := hsidon i (i + 1) j (j + 1) h1 h2 (by omega) (by omega)
    (by simpa [gap] using hij)
  exact h.1

/-! ## The minimal sum of `m` distinct integers -/

/-- Pascal step for the binomial coefficient: `C(m+1,2) = C(m,2) + m`. -/
lemma choose_two_succ (m : ℕ) : (m + 1).choose 2 = m.choose 2 + m := by
  simpa [Nat.choose_one_right, Nat.add_comm] using Nat.choose_succ_succ m 1

/-- `m` distinct non-negative integers sum to at least `C(m,2)`. -/
lemma choose_two_card_le_sum (s : Finset ℕ) : s.card.choose 2 ≤ ∑ x ∈ s, x := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert b s hb ih =>
    have hbnot : b ∉ s := fun h => absurd (hb b h) (lt_irrefl b)
    have hcard : s.card ≤ b := by
      refine le_trans (Finset.card_le_card ?_) (le_of_eq (card_range b))
      intro x hx
      exact mem_range.mpr (hb x hx)
    have h1 : (insert b s).card.choose 2 = s.card.choose 2 + s.card := by
      rw [card_insert_of_notMem hbnot, choose_two_succ]
    rw [h1, sum_insert hbnot]
    omega

/-- `m` distinct positive integers sum to at least `C(m+1,2)`. -/
lemma card_succ_choose_two_le_sum (s : Finset ℕ) (h : ∀ x ∈ s, 0 < x) :
    (s.card + 1).choose 2 ≤ ∑ x ∈ s, x := by
  induction s using Finset.induction_on_max with
  | empty => simp
  | insert b s hb ih =>
    have hbnot : b ∉ s := fun h' => absurd (hb b h') (lt_irrefl b)
    have hpos : ∀ x ∈ s, 0 < x := fun x hx => h x (mem_insert_of_mem hx)
    rcases Nat.eq_zero_or_pos b with hb0 | hbpos
    · subst hb0
      exact absurd (h 0 (mem_insert_self 0 s)) (lt_irrefl 0)
    · have hcard : s.card + 1 ≤ b := by
        have hsub : s ⊆ Finset.Icc 1 (b - 1) := by
          intro x hx
          simp only [mem_Icc]
          have h1 := hpos x hx
          have h2 := hb x hx
          omega
        have hle := Finset.card_le_card hsub
        rw [Nat.card_Icc] at hle
        omega
      have ih' : s.card.choose 2 + s.card ≤ ∑ x ∈ s, x := by
        simpa [choose_two_succ, Nat.add_assoc] using ih hpos
      have h1 : ((insert b s).card + 1).choose 2 = s.card.choose 2 + s.card + (s.card + 1) := by
        rw [card_insert_of_notMem hbnot, choose_two_succ, choose_two_succ]
      rw [h1, sum_insert hbnot]
      omega

/-- Telescoping in `ℕ`: the sum of the first `k` consecutive gaps, added to `a 0`, is `a k`. -/
lemma add_sum_range_gap (a : ℕ → ℕ) :
    ∀ k, (∀ i, i < k → a i ≤ a (i + 1)) → a 0 + ∑ i ∈ range k, (a (i + 1) - a i) = a k := by
  intro k
  induction k with
  | zero => intro _; simp
  | succ n ih =>
    intro h
    have h' : ∀ i, i < n → a i ≤ a (i + 1) := fun i hi => h i (by omega)
    have hlast : a n ≤ a (n + 1) := h n (by omega)
    rw [sum_range_succ, ← add_assoc, ih h', Nat.add_sub_cancel' hlast]

/-! ## The component budget, gap form -/

/-- **The component budget** with `c - 1` written as the number of long gaps. -/
theorem component_budget_gaps (a : ℕ → ℕ) (k u : ℕ)
    (hmono : StrictMonoOn a (Set.Iio k)) (hsidon : IsSidonOn a k) :
    (k - (longGapIdx a k u).card).choose 2 + (longGapIdx a k u).card * u
        + (longGapIdx a k u).card.choose 2 ≤ a (k - 1) - a 0 := by
  rcases Nat.eq_zero_or_pos k with hk0 | hkpos
  · subst hk0
    simp [longGapIdx]
  set s := longGapIdx a k u with hs
  set t := shortGapIdx a k u with ht
  have hmem_s : ∀ i ∈ s, i < k - 1 ∧ u ≤ gap a i := by
    intro i hi
    simp only [hs, longGapIdx, mem_filter, mem_range] at hi
    exact hi
  have hmem_t : ∀ i ∈ t, i < k - 1 ∧ ¬ u ≤ gap a i := by
    intro i hi
    simp only [ht, shortGapIdx, mem_filter, mem_range] at hi
    exact hi
  have hdisj : Disjoint s t := by
    rw [Finset.disjoint_left]
    intro i hi hi'
    exact (hmem_t i hi').2 (hmem_s i hi).2
  have hunion : s ∪ t = range (k - 1) := by
    ext i
    simp only [hs, ht, longGapIdx, shortGapIdx, mem_union, mem_filter, mem_range]
    tauto
  have hcardsum : s.card + t.card = k - 1 := by
    have := Finset.card_union_of_disjoint hdisj
    rw [hunion, card_range] at this
    omega
  have htotal : ∑ i ∈ range (k - 1), gap a i = a (k - 1) - a 0 := by
    have hloc : ∀ i, i < k - 1 → a i ≤ a (i + 1) := by
      intro i hi
      have hk : k ≠ 0 := by rintro rfl; simp at hi
      have hi1 : i + 1 < k := Nat.lt_of_le_of_lt (Nat.succ_le_of_lt hi) (Nat.sub_one_lt hk)
      have h1 : i ∈ Set.Iio k := by simpa using (by omega : i < k)
      have h2 : i + 1 ∈ Set.Iio k := by simpa using hi1
      exact le_of_lt (hmono h1 h2 (Nat.lt_succ_self i))
    have := add_sum_range_gap a (k - 1) hloc
    simp only [gap] at this ⊢
    omega
  have hsumsplit : (∑ i ∈ s, gap a i) + (∑ i ∈ t, gap a i) = a (k - 1) - a 0 := by
    rw [← sum_union hdisj, hunion]
    exact htotal
  -- the long gaps: distinct integers, each `≥ u`
  have hlong : s.card * u + s.card.choose 2 ≤ ∑ i ∈ s, gap a i := by
    have hge : ∀ i ∈ s, u ≤ gap a i := fun i hi => (hmem_s i hi).2
    have hinj : Set.InjOn (fun i => gap a i - u) ↑s := by
      intro i hi j hj hij
      have hi' := (hmem_s i hi).1
      have hj' := (hmem_s j hj).1
      refine gap_injOn hsidon (by simpa using hi') (by simpa using hj') ?_
      have hij' : gap a i - u = gap a j - u := hij
      have h1 : u + (gap a i - u) = u + (gap a j - u) := by rw [hij']
      rwa [Nat.add_sub_cancel' (hge i hi), Nat.add_sub_cancel' (hge j hj)] at h1
    have himg : (s.image fun i => gap a i - u).card = s.card := card_image_of_injOn hinj
    have hsumimg : ∑ x ∈ (s.image fun i => gap a i - u), x = ∑ i ∈ s, (gap a i - u) := by
      simpa using sum_image (s := s) (g := fun i => gap a i - u) (f := id) hinj
    have hmin := choose_two_card_le_sum (s.image fun i => gap a i - u)
    rw [himg, hsumimg] at hmin
    have hshift : ∑ i ∈ s, gap a i = s.card * u + ∑ i ∈ s, (gap a i - u) := by
      have h1 : ∀ i ∈ s, gap a i = u + (gap a i - u) := by
        intro i hi
        exact (Nat.add_sub_cancel' (hge i hi)).symm
      rw [sum_congr rfl h1, sum_add_distrib, sum_const, smul_eq_mul]
    omega
  -- the short gaps: distinct positive integers
  have hshort : (t.card + 1).choose 2 ≤ ∑ i ∈ t, gap a i := by
    have hpos : ∀ i ∈ t, 0 < gap a i := fun i hi => gap_pos hmono (hmem_t i hi).1
    have hinj : Set.InjOn (gap a) ↑t := by
      intro i hi j hj hij
      refine gap_injOn hsidon (by simpa using (hmem_t i hi).1)
        (by simpa using (hmem_t j hj).1) hij
    have himg : (t.image (gap a)).card = t.card := card_image_of_injOn hinj
    have hsumimg : ∑ x ∈ (t.image (gap a)), x = ∑ i ∈ t, gap a i := by
      simpa using sum_image (s := t) (g := gap a) (f := id) hinj
    have hmin := card_succ_choose_two_le_sum (t.image (gap a)) (by
      intro x hx
      obtain ⟨i, hi, rfl⟩ := mem_image.mp hx
      exact hpos i hi)
    rw [himg, hsumimg] at hmin
    exact hmin
  have hfin : (t.card + 1).choose 2 + (s.card * u + s.card.choose 2) ≤ a (k - 1) - a 0 := by
    have h := Nat.add_le_add hshort hlong
    rw [add_comm (∑ i ∈ t, gap a i) (∑ i ∈ s, gap a i), hsumsplit] at h
    exact h
  have htcard : t.card + 1 = k - s.card := by omega
  rw [← htcard]
  simpa [Nat.add_assoc] using hfin

/-! ## The components of the close-pair graph are the runs of short gaps -/

/-- `sameRun i j` : every consecutive gap strictly between the marks `i` and `j` is short
(`< u`).  These are exactly the pairs of marks in the same connected component of the
close-pair graph (paper L2). -/
def sameRun (a : ℕ → ℕ) (u i j : ℕ) : Prop :=
  ∀ m, min i j ≤ m → m < max i j → gap a m < u

/-- The number of long gaps strictly below the mark `i`. -/
def longBelow (a : ℕ → ℕ) (u i : ℕ) : ℕ :=
  ((range i).filter fun m => u ≤ gap a m).card

lemma sameRun_refl (a : ℕ → ℕ) (u i : ℕ) : sameRun a u i i := by
  intro m h1 h2
  simp only [min_self, max_self] at h1 h2
  omega

lemma sameRun_symm {a : ℕ → ℕ} {u i j : ℕ} (h : sameRun a u i j) : sameRun a u j i := by
  intro m h1 h2
  exact h m (by omega) (by omega)

lemma sameRun_trans {a : ℕ → ℕ} {u i j l : ℕ} (h1 : sameRun a u i j)
    (h2 : sameRun a u j l) : sameRun a u i l := by
  intro m hm1 hm2
  have hdisj : (min i j ≤ m ∧ m < max i j) ∨ (min j l ≤ m ∧ m < max j l) := by omega
  rcases hdisj with ⟨h1', h2'⟩ | ⟨h1', h2'⟩
  · exact h1 m h1' h2'
  · exact h2 m h1' h2'

/-- Two consecutive marks are adjacent exactly when the gap between them is short. -/
lemma mk_adj_succ_iff {a : ℕ → ℕ} {k u m : ℕ} (hm : m + 1 < k) :
    (closePairGraph a k u).Adj ⟨m, by omega⟩ ⟨m + 1, hm⟩ ↔ gap a m < u := by
  have hmax : max m (m + 1) = m + 1 := by simp
  have hmin : min m (m + 1) = m := by simp
  simp only [closePairGraph, gap, hmax, hmin]
  refine ⟨fun h => h.2, fun h => ⟨?_, h⟩⟩
  intro hEq
  have hv : m = m + 1 := congrArg Fin.val hEq
  omega

/-- Adjacency refines `sameRun`: a pair of close marks lies in one run of short gaps. -/
lemma adj_imp_sameRun {a : ℕ → ℕ} {k u : ℕ} (hmono : StrictMonoOn a (Set.Iio k))
    {i j : Fin k} (h : (closePairGraph a k u).Adj i j) : sameRun a u i.val j.val := by
  obtain ⟨-, hd⟩ := h
  intro m hm1 hm2
  have hib := i.isLt
  have hjb := j.isLt
  have hmaxk : max i.val j.val < k := max_lt hib hjb
  have hmink : min i.val j.val < k := lt_of_le_of_lt (min_le_left _ _) hib
  have hmk : m < k := by omega
  have hmk' : m + 1 < k := by omega
  have hA : a (m + 1) ≤ a (max i.val j.val) :=
    hmono.monotoneOn (show m + 1 ∈ Set.Iio k from hmk')
      (show max i.val j.val ∈ Set.Iio k from hmaxk) (by omega)
  have hB : a (min i.val j.val) ≤ a m :=
    hmono.monotoneOn (show min i.val j.val ∈ Set.Iio k from hmink)
      (show m ∈ Set.Iio k from hmk) (by omega)
  have hstep : a (m + 1) - a m ≤ a (max i.val j.val) - a (min i.val j.val) :=
    tsub_le_tsub hA hB
  simp only [gap]
  omega

/-- Every walk stays inside one run of short gaps. -/
lemma walk_sameRun {a : ℕ → ℕ} {k u : ℕ} (hmono : StrictMonoOn a (Set.Iio k)) :
    ∀ {i j : Fin k}, (closePairGraph a k u).Walk i j → sameRun a u i.val j.val := by
  intro i j p
  induction p with
  | nil => exact sameRun_refl a u _
  | cons hAdj _ ih => exact sameRun_trans (adj_imp_sameRun hmono hAdj) ih

/-- Reachability only joins marks in one run of short gaps. -/
lemma reachable_imp_sameRun {a : ℕ → ℕ} {k u : ℕ} (hmono : StrictMonoOn a (Set.Iio k))
    {i j : Fin k} (h : (closePairGraph a k u).Reachable i j) : sameRun a u i.val j.val :=
  h.elim fun p => walk_sameRun hmono p

/-- A run of `d` consecutive short gaps gives a walk. -/
def walk_of_gap_short {a : ℕ → ℕ} {k u i : ℕ} (d : ℕ) (hid : i + d < k)
    (h : ∀ m, i ≤ m → m < i + d → gap a m < u) :
    (closePairGraph a k u).Walk ⟨i, by omega⟩ ⟨i + d, by omega⟩ := by
  induction d with
  | zero => exact SimpleGraph.Walk.nil
  | succ d ih =>
    have hid' : i + d < k := by omega
    have hrec := ih hid' (fun m h1 h2 => h m h1 (by omega))
    have hgap : gap a (i + d) < u := h (i + d) (by omega) (by omega)
    have hadj : (closePairGraph a k u).Adj ⟨i + d, by omega⟩ ⟨i + (d + 1), by omega⟩ :=
      (mk_adj_succ_iff (a := a) (k := k) (u := u) (m := i + d) (by omega)).mpr hgap
    exact hrec.append (SimpleGraph.Walk.cons hadj SimpleGraph.Walk.nil)

/-- `sameRun` is exactly the reachability relation of the close-pair graph (paper L2). -/
lemma sameRun_iff_reachable {a : ℕ → ℕ} {k u : ℕ} (hmono : StrictMonoOn a (Set.Iio k))
    {i j : Fin k} : sameRun a u i.val j.val ↔ (closePairGraph a k u).Reachable i j := by
  constructor
  · intro h
    rcases le_total i.val j.val with hij | hij
    · have hid : i.val + (j.val - i.val) < k := by omega
      have hfin : (⟨i.val + (j.val - i.val), hid⟩ : Fin k) = j := Fin.ext (by simp only; omega)
      rw [← hfin]
      exact ⟨walk_of_gap_short (a := a) (u := u) (i := i.val) (j.val - i.val) hid
        (fun m h1 h2 => h m (by omega) (by omega))⟩
    · have hid : j.val + (i.val - j.val) < k := by omega
      have hfin : (⟨j.val + (i.val - j.val), hid⟩ : Fin k) = i := Fin.ext (by simp only; omega)
      have hwalk : (closePairGraph a k u).Reachable j i := by
        rw [← hfin]
        exact ⟨walk_of_gap_short (a := a) (u := u) (i := j.val) (i.val - j.val) hid
          (fun m h1 h2 => h m (by omega) (by omega))⟩
      exact hwalk.symm
  · exact reachable_imp_sameRun hmono

lemma longBelow_mono {a : ℕ → ℕ} {u : ℕ} {i j : ℕ} (h : i ≤ j) :
    longBelow a u i ≤ longBelow a u j := by
  refine Finset.card_le_card ?_
  intro m hm
  simp only [mem_filter, mem_range] at hm ⊢
  exact ⟨by omega, hm.2⟩

/-- The long gaps below `i` and below `j` are the same set when `i ≤ j` and all gaps
between them are short. -/
lemma filter_long_eq {a : ℕ → ℕ} {u i j : ℕ} (hij : i ≤ j) (h : sameRun a u i j) :
    (range i).filter (fun m => u ≤ gap a m) = (range j).filter (fun m => u ≤ gap a m) := by
  have hsub : (range i).filter (fun m => u ≤ gap a m)
      ⊆ (range j).filter (fun m => u ≤ gap a m) := by
    intro m hm
    simp only [mem_filter, mem_range] at hm ⊢
    exact ⟨by omega, hm.2⟩
  refine Finset.eq_of_subset_of_card_le hsub ?_
  refine Finset.card_le_card ?_
  intro m hm
  simp only [mem_filter, mem_range] at hm ⊢
  have hmi : m < i := by
    by_contra hcon
    have hmi' : i ≤ m := by omega
    have hshort := h m (by omega) (by omega)
    omega
  exact ⟨hmi, hm.2⟩

lemma longBelow_eq_of_sameRun {a : ℕ → ℕ} {u : ℕ} {i j : ℕ} (hij : i ≤ j)
    (h : sameRun a u i j) : longBelow a u i = longBelow a u j := by
  unfold longBelow
  rw [filter_long_eq hij h]

lemma sameRun_of_longBelow_eq_of_le {a : ℕ → ℕ} {u : ℕ} {i j : ℕ} (hij : i ≤ j)
    (h : longBelow a u i = longBelow a u j) : sameRun a u i j := by
  intro m hm1 hm2
  by_contra hlong
  have hlong' : u ≤ gap a m := not_lt.mp hlong
  have hsub : (range i).filter (fun m => u ≤ gap a m)
      ⊆ (range j).filter (fun m => u ≤ gap a m) := by
    intro m hm
    simp only [mem_filter, mem_range] at hm ⊢
    exact ⟨by omega, hm.2⟩
  have hcard : ((range j).filter (fun m => u ≤ gap a m)).card
      ≤ ((range i).filter (fun m => u ≤ gap a m)).card := by
    unfold longBelow at h
    omega
  have heq : (range i).filter (fun m => u ≤ gap a m)
      = (range j).filter (fun m => u ≤ gap a m) :=
    Finset.eq_of_subset_of_card_le hsub hcard
  have hm : m ∈ (range j).filter (fun m => u ≤ gap a m) := by
    simp only [mem_filter, mem_range]
    exact ⟨by omega, hlong'⟩
  rw [← heq] at hm
  simp only [mem_filter, mem_range] at hm
  omega

lemma sameRun_of_longBelow_eq {a : ℕ → ℕ} {u : ℕ} {i j : ℕ}
    (h : longBelow a u i = longBelow a u j) : sameRun a u i j := by
  rcases le_total i j with hij | hij
  · exact sameRun_of_longBelow_eq_of_le hij h
  · exact sameRun_symm (sameRun_of_longBelow_eq_of_le hij h.symm)

/-- A count that never increases by more than one and ends at `L` hits every value `≤ L`. -/
lemma exists_longBelow_eq {a : ℕ → ℕ} {u k : ℕ} (hk : 1 ≤ k) {n : ℕ}
    (hn : n ≤ longBelow a u (k - 1)) : ∃ i, i < k ∧ longBelow a u i = n := by
  have hex : ∃ i, n ≤ longBelow a u i ∧ i < k := ⟨k - 1, hn, by omega⟩
  set i₀ := Nat.find hex with hi₀def
  have hi₀n : n ≤ longBelow a u i₀ := by rw [hi₀def]; exact (Nat.find_spec hex).1
  have hi₀lt : i₀ < k := by rw [hi₀def]; exact (Nat.find_spec hex).2
  have hmin : ∀ i, i < i₀ → longBelow a u i < n := by
    intro i hi
    have hi' : i < Nat.find hex := by rw [← hi₀def]; exact hi
    have hnot := Nat.find_min hex hi'
    omega
  have hstep : ∀ m, longBelow a u (m + 1) ≤ longBelow a u m + 1 := by
    intro m
    have hsub : (range (m + 1)).filter (fun x => u ≤ gap a x)
        ⊆ insert m ((range m).filter (fun x => u ≤ gap a x)) := by
      intro x hx
      simp only [mem_filter, mem_range, mem_insert, mem_range] at hx ⊢
      rcases Nat.lt_succ_iff_lt_or_eq.mp hx.1 with hlt | heq
      · exact Or.inr ⟨hlt, hx.2⟩
      · exact Or.inl heq
    calc longBelow a u (m + 1) = ((range (m + 1)).filter (fun x => u ≤ gap a x)).card := rfl
      _ ≤ (insert m ((range m).filter (fun x => u ≤ gap a x))).card := Finset.card_le_card hsub
      _ ≤ ((range m).filter (fun x => u ≤ gap a x)).card + 1 := Finset.card_insert_le _ _
      _ = longBelow a u m + 1 := rfl
  rcases Nat.eq_zero_or_pos i₀ with hi0 | hipos
  · rw [hi0] at hi₀n
    refine ⟨0, by omega, ?_⟩
    simp only [longBelow, range_zero, filter_empty, card_empty] at hi₀n ⊢
    omega
  · refine ⟨i₀, hi₀lt, ?_⟩
    have hprev : longBelow a u (i₀ - 1) < n := hmin (i₀ - 1) (by omega)
    have hstep' : longBelow a u i₀ ≤ longBelow a u (i₀ - 1) + 1 := by
      have h := hstep (i₀ - 1)
      rwa [Nat.sub_add_cancel (by omega : 1 ≤ i₀)] at h
    omega

/-- **The bridge (paper L2).**  The close-pair graph of `k ≥ 1` marks has exactly one
component more than the number of long (size `≥ u`) consecutive gaps. -/
theorem card_components {a : ℕ → ℕ} {k u : ℕ} (hmono : StrictMonoOn a (Set.Iio k))
    (hk : 1 ≤ k) :
    Fintype.card (closePairGraph a k u).ConnectedComponent = (longGapIdx a k u).card + 1 := by
  set L := (longGapIdx a k u).card with hL
  set f : Fin k → ℕ := fun i => longBelow a u i.val with hf
  have hLval : longBelow a u (k - 1) = L := rfl
  have hlift : ∀ i j : Fin k, (closePairGraph a k u).Reachable i j → f i = f j := by
    intro i j hij
    have hs : sameRun a u i.val j.val := reachable_imp_sameRun hmono hij
    rcases le_total i.val j.val with hle | hle
    · exact longBelow_eq_of_sameRun hle hs
    · exact (longBelow_eq_of_sameRun hle (sameRun_symm hs)).symm
  let F : (closePairGraph a k u).ConnectedComponent → ℕ := Quot.lift f hlift
  have hFmk : ∀ i, F ((closePairGraph a k u).connectedComponentMk i) = f i := fun i => rfl
  have hinjF : Function.Injective F := by
    intro c d hcd
    induction c using Quot.ind with
    | mk i =>
      induction d using Quot.ind with
      | mk j =>
        have hval : longBelow a u i.val = longBelow a u j.val := by
          have h2 : f i = f j := by rw [← hFmk i, ← hFmk j]; exact hcd
          exact h2
        exact SimpleGraph.ConnectedComponent.sound
          ((sameRun_iff_reachable hmono).mp (sameRun_of_longBelow_eq hval))
  have himgF : univ.image F = univ.image f := by
    ext n
    simp only [mem_image, mem_univ, true_and]
    constructor
    · rintro ⟨c, rfl⟩
      induction c using Quot.ind with
      | mk i => exact ⟨i, rfl⟩
    · rintro ⟨i, rfl⟩
      exact ⟨(closePairGraph a k u).connectedComponentMk i, rfl⟩
  have himagef : (univ.image f).card = L + 1 := by
    have hupper : univ.image f ⊆ range (L + 1) := by
      intro n hn
      obtain ⟨i, -, rfl⟩ := mem_image.mp hn
      simp only [hf, mem_range]
      have hile : i.val ≤ k - 1 := by have := i.isLt; omega
      have hmono' := longBelow_mono (a := a) (u := u) hile
      omega
    have hlower : range (L + 1) ⊆ univ.image f := by
      intro n hn
      simp only [mem_range] at hn
      obtain ⟨i, hik, hi⟩ := exists_longBelow_eq (a := a) (u := u) hk (n := n) (by omega)
      exact mem_image.mpr ⟨⟨i, hik⟩, mem_univ _, hi⟩
    have h1 : (univ.image f).card ≤ L + 1 :=
      calc (univ.image f).card ≤ (range (L + 1)).card := card_le_card hupper
        _ = L + 1 := card_range _
    have h2 : L + 1 ≤ (univ.image f).card :=
      calc L + 1 = (range (L + 1)).card := (card_range _).symm
        _ ≤ (univ.image f).card := card_le_card hlower
    omega
  have hcard : (univ.image F).card = Fintype.card (closePairGraph a k u).ConnectedComponent := by
    rw [card_image_of_injOn (fun x _ y _ h => hinjF h), card_univ]
  rw [← hcard, himgF, himagef]

/-! ## The refereed theorem

`IsBindingSidon a k u N` is the hypothesis bundle of the refereed claim: `a` lists a
`k`-mark Sidon set inside `{0,…,N-1}` that is *binding* at window `u`, i.e. every distance
`1, …, u-1` is realised by a pair of its marks.  Note that the binding hypothesis is not
used in the proof — the paper's Theorem A is shape-universal — and it is kept in the
statement rather than dropped, so that the Lean theorem is the refereed one and not a
strengthening of it.
-/
def IsBindingSidon (a : ℕ → ℕ) (k u N : ℕ) : Prop :=
  StrictMonoOn a (Set.Iio k) ∧ IsSidonOn a k ∧ a (k - 1) < N ∧
    ∀ d, 1 ≤ d → d ≤ u - 1 → ∃ i j, i < j ∧ j < k ∧ a j - a i = d

/-- **The component budget (paper `thm:compbudget`, Theorem A of the m8 lane).**

A binding `k`-mark Sidon set `A = {a 0, …, a (k-1)} ⊆ {0,…,N-1}` whose close-pair graph
(pairs at distance `< u`) has `c` components satisfies
`C(k-c+1,2) + (c-1)u + C(c-1,2) ≤ N-1`. -/
theorem component_budget {a : ℕ → ℕ} {k u N c : ℕ}
    (hmono : StrictMonoOn a (Set.Iio k)) (hsidon : IsSidonOn a k) (hrange : a (k - 1) < N)
    (hbind : ∀ d, 1 ≤ d → d ≤ u - 1 → ∃ i j, i < j ∧ j < k ∧ a j - a i = d)
    (hcomp : c = Fintype.card (closePairGraph a k u).ConnectedComponent) :
    (k - c + 1).choose 2 + (c - 1) * u + (c - 1).choose 2 ≤ N - 1 := by
  rcases Nat.eq_zero_or_pos k with hk0 | hkpos
  · -- no marks: the graph on `Fin 0` has no components, and the span is 0
    subst hk0
    have hc0 : c = 0 := by
      rw [hcomp]
      exact Fintype.card_eq_zero
    subst hc0
    have h1 : a 0 < N := hrange
    have h2 : (0 - 0 + 1).choose 2 + (0 - 1) * u + (0 - 1).choose 2 = 0 := by simp
    omega
  have hL : (longGapIdx a k u).card + 1 = c := by
    rw [hcomp, card_components hmono hkpos]
  have hmain := component_budget_gaps a k u hmono hsidon
  have hspan : a (k - 1) - a 0 ≤ N - 1 := by omega
  rw [← hL]
  have e1 : k - ((longGapIdx a k u).card + 1) + 1 = k - (longGapIdx a k u).card := by
    have hle : (longGapIdx a k u).card ≤ k - 1 := by
      calc (longGapIdx a k u).card ≤ (range (k - 1)).card :=
            Finset.card_le_card (Finset.filter_subset _ _)
        _ = k - 1 := card_range _
    omega
  have e2 : (longGapIdx a k u).card + 1 - 1 = (longGapIdx a k u).card := by omega
  rw [e1, e2]
  omega

/-! ## The nine four-clique kill rows

A four-clique design has four complete blocks, hence four components, so the budget applies
with `c = 4`.  Each row below is a target `(k, u, N-1)` recorded by the campaign and
proves that *no* binding `k`-mark Sidon set in `{0,…,N-1}` has four components at window
`u` — which is exactly the kill of the design (the blocks themselves are not needed: the
budget is shape-universal).
-/

/-- The `c = 4` kill rule: four components are impossible once the budget exceeds `N-1`. -/
theorem kill_four_components {k u N : ℕ}
    (hN : N - 1 < (k - 4 + 1).choose 2 + (4 - 1) * u + (4 - 1).choose 2) :
    ¬ ∃ a : ℕ → ℕ, IsBindingSidon a k u N ∧
      Fintype.card (closePairGraph a k u).ConnectedComponent = 4 := by
  intro h
  obtain ⟨a, hb, hc⟩ := h
  obtain ⟨hmono, hsidon, hrange, hbind⟩ := hb
  have := component_budget hmono hsidon hrange hbind hc.symm
  omega

/-- `(k,u) = (32,131)`, blocks `(5,11,11,5)`: budget `802 > 617`. -/
theorem kill_32_131 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 32 131 618 ∧
    Fintype.card (closePairGraph a 32 131).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (32,140)`, blocks `(14,8,5,5)`: budget `829 > 674`. -/
theorem kill_32_140 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 32 140 675 ∧
    Fintype.card (closePairGraph a 32 140).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (36,177)`, blocks `(13,13,5,5)`: budget `1062 > 921`. -/
theorem kill_36_177 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 36 177 922 ∧
    Fintype.card (closePairGraph a 36 177).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (36,179)`, blocks `(16,8,6,6)`: budget `1068 > 935`. -/
theorem kill_36_179 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 36 179 936 ∧
    Fintype.card (closePairGraph a 36 179).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (38,203)`, blocks `(5,14,14,5)` (recorded under the old label `k = 36`):
budget `1207 > 1105` (`1140 > 1105` under the old label). -/
theorem kill_38_203 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 38 203 1106 ∧
    Fintype.card (closePairGraph a 38 203).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (40,213)`, blocks `(6,14,14,6)` (recorded under the old label `k = 36`, where
the budget gave the apparent survivor `1170 ≤ 1178`): budget `1308 > 1178`. -/
theorem kill_40_213 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 40 213 1179 ∧
    Fintype.card (closePairGraph a 40 213).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (38,191)`, blocks `(15,11,6,6)`: budget `1171 > 1019`. -/
theorem kill_38_191 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 38 191 1020 ∧
    Fintype.card (closePairGraph a 38 191).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (40,229)`, blocks `(18,10,6,6)`: budget `1356 > 1297`. -/
theorem kill_40_229 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 40 229 1298 ∧
    Fintype.card (closePairGraph a 40 229).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-- `(k,u) = (42,241)`, blocks `(6,15,15,6)`: budget `1467 > 1389`. -/
theorem kill_42_241 : ¬ ∃ a : ℕ → ℕ, IsBindingSidon a 42 241 1390 ∧
    Fintype.card (closePairGraph a 42 241).ConnectedComponent = 4 :=
  kill_four_components (by decide)

/-! ## The `c = 1` specialisation: a `k`-mark Sidon set needs span at least `C(k,2)` -/

/-- **Counting bound.**  A `k`-mark Sidon set of span `s` has `k-1` distinct positive
consecutive gaps, so `C(k,2) ≤ s`.  (This is the `c = 1` case of the budget: no long gap.) -/
theorem counting_bound {a : ℕ → ℕ} {k : ℕ} (hmono : StrictMonoOn a (Set.Iio k))
    (hsidon : IsSidonOn a k) : k.choose 2 ≤ a (k - 1) - a 0 := by
  rcases Nat.eq_zero_or_pos k with hk0 | hkpos
  · subst hk0
    simp
  have hkne : k ≠ 0 := Nat.pos_iff_ne_zero.mp hkpos
  have hshort : ∀ i, i < k - 1 → gap a i < a (k - 1) - a 0 + 1 := by
    intro i hi
    have hpred : k - 1 < k := Nat.sub_one_lt hkne
    have hik : i + 1 < k := lt_of_le_of_lt (Nat.succ_le_of_lt hi) hpred
    have hik' : i < k := lt_trans hi hpred
    have h1 : a (i + 1) ≤ a (k - 1) :=
      hmono.monotoneOn (show i + 1 ∈ Set.Iio k from hik)
        (show k - 1 ∈ Set.Iio k from hpred) (by omega)
    have h2 : a 0 ≤ a i :=
      hmono.monotoneOn (show 0 ∈ Set.Iio k from hkpos)
        (show i ∈ Set.Iio k from hik') (by omega)
    simp only [gap]
    omega
  have hempty : longGapIdx a k (a (k - 1) - a 0 + 1) = ∅ := by
    refine Finset.eq_empty_iff_forall_notMem.mpr ?_
    intro i hi
    simp only [longGapIdx, mem_filter, mem_range] at hi
    have := hshort i hi.1
    omega
  have h := component_budget_gaps a k (a (k - 1) - a 0 + 1) hmono hsidon
  rw [hempty] at h
  simpa using h

end ComponentBudget
