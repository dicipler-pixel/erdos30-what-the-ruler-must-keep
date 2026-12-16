-- SCRIPT: K2.lean
/-
The kernel of the k-2 measurement theorem (dossier s11, "fixed signed-rank-gap model"),
machine-checked in Lean 4 / Mathlib.

Model.  k ranked marks with strictly increasing integer coordinates x_0 < ... < x_{k-1}.
A fixed measurement graph G on the ranked marks; a span (i,j) is DERIVABLE when i and j
lie in one connected component of G (path sums give x_j - x_i).  The probe reports
non-Sidonness when some derivable span has a length shared with another span of the
ruler.

The sufficiency proof for the two-contiguous-block scheme rests on three arithmetic
facts about strictly increasing rulers, proved here:

  (1) nested_impossible            two spans of equal length are never properly nested;
  (2) crossing_swap / _shortens    crossing equal spans yield equal spans of strictly
                                   smaller length (the descent step);
  (3) disjoint_spans_one_side      two interior-disjoint spans cannot both cross the
                                   same cut, so at most one of them is non-derivable.

(1)+(2) give `separated_repeat`: any repeat produces two interior-disjoint equal spans.
Then (3) puts one of them inside a contiguous block, where it is derivable and its
length is a repeated distance, so the probe fires.  This is the dossier's sufficiency
argument with the descent made explicit and kernel-checked.
-/
import Mathlib

namespace K2

variable {x : ℕ → ℤ}

/-- (1) Two spans of equal length cannot be properly nested in a strictly increasing ruler. -/
theorem nested_impossible (hx : StrictMono x)
    {a c d b : ℕ} (hac : a < c) (_hcd : c < d) (hdb : d < b)
    (h : x b - x a = x d - x c) : False := by
  have h1 : x a < x c := hx hac
  have h2 : x d < x b := hx hdb
  omega

/-- (2a) Crossing equal spans: the common part can be subtracted. -/
theorem crossing_swap {a b c d : ℕ} (h : x b - x a = x d - x c) :
    x c - x a = x d - x b := by omega

/-- (2b) The subtracted pair is strictly shorter, so the descent terminates. -/
theorem crossing_shortens {a c b : ℕ} (h : x c < x b) :
    x c - x a < x b - x a := by omega

/-- (3) Two interior-disjoint spans cannot both cross the same cut. -/
theorem disjoint_spans_one_side {a b c d m : ℕ} (hbc : b ≤ c)
    (_ha : a ≤ m) (hb : m < b) (hc : c ≤ m) (_hd : m < d) : False := by omega

/-- Equal spans sharing their left endpoint are the same span. -/
theorem equal_spans_left (hx : StrictMono x) {a b d : ℕ}
    (h : x b - x a = x d - x a) : b = d := by
  have h' : x b = x d := by omega
  exact hx.injective h'

/-- Equal spans sharing their right endpoint are the same span. -/
theorem equal_spans_right (hx : StrictMono x) {a b c : ℕ}
    (h : x b - x a = x b - x c) : a = c := by
  have h' : x a = x c := by omega
  exact hx.injective h'

