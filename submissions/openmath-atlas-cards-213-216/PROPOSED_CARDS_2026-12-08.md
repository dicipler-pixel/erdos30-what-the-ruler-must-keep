# Four proposed Atlas cards from 2026-12-08, and three candidates I rejected

Schema copied from the v5 catalogue (`atlas_cards_v5.json`, cards B1–B211): id, layer pair,
class pair, grade, hero, a name, a statement block, a one-line mechanism, a prose paragraph,
`1 Carry / 2 Check / 3 Arrive / Closed when`, and `Links`. Layer names as the catalogue uses
them: L1 Subspace, L2 Spectrum, L3 Wall, L4 Census, L5 Memory, L6 Volume, L7 Realizations.

Everything below is measured on this machine today unless the card says otherwise. Nothing
here is a claim about `h(N)`.

---

## A. A necessary condition may not choose the witness

`id="B213"> B213 L4 → L4 L4 L4 Census → Census measured theorem`

**Name.** The relaxation keeps *a* witness; pruning must never pick *one*.

```
rel_f = { (d, pair) : ∃ completion realising d at that pair, no repeat ≤ L }
sound     : every label keeps ≥ 1 surviving pair            → 42,841 nodes, 7,146 completions
unsound   : each label forced to its Hall-matched pair      →    64 nodes,     0 completions
```

**Mechanism.** A matching is one witness out of the many a clean completion may induce; fixing
it turns a necessary condition into a sufficiency test for the wrong object.

**Why it holds.** A clean completion realises each label at exactly one pair, so the filtered
relation is satisfied at every leaf — but *which* pair is not determined by the relation.
Committing the Hall matching asks "is there a completion inducing **this** matching", which is
strictly stronger than the question the search is answering. The 669× speedup is the measure
of how much was thrown away, not of how much was gained.

**How to cross.** 1 **Carry** a relaxation with an existential witness, plus a matching selected
from it (Hall, greedy, any). 2 **Check** a known-positive family of completions survives every
rule: here 7,146 leaves, hash-matched against an independent `63⁴` brute force. 3 **Arrive** a
sound rule, or a demonstration that the rule answers a different question.

**Closed when.** The search is deliberately re-posed as "does a completion induce this
matching" — the question changes, and then the speed is real.

**Links.** contrasts B108 *same local record, opposite futures* (the record does not fix the
future; here the relation does not fix the witness). same form as B115 *three distances lose
the triangle's orientation* — an object that forgets a choice cannot recover it.

---

## B. Determined means no free variable in the span

`id="B214"> B214 L4 → L4 L4 L4 Census → Census measured theorem`

**Name.** A pair is constant when its span is fixed, not when its endpoints are.

```
distance(i,j) constant  ⇔  no unassigned gap in [i, j)
here: 45 pairs inside the fixed block realise 43 labels at the root, invisible to a
      test that asks "are both endpoints assigned?"
nodes under order a,b,c,d: 42,841 (endpoint test) → 40,132 (span test)
```

**Mechanism.** In a partially built sequence the observable is a sum over a contiguous block;
its determinacy is a property of the block, not of its ends.

**Why it holds.** The endpoints of a pair can both be unassigned while every gap between them
is fixed, in which case the distance is already known — and it must be counted, because it can
already collide with a label. Counting only endpoint-assigned pairs under-reports the constant
labels by 43 at the first branching level.

**How to cross.** 1 **Carry** a partial assignment over a sequence whose observables are
contiguous-block sums. 2 **Check** the number of constant labels at the root against an
independent enumeration (here 43, from the 45 fixed pairs). 3 **Arrive** a baseline node count
that is actually the rule's, so that "no additional rule helps" is measurable.

**Closed when.** The observables are not block sums, or nothing is free.

**Links.** builds on B213. contrasts B104 *silence is certified by finitely many moments* — there
the finite test is complete; here a finite-looking test (both endpoints) is incomplete.

---

## C. Widen the split before repairing the branch

`id="B215"> B215 L4 → L4 L4 L4 Census → Census theorem`

**Name.** When one case is broken, use the bound that covers all cases.

```
broken branch : m1 + m2 = 4υ′ − (a_k+2−g)/k^{3/2}   (sign error; controls g)
replacement   : m1 + m2 ≤ 4υ′                        (true in every branch)
cost          : √(8β(α+υ))  →  √(8β(α+2υ))      [corollary 4−b → 2√6−b]
then          : drop the apparatus entirely,
                g ≤ (2√2 − b)k^{3/2}/γ + 2         and 2√2 < 4 recovers 4−b
```

**Mechanism.** A case split is a partition of the hypothesis space; a bound valid on all of it
makes the partition unnecessary, at the price of a constant.

