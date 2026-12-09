import Mathlib

open Finset

namespace GolombCount

lemma shift_sum (k γ u : ℕ) :
    (∑ q ∈ (Finset.range u) ×ˢ (Finset.range u),
      if q.1 = q.2 then k else γ) = k * u + γ * u * (u - 1) := by
  classical
  rw [Finset.sum_product]
  have h (i : ℕ) (hi : i ∈ Finset.range u) :
      (∑ j ∈ Finset.range u, if i = j then k else γ) = k + γ * (u - 1) := by
    rw [Finset.sum_ite]
    have heq : {j ∈ Finset.range u | i = j} = {i} := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_singleton]
      constructor
      · rintro ⟨_, h⟩
        exact h.symm
      · rintro rfl
        exact ⟨by simpa using hi, rfl⟩
    have hne : {j ∈ Finset.range u | ¬i = j} = (Finset.range u).erase i := by
      ext j
      simp only [Finset.mem_filter, Finset.mem_range, Finset.mem_erase]
      aesop
    rw [heq, hne]
    simp [hi, Nat.mul_comm]
  rw [Finset.sum_congr rfl h]
  simp only [Finset.sum_const, Finset.card_range, nsmul_eq_mul, Nat.mul_add]
  ac_rfl

end GolombCount

namespace GolombCount

def layers (A : Finset ℕ) (u : ℕ) : Finset (ℕ × ℕ) := A ×ˢ Finset.range u

def collisions (A : Finset ℕ) (u : ℕ) : Finset ((ℕ × ℕ) × (ℕ × ℕ)) :=
  (layers A u ×ˢ layers A u).filter fun z => z.1.1 + z.1.2 = z.2.1 + z.2.2

def differences (A : Finset ℕ) (d : ℕ) : Finset (ℕ × ℕ) :=
  (A ×ˢ A).filter fun p => p.1 + d = p.2

lemma collision_fiber_card_le {A : Finset ℕ} {γ : ℕ}
    (hγ : ∀ d : ℕ, 0 < d → (differences A d).card ≤ γ)
    (u : ℕ) (q : ℕ × ℕ) :
    ((collisions A u).filter fun z => (z.1.2, z.2.2) = q).card ≤
      if q.1 = q.2 then A.card else γ := by
  classical
  rcases q with ⟨i, j⟩
  by_cases hij : i = j
  · subst j
    simp only [if_pos rfl]
    apply Finset.card_le_card_of_injOn (fun z => z.1.1)
    · intro z hz
      simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
        Finset.mem_product, Finset.mem_range] at hz
      simp only [Finset.mem_coe]
      exact hz.1.1.1.1
    · intro z hz w hw hzw
      rcases z with ⟨⟨a, i'⟩, ⟨b, j'⟩⟩
      rcases w with ⟨⟨a', i''⟩, ⟨b', j''⟩⟩
      simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
        Finset.mem_product, Finset.mem_range, Prod.mk.injEq] at hz hw
      dsimp at hzw
      subst a'
      have hi' : i' = i := hz.2.1
      have hj' : j' = i := hz.2.2
      have hi'' : i'' = i := hw.2.1
      have hj'' : j'' = i := hw.2.2
      subst i'; subst j'; subst i''; subst j''
      have hab : a = b := by omega
      have hab' : a = b' := by omega
      subst b; subst b'
      rfl
  · simp only [if_neg hij]
    rcases lt_or_gt_of_ne hij with hijlt | hjilt
    · refine le_trans ?_ (hγ (j - i) (by omega))
      apply Finset.card_le_card_of_injOn (fun z => (z.2.1, z.1.1))
        (t := differences A (j - i))
      · intro z hz
        rcases z with ⟨⟨a, i'⟩, ⟨b, j'⟩⟩
        simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
          Finset.mem_product, Finset.mem_range, Prod.mk.injEq] at hz
        simp only [Finset.mem_coe, differences, Finset.mem_filter,
          Finset.mem_product]
        have hi' : i' = i := hz.2.1
        have hj' : j' = j := hz.2.2
        subst i'; subst j'
        exact ⟨⟨hz.1.1.2.1, hz.1.1.1.1⟩, by omega⟩
      · intro z hz w hw hzw
        rcases z with ⟨⟨a, i'⟩, ⟨b, j'⟩⟩
        rcases w with ⟨⟨a', i''⟩, ⟨b', j''⟩⟩
        simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_product,
          layers, Finset.mem_range, Prod.mk.injEq] at hz hw
        have hi' : i' = i := hz.2.1
        have hj' : j' = j := hz.2.2
        have hi'' : i'' = i := hw.2.1
        have hj'' : j'' = j := hw.2.2
        subst i'; subst j'; subst i''; subst j''
        simp only [Prod.mk.injEq] at hzw
        rcases hzw with ⟨rfl, rfl⟩
        rfl
    · refine le_trans ?_ (hγ (i - j) (by omega))
      apply Finset.card_le_card_of_injOn (fun z => (z.1.1, z.2.1))
        (t := differences A (i - j))
      · intro z hz
        rcases z with ⟨⟨a, i'⟩, ⟨b, j'⟩⟩
        simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
          Finset.mem_product, Finset.mem_range, Prod.mk.injEq] at hz
        simp only [Finset.mem_coe, differences, Finset.mem_filter,
          Finset.mem_product]
        have hi' : i' = i := hz.2.1
        have hj' : j' = j := hz.2.2
        subst i'; subst j'
        exact ⟨⟨hz.1.1.1.1, hz.1.1.2.1⟩, by omega⟩
      · intro z hz w hw hzw
        rcases z with ⟨⟨a, i'⟩, ⟨b, j'⟩⟩
        rcases w with ⟨⟨a', i''⟩, ⟨b', j''⟩⟩
        simp only [Finset.mem_coe, Finset.mem_filter, Finset.mem_product,
          layers, Finset.mem_range, Prod.mk.injEq] at hz hw
        have hi' : i' = i := hz.2.1
        have hj' : j' = j := hz.2.2
        have hi'' : i'' = i := hw.2.1
        have hj'' : j'' = j := hw.2.2
        subst i'; subst j'; subst i''; subst j''
        simp only [Prod.mk.injEq] at hzw
        rcases hzw with ⟨rfl, rfl⟩
        rfl