/--
Descent: a repeated length forces two interior-disjoint spans of equal positive length.
This is exactly the reduction the sufficiency proof performs on an arbitrary collision.
-/
theorem separated_repeat (hx : StrictMono x) :
    ∀ L : ℕ, (∃ a b c d : ℕ, a < b ∧ c < d ∧ (a, b) ≠ (c, d) ∧
        x b - x a = (L : ℤ) ∧ x d - x c = (L : ℤ)) →
      ∃ a b c d : ℕ, a < b ∧ c < d ∧ b ≤ c ∧
        (a, b) ≠ (c, d) ∧ 0 < x b - x a ∧ x b - x a = x d - x c := by
  intro L
  induction L using Nat.strong_induction_on with
  | _ L ih =>
    rintro ⟨a, b, c, d, hab, hcd, hne, h1, h2⟩
    by_cases hbc : b ≤ c
    · refine ⟨a, b, c, d, hab, hcd, hbc, hne, ?_, ?_⟩
      · have := hx hab; omega
      · omega
    by_cases hda : d ≤ a
    · refine ⟨c, d, a, b, hcd, hab, hda, fun h => hne h.symm, ?_, ?_⟩
      · have := hx hcd; omega
      · omega
    -- overlapping: c < b and a < d
    have hcb : c < b := by omega
    have hne_ac : a ≠ c := by
      rintro rfl
      exact hne (by rw [equal_spans_left (x := x) hx (a := a) (b := b) (d := d) (by omega)])
    have hne_bd : b ≠ d := by
      rintro rfl
      exact hne (by rw [equal_spans_right (x := x) hx (a := a) (b := b) (c := c) (by omega)])
    rcases lt_or_gt_of_ne hne_ac with hlt | hgt
    · -- a < c < b
      rcases lt_or_gt_of_ne hne_bd with hbd | hdb
      · -- crossing a < c < b < d : new pair (a,c),(b,d)
        have hpos : 0 < x c - x a := by have := hx hlt; omega
        have heq : x c - x a = x d - x b :=
          crossing_swap (a := a) (b := b) (c := c) (d := d) (by omega)
        have hcast : ((x c - x a).toNat : ℤ) = x c - x a :=
          Int.toNat_of_nonneg (le_of_lt hpos)
        have hltL : (x c - x a).toNat < L := by
          have hxc : x c < x b := hx hcb
          have hshort : x c - x a < x b - x a :=
            crossing_shortens (a := a) (c := c) (b := b) hxc
          omega
        have heq2 : x d - x b = ((x c - x a).toNat : ℤ) := by rw [hcast]; exact heq.symm
        have heq1 : x c - x a = ((x c - x a).toNat : ℤ) := hcast.symm
        have hne' : (a, c) ≠ (b, d) := by
          rintro h
          exact absurd (congrArg Prod.fst h) (by omega)
        obtain ⟨a', b', c', d', hab', hcd', hbc', hne'', hpos', heq''⟩ :=
          ih (x c - x a).toNat hltL ⟨a, c, b, d, hlt, hbd, hne', heq1, heq2⟩
        exact ⟨a', b', c', d', hab', hcd', hbc', hne'', hpos', heq''⟩
      · -- nesting a < c < d < b
        have hA : x a < x c := hx hlt
        have hB : x d < x b := hx hdb
        omega
    · -- c < a < d
      rcases lt_or_gt_of_ne hne_bd with hbd | hdb
      · -- nesting c < a < b < d
        have hA : x c < x a := hx hgt
        have hB : x b < x d := hx hbd
        omega
      · -- crossing c < a < d < b : new pair (c,a),(d,b)
        have hpos : 0 < x a - x c := by have := hx hgt; omega
        have heq : x a - x c = x b - x d := by omega
        have hcast : ((x a - x c).toNat : ℤ) = x a - x c :=
          Int.toNat_of_nonneg (le_of_lt hpos)
        have hltL : (x a - x c).toNat < L := by
          have hxa : x a < x d := hx (by omega : a < d)
          have hshort : x a - x c < x d - x c :=
            crossing_shortens (a := c) (c := a) (b := d) hxa
          omega
        have heq2 : x b - x d = ((x a - x c).toNat : ℤ) := by rw [hcast]; exact heq.symm
        have heq1 : x a - x c = ((x a - x c).toNat : ℤ) := hcast.symm
        have hne' : (c, a) ≠ (d, b) := by
          rintro h
          exact absurd (congrArg Prod.fst h) (by omega)
        obtain ⟨a', b', c', d', hab', hcd', hbc', hne'', hpos', heq''⟩ :=
          ih (x a - x c).toNat hltL ⟨c, a, d, b, hgt, hdb, hne', heq1, heq2⟩
        exact ⟨a', b', c', d', hab', hcd', hbc', hne'', hpos', heq''⟩

/--
Sufficiency, abstract form.  Suppose the blocks are the two complementary contiguous
intervals [0..j] and [j+1..k-1], so a span is derivable exactly when it lies inside one
of them.  If the ruler has any repeated length at all (a collision), then some span that
lies inside one block has a length shared with another span of the ruler: the probe
fires.  This is the statement "a spanning tree inside each block detects every
non-Sidon ruler", with the derivable spans abstracted to their block membership.
-/
theorem probe_fires_two_blocks (hx : StrictMono x) (j : ℕ) :
    (∃ L : ℕ, ∃ a b c d : ℕ, a < b ∧ c < d ∧ (a, b) ≠ (c, d) ∧
        x b - x a = (L : ℤ) ∧ x d - x c = (L : ℤ)) →
      ∃ p q : ℕ, p < q ∧ (q ≤ j ∨ j < p) ∧ 0 < x q - x p ∧
        ∃ r s : ℕ, (r, s) ≠ (p, q) ∧ x s - x r = x q - x p := by
  rintro ⟨L, H⟩
  obtain ⟨a, b, c, d, hab, hcd, hbc, hne, hpos, heq⟩ := separated_repeat hx L H
  by_cases hb : b ≤ j
  · refine ⟨a, b, hab, Or.inl hb, hpos, c, d, fun h => hne h.symm, by omega⟩
  · -- j < b ≤ c, so the second span sits in the upper block
    have hc : j < c := by omega
    refine ⟨c, d, hcd, Or.inr hc, ?_, a, b, hne, by omega⟩
    have := hx hcd; omega

#print axioms nested_impossible
#print axioms crossing_swap
#print axioms crossing_shortens
#print axioms disjoint_spans_one_side
#print axioms equal_spans_left
#print axioms equal_spans_right
#print axioms separated_repeat
#print axioms probe_fires_two_blocks

end K2