**Why it holds.** The defect lived in the sharp identity that separated the two cases. Replacing
it by the crude inequality costs only the parameter `υ` → `2υ` under a square root, which the
τ-slide then optimises back to a valid constant. The second move — dropping the WT parametrisation
and arguing from the ruler and the diameter hypothesis alone — recovers the paper's corollary
constant by a route that never creates the split.

**How to cross.** 1 **Carry** a proof with one unproved branch and the identity that separates
it. 2 **Check** whether a bound valid in all branches exists, and what it costs; then whether a
route to the *deliverable* exists that never uses the apparatus that forced the split. 3
**Arrive** either the sharp constant (a repair) or a weaker one plus the corollary recovered.

**Closed when.** The sharp constant *is* the deliverable, or the branch is refuted rather than
repaired — then this is not the move.

**Links.** contrasts B138 *at r = 3 the count proves nothing there* — the same willingness to
name where a method stops. same form as B16 *a direction costs one channel*.

---

## D. An inversion has a boundary layer

`id="B216"> B216 L4 → L4 L4 L4 Census → Census measured theorem`

**Name.** Asymptotic constants invert; explicit ones do not, without a boundary term.

```
diam(𝒜) ≥ k² − b k^{3/2}      ⟹?     |𝒜| ≤ N^{1/2} + (b/2)N^{1/4} + (b²/8)
at k = 30, first admissible N = 613 :  √613 + 0.945·613^{1/4} + 0.447 = 29.908 < 30
at k = 483, first admissible N = 213681 :                            482.977 < 483
at N = 10⁶ the paper's substituted inequality has a solution, not none
```

**Mechanism.** The additive constant is `c²/2` in the limit; at each finite `k` the inverse fails
on the boundary integer by `O(1)` that decays to 0.

**Why it holds.** The diameter bound is a lower bound on `N` in terms of `k`; inverting it asks
for the largest `k` at a given `N`, and that inverse is a *different function* whose error term
is not the reciprocal of the original. The constant is right and the uniform statement is not.
A `k`-independent finite-range argument (here: the exact values `L(k)` for `k ≤ 28`) is what
covers the boundary.

**How to cross.** 1 **Carry** an inequality `f(k) ≤ N` wanted as `k ≤ g(N)`. 2 **Check** `g` at
the smallest admissible integer `N` for several `k`, and at large `N` — the two ends fail for
different reasons. 3 **Arrive** the boundary layer, stated with its decay, and the finite-range
lemma that discharges it.

**Closed when.** The inversion is proved uniform in `k`, or the boundary is covered by exact data.

**Links.** contrasts B104 (a finite certificate that really is complete). pairs with B80 *the
census counted and the entropy computed share no machinery* — two routes to one number must
agree on the range where both apply.

---

# Three candidates I rejected

- **"A sharp negative should exhibit its near-miss."** True and useful (the 12-mark lemma is
  settled by four reductions plus the witness `0 2 6 24 29 40 43 55 68 75 76 85` covering 1..47),
  but B138 already carries "Closed when r = 3 the count proves nothing there" and the extremal
  card family (B1, B16, B18, B60, B75–77, B90, B95) covers exhibited extremality. Not a new
  mechanism.
- **"A machine-verified no-solutions claim must print its substitution."** A special case of D,
  and it is a reporting rule rather than a method; it belongs in D's Check step, not as a card.
- **"Three independent formalisations beat one."** Methodology of judging, not mathematics; it
  is already the rule the ledger uses and does not transfer to a problem.

---

## Numbering, corrected (2026-12-08)

The first draft of this file numbered these B212–B215. **B212 already exists**: the v6 edition
adds it beyond the 211 in `atlas_cards_v5.json` — see
`archive/private-dev-2026-12-06/addenda/atlas-v6-dot/Atlas_v6_Erdos30_Read_and_Replay.md`,
which pins v6 at 3,195,292 bytes, SHA-256 `7edcacbd…`, and records that "all B1–B211 card
bodies are byte-identical to v5; v6 adds B212"). So the four cards are **B213–B216**, and
`make_cards_2026-12-08.py` now emits those ids and prints the v6 conflict check.

That also gives card A a natural `pairs with`: v6's B212 is the address-selection card (the one
the coordinator's ledger credits, with B132, with "an optimal address-selection rule for a
specific collision checker"). B213 is its soundness counterpart: selecting addresses is fine,
committing a witness is not.

## The files

- `make_cards_2026-12-08.py` — writes `atlas_cards_v5_additions_2026-12-08.json` in the v5 schema
  and validates each card through `card_reader.py`'s own parser, requiring all four of
  Carry / Check / Arrive / Closed to be non-empty. Output today: 4 cards, 0 missing fields.
- `atlas_cards_v5_additions_2026-12-08.json` — the cards themselves, ready to merge as keys
  `213`–`216`.
