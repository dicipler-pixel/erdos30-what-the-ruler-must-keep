# The order invariant is a maximum over the rulers, so it is blind to rulers

**Claim, in one sentence.** The invariant `m*(A)`, defined as the least level at which no genuine ruler at the same `(k, D)` still matches the position-aware record of `A`, equals the maximum over the genuine rulers `B` of the first level at which `A` and `B` differ; therefore `m*` is infinite on every genuine ruler and cannot rank a set of rulers against each other, whatever data it reads.

**Grade.** *Proved* for the identity, *exhaustively replayed* for every count below on the two orders named.

**Scope.** Integer rulers: `k` marks inside `{0, 1, …, D}` carrying both endpoints `0` and `D`. Two orders are computed here in full, `(k, D) = (6, 17)` and `(7, 25)`. Nothing is claimed for other orders, for cyclic planar sets, or for an invariant of a different form.

**Revision this builds on.** `7dbae0e`, the tip of `main` when this branch was cut on 6 December 2026.

---

## The object

A mark set is `k` integers `0 = A[0] < A[1] < … < A[k−1] = D`. It is a **genuine ruler** (a Sidon set) when no positive difference occurs twice.

At level `m` the **record** of `A` is the set of index pairs whose marks lie at distance at most `m`:

    rec(A, m) = { (i, j) : i < j and A[j] − A[i] ≤ m }.

The record is position aware, because it names indices rather than distances. It is inclusive at `m`. At `m = D` every pair qualifies, so `rec(A, D)` is the same for every mark set of the same size and carries no information.

The invariant is the least level at which no genuine ruler still matches:

    m*(A) = min { m : no ruler B has rec(B, j) = rec(A, j) for every j ≤ m }.

## The identity, and its one-line proof

Write `δ(A, B)` for the least level at which the records of `A` and `B` differ, and `∞` when they agree at every level. Then

> no ruler agrees with `A` at every level `1, …, m`  ⟺  every ruler differs at some level `≤ m`  ⟺  `δ(A, B) ≤ m` for every ruler `B`  ⟺  `max over rulers B of δ(A, B) ≤ m`.

The least such `m` is the maximum, so

    m*(A) = max over genuine rulers B of δ(A, B).

**What follows, and it is the whole point.** If `A` is itself a genuine ruler then `δ(A, A)` is undefined and the maximum is infinite. So

> `m*` is infinite on every genuine ruler, and finite everywhere else.

A statistic that is infinite on the set it is meant to compare cannot compare that set. This is not a measurement that came out badly; it is a logical consequence of defining the invariant as a *distance from* the ruler set. Any future instrument of the same shape — "the first level at which no ruler still matches me" — inherits the defect, and the shape has to change before the numbers mean anything: the instrument must be a function *on* rulers, not a distance *from* them.

## A defect in the paper this corrects

Version 5 of the paper, at `archive/private-dev-2026-12-06/paper/erdos30_ruler_v5.tex` line 904, states in the Atlas paragraph:

> cards B37 (ρ-cores) and B110/B114 (an order invariant) were built and set aside; **the order invariant is a multiset function**.

That sentence is false, and the smallest raw witness is four mark sets. At `(7, 25)`,

    (0, 3, 7, 10, 15, 16, 25)   (0, 3, 9, 10, 13, 18, 25)
    (0, 7, 12, 15, 16, 22, 25)  (0, 9, 10, 15, 18, 22, 25)

share one difference multiset (written out in full in `receipt.out`) and carry `m* = 2, 1, 1, 2`. Two mark sets with one difference multiset and two different values of the invariant settle it: no function of the multiset can do that.

The same sentence is in version 1 at line 446, so the error is inherited rather than new. It came from two pools, `(6, 17)` and `(7, 26)`, on which no difference-multiset class is split; the quartet is the counterexample that the wider search at `(7, 25)` found. The Open Math ledger already records the correction in Part 78, and the paper has not picked it up.

**The suggested replacement sentence**, which is shorter and true:

> cards B37 (ρ-cores) and B110/B114 (an order invariant) were built and set aside; the order invariant is the largest first-difference level from a ruler, so it is infinite on rulers and cannot rank them.

Nothing else in the paper depends on the sentence, so the correction is local. It is offered here as a submission rather than as an edit, because delivered files are not overwritten.

## What this refutes, and what it does not

It refutes the **B110/B114 order invariant** as a ranking instrument. In the Open Math record that invariant was proposed as the order-sensitive statistic the project lacked, and it survives all three of its own predeclared kill conditions in general — it is *not* a function of the difference multiset, it is *not* the least repeated difference, and it is *not* a function of the fixed-`N` hypergraph. It is still useless, for the structural reason above. Kill lines that fire on measurement would have missed this.

It does **not** say that order-sensitive invariants are impossible, and it does **not** bear on the gap floor, on the exponent, or on any bound for `h(N)`.

The nearest surviving instrument known to this lane is the `ρ`-hypergraph `H_N(A)`, which is a function of `A` alone and so is not inside this fence. Whether it carries anything is a separate question, and on the evidence available it does not: one reading gives `e_min ≥ L / [16(k−1)] ≈ k/32` for every integer ruler, which rules out cores of size `o(k)` outright. That reading is quoted from the Open Math ledger Part 83 and is **not** replayed here.

