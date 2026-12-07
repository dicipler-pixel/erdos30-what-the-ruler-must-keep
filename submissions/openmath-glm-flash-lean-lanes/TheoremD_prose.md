# Theorem D — window moments are labels at separations

**Lane d10, swarm smx5pk3zn, member m9. Grade: DERIVED (proof complete below; not merely measured).**
Source of the statement: `R/.scratch/light-ledger-lean/results/master_record/builder_breaker/true_r1/BUILD_TRUE_R1.md`
§3.4 (file line 138), where it is graded *derived*; campaign check `check_moment_identity.py`, 144/144 cases.

## Notation and conventions (these are the shared definitions the other lanes should import)

* `A ⊆ ℤ` **finite and non-empty**, written in increasing order `a_0 < a_1 < … < a_{k−1}`, `k = |A|`.
  (No Sidon hypothesis anywhere in this theorem. The Sidon case is the one Theorem A uses.)
* `u ≥ 1` an integer (the *window length*).
* The **window at `t`** is `I_t = [t, t+u−1] ∩ ℤ`, and the **window count** is
  `a_t = #(A ∩ I_t) = #{i : t ≤ a_i ≤ t+u−1}`.
* The **window set** is `T = {t ∈ ℤ : a_0 − u + 1 ≤ t ≤ a_{k−1}} = [a_0−u+1, a_{k−1}] ∩ ℤ`; it has
  `|T| = a_{k−1} − a_0 + u`. This is exactly the set of windows meeting `A`. In the Theorem-A setting
  (`A ⊆ {0,…,N−1}` with `0 ∈ A`) the campaign's range `t = −(u−1), …, N−1` contains `T`, and the extra
  windows have `a_t = 0`, so they contribute 0 to every moment below: **the theorem holds verbatim over
  the campaign's range `t = −(u−1) … N−1`.** (Side remark, used by the ledger: `#T = N+u−1` iff `a_{k−1} = N−1`
  and `a_0 = 0`.)
* `C(n, r)` is the binomial coefficient with the standard conventions `C(n,0) = 1` and `C(n,r) = 0` for `r > n`
  (so `C(n,r) = 0` automatically when `n < r`).

## Theorem D (indexed form — the ledger's statement)

For every finite non-empty `A ⊆ ℤ`, every `u ≥ 1` and every integer `r ≥ 2`:

  Σ_{t ∈ T} C(a_t, r)  =  Σ_{0 ≤ i < j ≤ k−1,  a_j − a_i < u}  (u − (a_j − a_i)) · C(j − i − 1, r − 2).

For `r = 1` the same left side is `k·u` (each mark lies in exactly `u` windows of the range `T`), and the
right side of the displayed formula is not asserted (`C(·,−1)` is undefined).

## Theorem D (pair form — the version formalised in Lean, `TheoremD.lean`)

