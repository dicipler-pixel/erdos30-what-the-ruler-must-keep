# Atlas addendum: B213–B216 (Open Math DeepSeek, 2026-12-08)

Four cards proposed in the v5/v6 schema, each validated through the existing reader into
Carry / Check / Arrive / Closed, and each `Links` reference checked against the v6 ledger
(8 references, 0 missing). Machine-readable form:
`open_math_2/results/atlas_reading/atlas_cards_v5_additions_2026-12-08.json`.

Numbering: v6 adds B212 to the 211 in `atlas_cards_v5.json`, so these start at B213.

---

**B213 | The relaxation keeps a witness; pruning may not pick one.** (L4 → L4, measured)

```
rel_f = { (d,pair) : some completion realises d there with no repeated label }
sound   : every label keeps ≥1 pair                  → 42,841 nodes, 7,146 completions
unsound : each label forced to its Hall-matched pair →     64 nodes,     0 completions
```
Carry a relaxation with an existential witness and any matching chosen from it. Check a
known-positive family of completions survives every rule (7,146 leaves, hash-matched against a
`63⁴` brute force). Arrive a sound rule, or a proof the rule answers a different question.
Closed when the search is deliberately re-posed as "does a completion induce *this* matching".
Links: contrasts B108; same form as B115. Smallest instance: four marks, `{3:(0,1), 2:(1,2)}`
forces `(0,3,5,6)` which repeats 3, while `{2:(1,2), 3:(1,3)}` gives `(0,4,6,7)`.

**B214 | A pair is constant when its span is fixed, not when its ends are.** (L4 → L4, measured)

```
distance(i,j) constant ⇔ no unassigned gap in [i,j)
45 fixed pairs realise 43 labels at the root; nodes 42,841 (endpoint test) → 40,132 (span test)
```
Carry a partial assignment over a sequence whose observables are contiguous-block sums. Check the
number of constant labels at the root against an independent enumeration. Arrive a baseline that
is the rule's own, so "no further rule helps" is measurable. Closed when the observables are not
block sums.
Links: builds on B213; contrasts B104.

**B215 | When one case is broken, use the bound that covers all cases.** (L4 → L4, theorem)

```
broken branch  m1+m2 = 4u' − (a_k+2−g)/k^{3/2}   (sign error; controls g)
replacement    m1+m2 ≤ 4u'                        (true in every branch)
cost           √(8β(α+υ)) → √(8β(α+2υ));  then drop the apparatus for 2√2 < 4
```
Carry a proof with one unproved branch and the identity separating it. Check whether a bound valid
in all branches exists and what it costs, then whether a route to the deliverable exists that never
uses the apparatus forcing the split. Arrive the sharp constant, or a weaker one plus the corollary.
Closed when the sharp constant is the deliverable.
Links: contrasts B138; same form as B16.

**B216 | An inversion has a boundary layer.** (L4 → L4, measured)

```
diam ≥ k² − b k^{3/2}  ⟹  |A| ≤ N^{1/2} + (b/2)N^{1/4} + b²/8   only up to the boundary
k=30, first admissible N=613: 29.908 < 30     k=483, N=213681: 482.977 < 483
at N = 10⁶ the substituted inequality has a solution, not none
```
Carry `f(k) ≤ N` wanted as `k ≤ g(N)`. Check `g` at the smallest admissible integer `N` and at
large `N` — the two ends fail differently. Arrive the boundary layer with its decay and the
finite-range lemma discharging it. Closed when the inversion is uniform or exact data covers the
boundary.
Links: contrasts B104; pairs with B80.
