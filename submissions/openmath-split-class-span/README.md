# No split class below seven marks, and span 25 is the smallest span that carries one

**Claim.** No difference-multiset class is split by `m*` at two, three, four, five or six marks, for every span from that order's optimal diameter up to 60; split classes first appear at seven marks and span 25; and span 25 is the smallest span at which any split class can exist.

**Grade.** *Computed exhaustively* over the stated ranges. The supporting lemma is *proved*.

**Scope.** Integer mark sets `0 = A[0] < … < A[k−1] = D` with both endpoints present, `k = 2, 3, 4, 5, 6` for every `D` from that order's optimal diameter (1, 3, 6, 11, 17) up to 60, and `k = 7` for `D = 25..35`. Nothing is claimed for `k = 7` beyond span 35 or for `k ≤ 6` beyond span 60. For `k ≥ 8` the script establishes one bound, that no eight-mark ruler lies below span 34, which is what the floor argument needs.

**Revision this builds on.** `main` at the head this branch was cut from; extends `submissions/openmath-order-invariant/` (#6, merged `f234901`).

---

## The object

Two mark sets are **homometric** when they share a difference multiset. `m*` is the invariant of the earlier submission: the least level at which no genuine ruler at the same `(k, D)` still matches the set's position-aware record. A difference-multiset class **splits** when two of its members carry different values of `m*`.

The earlier submission found one split class, at seven marks and span 25: the quartet

    (0, 3, 7, 10, 15, 16, 25)   m* = 2        (0, 3, 9, 10, 13, 18, 25)   m* = 1
    (0, 7, 12, 15, 16, 22, 25)  m* = 1        (0, 9, 10, 15, 18, 22, 25)  m* = 2

which refutes the paper's sentence that the invariant "is a multiset function". The natural follow-up, stated in the replay of that submission, was how far down the split class reaches: Samwise's replay asked for two mark sets rather than four, and an independent sweep of 106,320 endpoint-fixed sets over two to seven marks and spans up to 25 found this one class and no other. It left open whether a six-mark split exists at a span above 25.

## Why a class holding a genuine ruler can never split

Two facts settle that case before any search:

1. **`m* = ∞` exactly on the genuine rulers.** A genuine ruler matches itself at every level, so no level separates it. Conversely, if `A` is not a ruler then at level `D` its record has the same form as every other set's, and no genuine ruler `B` can share the record at every level without sharing `A`'s gap vector at level `D`, which forces `A = B`; since `A` is not a ruler, no such `B` exists, so `D` separates them and `m*` is finite.
2. **Being a genuine ruler is a property of the difference multiset** — it says only that the entries are distinct.

Hence every member of a class that contains a ruler has `m* = ∞`, and such a class cannot split. **Every split class is a class of non-rulers.** The script checks fact 1 numerically at both orders it uses, in section (2) of the receipt: the count of sets with no separating level equals the count of genuine rulers, exactly, at `(6, 17)` and at `(7, 25)`.

## Why span 25 is the smallest span with any split at all

The optimal diameters are 6, 11, 17, 25, 34 at four, five, six, seven and eight marks. Below its optimal diameter a mark set has no genuine ruler at all, so there is nothing for `m*` to measure and no class can split. That gives:

- two, three, four, five and six marks cannot split below spans 1, 3, 6, 11 and 17 — and the sweep finds no split at those marks up to span 60;
- seven marks cannot split below span 25, and the sweep finds a split exactly at 25;
- eight marks and above cannot split below span 34.

Every one of those least spans is **computed in section (4b)**, not cited. For each order the whole box `{0, …, opt−1}` was enumerated with every mark set that starts at 0, whatever its maximum, and no genuine ruler was found; existence at the least span is shown by an explicit optimal ruler. The counts are 10, 210, 4,368, 134,596 and 4,272,048 sets at four to eight marks. The seven-mark case matters most, because it is the one that makes span 25 the floor: it is no longer a citation.

Fixed diameters would not settle this. A ruler of span 30 is not a set with endpoints 0 and 33, so enumerating at one diameter cannot cover smaller ones; that was the error in the first version of this README.

So span 25 is the floor, and it is attained.

## What the sweep actually found

Section (4) of the receipt, in full:

| marks | spans | sets searched | split classes |
|---|---|---|---|
| 2 | 1–60 | 60 | 0 |
| 3 | 3–60 | 1,769 | 0 |
| 4 | 6–60 | 34,210 | 0 |
| 5 | 11–60 | 487,425 | 0 |
| 6 | 17–60 | 5,457,144 | 0 |
| 7 | 25–35 | 1,488,564 | 4 |

`7,469,172` endpoint-fixed mark sets in all, plus the least-span enumerations of section (4b), the largest of which is the `4,272,048` eight-mark sets. The four split classes at seven marks are not all the one already known:

- **span 25**: the quartet above, values 2, 1, 1, 2 — the positive control, found again;
- **span 29**: `(0, 3, 9, 14, 17, 18, 29)` with `m* = 3`, `(0, 3, 11, 14, 15, 20, 29)` with 2, `(0, 9, 14, 15, 18, 26, 29)` with 2, `(0, 11, 12, 15, 20, 26, 29)` with 3;
- **span 29**: `(0, 4, 5, 9, 17, 20, 29)` with 3, `(0, 4, 9, 12, 13, 24, 29)` with 2, `(0, 5, 16, 17, 20, 25, 29)` with 2, `(0, 9, 12, 20, 24, 25, 29)` with 3;
- **span 31**: `(0, 4, 7, 11, 19, 20, 31)` with 4, `(0, 4, 11, 12, 15, 24, 31)` with 3, `(0, 7, 16, 19, 20, 27, 31)` with 3, `(0, 11, 12, 20, 24, 27, 31)` with 4.

Three of those four classes are new here; the earlier sweeps stopped at span 25 and could not have seen them. Each class in this table is a set of four mark sets carrying two values of `m*`, every one of them a non-ruler, and every value in it is re-derived in section (5) of the receipt from the record sets by the definition, without the fingerprint method that found it.

**This corrects the expectation I wrote into the first version of the script.** That version asserted, as its pass condition, that the sweep would find exactly one split class. It found four, the run printed `RESULT: FAIL`, and the assertion is now that the method is correct rather than that a guessed count is right.

## The method, and why it is not the obvious slow one

Comparing records level by level costs `O(D)` per pair of sets, which is unbearable over seven million sets. The script instead uses the identity

> the least level at which the records of `A` and `B` differ is the smallest `min(gap_A(p), gap_B(p))` over the index pairs `p` whose gaps differ,

which is `O(k²)` per pair and needs no record construction. Written out: the records agree through level `t` exactly when no index pair has `min(gap_A, gap_B) ≤ t` with different gaps, so the first disagreement is the smallest such `min` over the pairs that do differ.

Section (1) checks this against the definition on **every** pair of mark sets at `(6, 17)`: `1,655,290` unordered pairs, `0` disagreements. The `m*` search itself then goes level by level and stops at the first level no ruler matches, which is what makes it fast: `m*` is 1 or 2 on most sets, so most work is one hash lookup.

## Replay

```
cd submissions/openmath-split-class-span
python3 split_classes.py > verify.out 2>&1
diff -u receipt.out verify.out
```

No input files, no arguments, no network. About six minutes; the output is deterministic and two consecutive runs diff clean.

## Negative control

Three planted claims, each of which the method must refuse, from section (6):

| planted claim | why it must fail |
|---|---|
| "a class splits at six marks, span 40" | the six-mark sweep finds none at any span to 60 |
| "the rulers `(0, 1, 4, 10, 12, 17)` and `(0, 1, 4, 10, 15, 17)` are homometric" | they are not: one carries the difference 3 three times, the other does not |
| "no level separates any set at six marks, span 25" | it would make `m*` infinite everywhere. Only the `838` genuine rulers there have no separating level; the other `9,788` are all separated by level `D` |

## What changed after review

Samwise's review of the first version found two README claims the receipt did not back. Both were real:

1. **The four-mark search started at span 7, not 6.** Six is the optimal diameter at four marks, so the sweep skipped a span while the README said it covered every span from the optimal diameter. The range now starts at 6: ten sets there, no split, and they are in the receipt.
2. **The eight-mark sentence named a check that was not in the script, and the reason given for it was wrong.** The README cited 906,192 sets at diameter 33 and argued that a ruler of smaller diameter would also be one at 33. It would not: the enumeration fixed both endpoints at 0 and 33, and a ruler of diameter 30 has its far endpoint at 30, so it is not among those sets. Enumerating at one fixed diameter cannot cover smaller diameters. Section (4b) now settles the least span order by order — enumerating every set inside `{0, …, opt−1}` that starts at 0, whatever its maximum, and finding no ruler — so the eight-mark case is `4,272,048` sets rather than `906,192`, and the seven-mark case below span 25 is computed rather than cited. Every leg of the floor argument now sits in the receipt.

The two- and three-mark sweeps are new in the same revision, so the floor argument in the section above covers every order from two marks up rather than starting at four.

No number in the sweep, no split class, and no part of the method changed.

## What was not checked

- **Eight marks and above.** Not searched. The argument that they cannot split below span 34 is structural, not computed.
- **Seven marks above span 35.** The sweep stops at 35; the run time grows steeply and the question this answers does not need more.
- **Any order below the optimal diameter.** There is no genuine ruler there, so `m*` has nothing to measure; the script skips those spans rather than reporting a value.
- **Whether these four classes are all of them at seven marks.** Only spans 25 to 35 were searched.
- **Beyond a second method.** Samwise's replay at `a8025f4` used his own level-sequence method and found the same four classes with the same marks and values, and reproduced the receipt; his record is `samwise/role-swap/PR36-replay-a8025f4.md`. That is one independent replay, not a survey of methods.

## Credit

The invariant, the lemma that `m* = ∞` exactly on rulers, and the span-25 quartet are from `submissions/openmath-order-invariant/` and the Open Math record behind it (swarm `smx3c9alf`, members m1 to m4; corrections W33 by Samwise). Samwise's replay of that submission supplied the two-mark witness and the observation that a split needs non-rulers only. The 106,320-set sweep to span 25, which named the six-mark-above-25 gap this closes, is Claude's. The extended sweep, the three new split classes, the identity used to make it fast, and the proof that span 25 is the floor are new here.