lemma collisions_card_le {A : Finset ℕ} {γ : ℕ}
    (hγ : ∀ d : ℕ, 0 < d → (differences A d).card ≤ γ) (u : ℕ) :
    (collisions A u).card ≤ A.card * u + γ * u * (u - 1) := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise
    (f := fun z => (z.1.2, z.2.2))
    (t := Finset.range u ×ˢ Finset.range u) (by
      intro z hz
      simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
        Finset.mem_product, Finset.mem_range] at hz ⊢
      exact ⟨hz.1.1.2, hz.1.2.2⟩)]
  calc
    _ ≤ ∑ q ∈ Finset.range u ×ˢ Finset.range u,
        if q.1 = q.2 then A.card else γ := by
      apply Finset.sum_le_sum
      intro q _
      exact collision_fiber_card_le hγ u q
    _ = _ := shift_sum A.card γ u

end GolombCount

namespace GolombCount

def support (A : Finset ℕ) (u : ℕ) : Finset ℕ :=
  (layers A u).image fun p => p.1 + p.2

lemma sum_multiplicity (A : Finset ℕ) (u : ℕ) :
    (∑ s ∈ support A u, ((layers A u).filter fun p => p.1 + p.2 = s).card) =
      (layers A u).card := by
  classical
  exact (Finset.card_eq_sum_card_image (fun p : ℕ × ℕ => p.1 + p.2) (layers A u)).symm

lemma sum_sq_multiplicity (A : Finset ℕ) (u : ℕ) :
    (∑ s ∈ support A u,
      ((layers A u).filter fun p => p.1 + p.2 = s).card ^ 2) =
        (collisions A u).card := by
  classical
  rw [Finset.card_eq_sum_card_fiberwise
    (f := fun z : (ℕ × ℕ) × (ℕ × ℕ) => z.1.1 + z.1.2)
    (t := support A u) (by
      intro z hz
      simp only [Finset.mem_coe, collisions, layers, Finset.mem_filter,
        Finset.mem_product] at hz
      apply Finset.mem_image_of_mem
      simpa only [layers, Finset.mem_product] using hz.1.1)]
  apply Finset.sum_congr rfl
  intro s hs
  rw [pow_two, ← Finset.card_product]
  congr 1
  ext z
  simp only [collisions, layers, Finset.mem_filter, Finset.mem_product]
  aesop