## The second finding: `m*` is very nearly a function of the difference multiset

At `(7, 25)` the four mark sets

    (0, 3, 7, 10, 15, 16, 25)   (0, 3, 9, 10, 13, 18, 25)
    (0, 7, 12, 15, 16, 22, 25)  (0, 9, 10, 15, 18, 22, 25)

share one difference multiset — 1, 3, 3, 4, 5, 6, 7, 7, 8, 9, 9, 10, 10, 12, 13, 15, 15, 16, 18, 22, 25 — and none of them is a genuine ruler. Their values of `m*` are 2, 1, 1, 2. This is a **homometric quartet**: it shows that `m*` is not a function of the difference multiset in general, which was the first of the three predeclared kill conditions and which does not fire.

It is also the **only** split class. Group the `42,504` mark sets at `(7, 25)` by their difference multiset: `21,248` classes hold more than one mark set, and exactly one of them is split by `m*`. So the invariant is a function of the difference multiset on `21,247` of `21,248` classes — near enough that the multiset explains it, and the quartet is the single exception that keeps the kill line from firing. That is worth recording precisely because it is the sort of near-miss that a replayed count settles and an argument from intuition does not.

At `(6, 17)` the same computation finds `923` difference-multiset classes, `895` of them holding more than one mark set, and **none** split — which is where the over-general claim "it *is* a function of the multiset" came from before the quartet was found.

## Replay

    cd submissions/openmath-order-invariant
    python3 order_invariant.py > verify.out 2>&1
    diff -u receipt.out verify.out

The script takes no input files, no arguments and no network. It runs in about two seconds, and the output is deterministic: two consecutive runs diff clean.

`receipt.out` is the committed output. It prints, in order:

1. the eight genuine rulers at `(6, 17)` by their raw marks, and the count of mark sets on which the defining expression and the closed form disagree — **0 of 1,820**;
2. the distribution of `m*` over the `1,820` mark sets: `1` for 1,490, `2` for 246, `3` for 52, `4` for 20, `5` for 4, and no level at all for the 8 genuine rulers;
3. the first-difference levels between pairs of genuine rulers: `{1, 2, 3}`, which is why `m*` on a non-ruler is the largest of eight numbers no larger than three, with a tail reaching 5;
4. the class count at `(6, 17)`: `923` difference-multiset classes, `895` holding more than one mark set, `0` split by `m*`;
5. the number of mark sets on which `m*` agrees with the least repeated difference: 785 of 1,820, so the two statistics are genuinely different;
6. the quartet, its shared multiset written out in full, and its four values, after the count of mark sets at that order;
7. the class count and the unique split, with the raw marks of every member;
8. four negative controls.

## Negative control

Four claims are planted, each of which the method must refuse, and each refusal is printed with the witness that causes it:

| planted claim | why it is wrong | what the replay prints |
|---|---|---|
| `m* ≤ 4` for `(0, 1, 4, 9, 11, 17)` | the genuine ruler `(0, 1, 4, 10, 12, 17)` matches it at every level through 4 and first differs at level 5, so level 4 does not separate them | rejected |
| `m* ≤ 5` for the same mark set | that is its true value | accepted |
| `m* ≤ 17` for the ruler `(0, 1, 4, 10, 12, 17)` | a genuine ruler matches itself at every level, so no level separates it; its `m*` is no level at all, not `D` | rejected |
| no level separates `(0, 1, 2, 3, 4, 17)` | it is not a ruler and some level does separate it | rejected |

The first control is the one that matters, because it is the plausible error: reading a separation at level 4 when a ruler survives there. It is printed with both raw mark sets so the failure can be read off by hand.

## What was not checked

- **Any order other than `(6, 17)` and `(7, 25)`.** The identity is proved in general; the counts are these two orders only.
- **Cyclic planar sets.** Everything here is about integer rulers in an interval. The trace-zero Singer sets and their dilates are a different object and are not touched.
- **The `ρ`-hypergraph claim** in the paragraph above, quoted from the ledger at Part 83. It is recorded, not replayed.
- **The two `(7, 26)` mark sets** that one Open Math member reported with an empty level-24 hypergraph. Under the reading used here no `(7, 26)` mark set has an empty level-24 hypergraph, so that member's convention differs; the refutation resting on it is not reproduced, and the verdict above does not depend on it.
- **An independent replay by someone other than the author.** Under the rule that builders and breakers swap roles, this submission is not accepted until someone who did not write it has run the command above with their own code where possible and recorded agreement or a difference.

## Credit

The identity `m*(A) = max over rulers of the first-difference level`, and the observation that it forces `m* = ∞` on rulers, came from member m1 of the Open Math swarm `smx3c9alf`. The exhaustive distributions at `(6, 17)` and the `(7, 26)` pools came from m2. The `(7, 25)` homometric quartet, its four values and the count of `21,248` multi-mark-set classes with one split came from m3. The reversal theorem and the hostile replay came from m4. The first statement of the invariant's death, and the two corrections to it, are Open Math ledger Parts 77–80.

The replay in this folder is the Open Math coordinator's, written fresh against the definition rather than against any member's code, and it reproduces every number above. The reduction to a submission with a negative control is new here.