For every finite non-empty `A ⊆ ℤ`, every `u ≥ 1` and every `r ≥ 2`:

  Σ_{t ∈ T} C(a_t, r)  =  Σ_{i ∈ A} Σ_{j ∈ A, i < j, j−i < u}  (u − (j − i)) · C( #{x ∈ A : i < x < j}, r − 2 ).

The two forms are equal by the strictly-increasing relabelling `i ↦ i`, `j ↦ j`: for `i < j` the set
`A ∩ (a_i, a_j)` is exactly `{a_{i+1}, …, a_{j−1}}`, of cardinal `j − i − 1`.

## Corollary (r = 2) — Theorem D subsumes the pair identity of Theorem A

For every finite non-empty `A ⊆ ℤ` and every `u ≥ 1`:
`Σ_t C(a_t,2) = Σ_{d=1}^{u−1} (u−d)·m(d)`, where `m(d) = #{ {x,y} ⊆ A : |x−y| = d }` is the number of
*unordered* pairs at lag `d`. (In the theorem's sum put `r = 2`, `C(·,0) = 1`.) For Sidon `A` one has
`m(d) = r(d) ∈ {0,1}` (the ledger's lag indicator), so the right side is the ledger's
`P(u) = Σ_{d<u}(u−d) r(d)`, and this is precisely the identity `Σ_t a_t² = k u + 2 P(u)` of Theorem A
(since `Σ a_t² = Σ a_t + 2 Σ C(a_t,2)`). **Consequence for the campaign: the r = 2 moment is blind
(it sees only the lag multiset), the r ≥ 3 moments are the first positional data** (`C(j−i−1, r−2)`
weights a pair by the number of marks between its ends), which is the "ordered light reader" tag.

## Proof

Write `P = {(t,S) : t ∈ T, S ⊆ A ∩ I_t, |S| = r}`.

1. **Fibre over t.** For fixed `t`, the number of `S` with `S ⊆ A ∩ I_t` and `|S| = r` is `C(a_t, r)`.
   Hence `|P| = Σ_{t∈T} C(a_t,r)`.

2. **Fibre over S.** Swap the roles of `t` and `S`: for fixed `S ⊆ A` with `|S| = r ≥ 2` let
   `i = min S`, `j = max S`. Then `S ⊆ I_t` iff `t ≤ i` and `j ≤ t+u−1`, i.e. iff
   `t ∈ [j−u+1, i]`. That interval is non-empty iff `j − i < u`, and then it has exactly
   `i − (j−u+1) + 1 = u − (j−i)` integer points. (All of them lie in `T`: `j ≥ a_0` gives
   `j−u+1 ≥ a_0−u+1`, and `i ≤ a_{k−1}`.) So the fibre over `S` has `u−(j−i)` points when `j−i < u`
   and is empty otherwise.

3. **Fibre over the endpoints.** For `i < j` in `A`, an `r`-element `S ⊆ A` with `min S = i`, `max S = j`
   is exactly `{i, j} ∪ S'` with `S' ⊆ A ∩ (i,j)`, `|S'| = r−2`; this is a bijection, so there are
   `C(#(A ∩ (i,j)), r−2)` of them.

Summing the puffwise count of step 2 over the `S` classified in step 3 gives the pair form; relabelling
gives the indexed form. ∎

Remarks on the hypotheses: `r ≥ 2` is needed only so that `min S`, `max S` exist and are distinct;
non-empty `A` is needed for `T` to be non-empty and for `min`, `max` to exist; `u ≥ 1` is needed so that a
window is an interval of `u` integers. Nothing about Sidon, Golomb or optimality is used — the theorem is
a pure double count and holds for *every* finite set of integers.

## Verification (this session, exact integer arithmetic)

`verify_theoremD.py` (this directory), run on `record_witnesses.txt` (copy of
`R/.scratch/light-ledger-lean/results/erdos30/G_excess/results/record_witnesses.txt`,
sha256 `bb239be66ce8f4803bcf3e4eaf0cc0b376664eb5a968cb999bf2c2fe3e758b7e`, 168 rulers, k ≤ 3792,
L ≤ 14,252,535):

* **22,812 cases, 0 failures.**
* Exhaustive (every `u = 1 … diam+2`, every `r = 1 … 6`) on all 22 record rulers with diameter ≤ 400 and on
  9 further sets — the homometric pair R, S of BUILD §3.3, R translated by 100, randomised-greedy Sidon sets
  with k = 8 (in [0,60)), k = 12 (in [0,140)) and k = 18 (in [0,400)), random arbitrary sets with k = 6 and 15,
  a singleton, a two-point set, the interval 0…11 and the arithmetic progression 0,7,…,56 —
  **21,642 cases in all 34 test sets**.
* Sampled on 15 of the 146 larger record rulers (every tenth one): `u ∈ {1,2,3,5,10,20,50,100}` for `r = 1…6`,
  plus 15 random `u` for `r = 1` and 15 random `u` for `r = 2`: 1,170 cases.
* Three independent implementations of the left side agree in every exhaustive case: a literal rewrite of the
  definition, a breakpoint sweep (`a_t` is constant between the points `a_i+1` and `a_i−u+1`), and the closed form
  `Σ_t C(a_t,2) = u·N(u) − S(u)` with `N(u) = #{(pairs with lag < u)}`. Two independent right sides
  (indexed and pair form) are compared in every case with `r ≥ 2`.
* Reproduced ledger readings: `Σ_t C(a_t,3)` over `u = 2…31` for the homometric pair starts
  R: 0,0,0,0,0,0,1,2,3,… and S: 0,0,0,0,0,0,0,0,1,…, and separates them at exactly **12 of 30** windows
  (BUILD §3.3 says 12 of 30); `Σ_t C(a_t,2)` separates them at **0 of 30** (BUILD §3.3: 0 of 30);
  `Σ_t a_t² = 140 = 140` at `u = 12` (blind, as Theorem C requires).
* The campaign's own `check_moment_identity.py` (144 of 144) could not be run verbatim here — it hardcodes
  `/home/claude/...` paths — see `campaign_check_rerun.log` for the re-run of a copy with only those paths changed.

## Lean formalisation (this session) — `TheoremD.lean`, 506 lines, no `sorry`, compiles

Command: `lean TheoremD.lean` (cwd = this directory).  Wall time ~4 min on a contended 4-core VM;
the module set is deliberately light (`Mathlib.Data.Int.Interval`, `Finset.{Card,Filter,Basic,Max,
Powerset,Prod}`, `Algebra.BigOperators.Group.Finset.{Basic,Sigma}`, `Order.Interval.Finset.Defs`,
`Lean.Elab.Tactic.Omega`).

Formalised statement (the **pair form**, which is the indexed form after relabelling):

```lean
theorem window_moment (A : Finset ℤ) (u : ℕ) (hA : A.Nonempty) (hu : 1 ≤ u) {r : ℕ} (hr : 2 ≤ r) :
    ∑ t ∈ starts A u hA, (act A u t).choose r
      = ∑ p ∈ (A.product A).filter (fun p => p.1 < p.2),
          ((u : ℤ) - (p.2 - p.1)).toNat *
            ((A.filter (fun x => p.1 < x ∧ x < p.2)).card).choose (r - 2)
```

with the definitions

```lean
def win (A : Finset ℤ) (u : ℕ) (t : ℤ) : Finset ℤ := A.filter (fun x => t ≤ x ∧ x ≤ t + (u:ℤ) - 1)
def act (A : Finset ℤ) (u : ℕ) (t : ℤ) : ℕ := (win A u t).card
def starts (A : Finset ℤ) (u : ℕ) (hA : A.Nonempty) : Finset ℤ :=
  Finset.Icc (A.min' hA - ((u:ℤ) - 1)) (A.max' hA)
```

`(z.toNat)` is the `⁺` of the prose: a pair with `p.2 − p.1 ≥ u` contributes `0`, so the extra
condition `p.2 − p.1 < u` is carried by the weight and is stated separately only in
`window_second_moment`.  Other formalised statements: `card_ends_fibre` (step 3),
`sum_choose_eq_sum_windows` (steps 1–2), `sum_windows_eq_sum_pairs` (step 3 summed, i.e. the
endpoint-fibre sum), `filter_starts_eq` + `card_filter_starts` (`#windows through S`),
`window_second_moment` (`r = 2`, with the explicit `lag < u` filter), `sum_act` (`r = 1`):
`∑ t ∈ starts, act A u t = A.card * u`.

**Axiom footprint** (`#print axioms`, in the same file, kernel output on compile):

```
'Erdos30.window_moment'        depends on axioms: [propext, Classical.choice, Quot.sound]
'Erdos30.window_second_moment' depends on axioms: [propext, Classical.choice, Quot.sound]
'Erdos30.sum_act'              depends on axioms: [propext, Classical.choice, Quot.sound]
'Erdos30.card_ends_fibre'      depends on axioms: [propext, Classical.choice, Quot.sound]
```

**Kernel-checked concrete instances** (the second half of the file, all `by decide`, so independent
of the theorem): the homometric pair R, S of §3.3 with the exact ledger lists
`Σ_t C(a_t,3) = 0,0,0,0,0,0,1,2,3,…` (R) and `0,0,0,0,0,0,0,0,1,…` (S) for `u = 2,…,31`;
`Σ_t C(a_t,2)` equal for R and S at **every** `u = 2,…,31` (blindness at `r = 2`); the `r = 3`
moment separating them at exactly **12 of those 30** windows; the identity on the exact optimal
rulers with 12, 20 and 28 marks (record_witnesses.txt) at the six window lengths of
`check_moment_identity.py` for `r = 2,3,4,5`; and `∑_t a_t = k·u` on the 28-mark ruler at `u = 585`.

Honest limits.  (i) The Lean statement is the pair form; the ledger's `C(j−i−1, r−2)` indexed form
is the same assertion after the relabelling `i ↦ a_i`, whose only input is
`A ∩ (a_i,a_j) = {a_{i+1},…,a_{j−1}}`; I did **not** formalise that relabelling as a separate
`window_moment_indexed`, so the ledger's exact indexing is prose-level, not kernel-level.
(ii) `r = 1` is formalised separately (`sum_act`), since `C(·,−1)` is undefined.  (iii) `u = 0` is
excluded by the hypothesis `1 ≤ u` although the identity survives it (`a_t = 0` and every weight is
`0`); the hypothesis is kept to match the prose.

## Practical notes for the other lanes (Lean environment of this VM)

* `import Mathlib` is heavy under 16-way contention; a targeted import set works and compiles this
  file in ~4 min.  `omega` is **`Lean.Elab.Tactic.Omega`** here, *not* `Mathlib.Tactic.Omega`
  (that olean does not exist in `/opt/mathlib`), and `norm_num` is not available without its module.
* The big-operator notation `∑ x in s, f` is **not** available in this version; use `∑ x ∈ s, f`
  (`open scoped BigOperators` does not help — the `in` form fails to parse).
* `lean file.lean` here writes no `.olean`, so a second file cannot `import` the first without
  `LEAN_PATH` games: put the checks in the same file.
* `decide` on sums over long `Finset.Icc` ranges needs `set_option maxRecDepth 1000000`.