lemma dilated_cauchy (A : Finset ℕ) (u : ℕ) :
    (layers A u).card ^ 2 ≤ (support A u).card * (collisions A u).card := by
  classical
  have h := sq_sum_le_card_mul_sum_sq
    (s := support A u)
    (f := fun s => ((layers A u).filter fun p => p.1 + p.2 = s).card)
  rw [sum_multiplicity, sum_sq_multiplicity] at h
  exact h

lemma dilated_energy_bound {A : Finset ℕ} {γ : ℕ}
    (hγ : ∀ d : ℕ, 0 < d → (differences A d).card ≤ γ) (u : ℕ) :
    (A.card * u) ^ 2 ≤
      (support A u).card * (A.card * u + γ * u * (u - 1)) := by
  calc
    (A.card * u) ^ 2 = (layers A u).card ^ 2 := by simp [layers]
    _ ≤ (support A u).card * (collisions A u).card := dilated_cauchy A u
    _ ≤ _ := Nat.mul_le_mul_left _ (collisions_card_le hγ u)

end GolombCount

namespace GolombCount

lemma support_card_le_of_split {A : Finset ℕ} {c g D : ℕ}
    (hsplit : ∀ a ∈ A, a ≤ c ∨ c + g ≤ a)
    (hmax : ∀ a ∈ A, a ≤ D) (hcg : c + g ≤ D) (u : ℕ) :
    (support A u).card ≤ D - g + 2 * u := by
  classical
  calc
    (support A u).card ≤
        (Finset.range (c + u) ∪ Finset.Ico (c + g) (D + u)).card := by
      apply Finset.card_le_card
      intro s hs
      simp only [support, layers, Finset.mem_image, Finset.mem_product,
        Finset.mem_range] at hs
      rcases hs with ⟨⟨a, i⟩, ⟨haA, hi⟩, rfl⟩
      rcases hsplit a haA with hleft | hright
      · simp only [Finset.mem_union, Finset.mem_range]
        left
        omega
      · simp only [Finset.mem_union, Finset.mem_Ico]
        right
        exact ⟨by omega, by have := hmax a haA; omega⟩
    _ ≤ (Finset.range (c + u)).card + (Finset.Ico (c + g) (D + u)).card :=
      Finset.card_union_le _ _
    _ = D - g + 2 * u := by
      simp only [Finset.card_range, Nat.card_Ico]
      omega

lemma counting_inequality_of_split {A : Finset ℕ} {c g D γ : ℕ}
    (hsplit : ∀ a ∈ A, a ≤ c ∨ c + g ≤ a)
    (hmax : ∀ a ∈ A, a ≤ D) (hcg : c + g ≤ D)
    (hγ : ∀ d : ℕ, 0 < d → (differences A d).card ≤ γ) (u : ℕ) :
    (A.card * u) ^ 2 ≤
      (D - g + 2 * u) * (A.card * u + γ * u * (u - 1)) := by
  calc
    _ ≤ (support A u).card * (A.card * u + γ * u * (u - 1)) :=
      dilated_energy_bound hγ u
    _ ≤ _ := Nat.mul_le_mul_right _ (support_card_le_of_split hsplit hmax hcg u)

end GolombCount

namespace GolombCount

/-- The natural-number form of the Golomb-ruler counting inequality.  The split
need not be at a largest gap.  The right endpoint of the split is a mark, and
`hmax` identifies `D` as an upper bound for all marks. -/
theorem golomb_ruler_counting_inequality {A : Finset ℕ} {D c g γ : ℕ}
    (hmax : ∀ a ∈ A, a ≤ D)
    (hsplit : ∀ a ∈ A, a ≤ c ∨ c + g ≤ a)
    (hright : c + g ∈ A)
    (hγ : ∀ d : ℕ, 0 < d → (differences A d).card ≤ γ) (u : ℕ) :
    (A.card * u) ^ 2 ≤
      (D - g + 2 * u) * (A.card * u + γ * u * (u - 1)) :=
  counting_inequality_of_split hsplit hmax (hmax _ hright) hγ u

#print axioms shift_sum
#print axioms collision_fiber_card_le
#print axioms collisions_card_le
#print axioms sum_multiplicity
#print axioms sum_sq_multiplicity
#print axioms dilated_cauchy
#print axioms dilated_energy_bound
#print axioms support_card_le_of_split
#print axioms counting_inequality_of_split
#print axioms golomb_ruler_counting_inequality

end GolombCount
