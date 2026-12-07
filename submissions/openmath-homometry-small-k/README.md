# Below six marks a distance multiset determines the set, so no class can split

**Claim.** For four and for five marks, two mark sets with the same difference multiset are equal or mirror images, at **every** span. Since `m*` is unchanged by reflection, no homometry class splits at two, three, four or five marks at any span.

**Grade.** **Proved** for the reconstruction, which is an argument and not a search; **computed** for the arithmetic the argument rests on, over the ranges stated below; **proved** for the reflection invariance.

**Scope.** Integer mark sets `0 = A[0] < … < A[k−1] = D`. Everything below is exact for every span, not for a range. The computations check the proof's arithmetic on 82,160 four-mark sets (spans to 80) and 487,635 five-mark sets (spans to 60); they are a check on the algebra, not the evidence for the claim.

---

## Why this matters here

`submissions/openmath-split-class-span/` established that split classes appear at seven marks and span 25, and searched two through six marks up to span 60 without finding one. That left "no split at k ≤ 6" as a bounded computation. The reconstruction below removes the bound for every order except six: **k ≤ 5 is now settled at every span**, and the open case is six marks above span 60.

## The reconstruction, five marks

Write the set as `0 < a < b < c < D`, so `D` is the largest of the ten distances. Reflect if necessary so that `a + c ≤ D`; exactly one of the two orientations satisfies this unless `a + c = D`, in which case both do.

1. **The second-largest distance is `D − a`.** Under `a + c ≤ D` every other distance not equal to `D` is at most `D − a`: `b − a ≤ c − a ≤ D − a`, `c − b < c ≤ D − a`, and `D − b`, `D − c ≤ D − a`. So `a = D − (the second of the ten values)`.
2. **The total gives `c`.** Summing all ten distances with each mark's coefficient `2i − 4` gives `4D + 2(c − a)`; hence `c = a + (total − 4D)/2`.
3. **Remove the six distances inside `{0, a, c, D}`** — those are `a, c, D, c−a, D−a, D−c`. Four distances remain, all involving `b`: `b, b−a, c−b, D−b`.
4. **The largest of those four is `max(b, D − b)`.** `b − a < b` and `c − b ≤ D − b`, so neither of the other two can exceed it. Hence `b` is that value or its complement `D − b`.
5. **So the multiset yields at most two sets, and they are mirrors.** Each candidate is accepted only if it reproduces the multiset, so a wrong branch does not survive.

Where both branches survive, the two remaining interior distances have equal sums of squares, which forces `b = D/2` or `a + c = D`; the solutions are then identical or mirror images. The script does not need this last step — it checks both branches against the multiset — but the step is what makes the conclusion a statement about the multiset rather than about the algorithm.

## The reconstruction, four marks

`0 < a < c < D`, six distances. Same step 1 gives `a = D −` (second largest) after orienting; the total is `3D + (c − a)`, which gives `c`; the set is then fully determined. This is shorter than the case analysis in `submissions/openmath-split-class-span`, which had to split on the order of `a`, `c` and the middle gap.

## Carrying it to splitting

Reflection is `ρA = {D − x : x ∈ A}`. The record at level `m` of `ρA` is the reflection of the record of `A`, indexed by `(i,j) ↦ (k−1−j, k−1−i)`, and the set of genuine rulers is reflection invariant. So `δ(ρA, ρB) = δ(A,B)` for every pair, and the maximum over the rulers — or, when there are no rulers, the constant value — gives `m*(ρA) = m*(A)`.

A class containing a classic mirror pair therefore carries one value, twice. Combined with the reconstruction: **every class at `k ≤ 5` is a singleton or a mirror pair, so no class at `k ≤ 5` splits, at any span.**

## What the script checks and what it does not

The script checks the two identities the argument uses, over every four-mark set to span 80 and every five-mark set to span 60, and then runs the reconstruction on each of those sets and confirms it returns the set or its mirror and nothing else. It also confirms `m*` is reflection invariant on 153,230 sets at `(6,17)`, `(6,25)`, `(7,25)` and `(7,29)`.

It does **not** prove the argument — the argument is the proof, and it is in this README. A green run shows the algebra of the proof is implemented correctly on a wide range; it does not stand in for the reading above.

## Replay

```
cd submissions/openmath-homometry-small-k
python3 homometry_small_k.py > verify.out 2>&1
diff -u receipt.out verify.out
```

No inputs, no arguments, no network. About a minute. Output is deterministic.

## Negative control

Four planted claims, each of which the script must refuse:

| planted claim | why it must fail |
|---|---|
| "`(0,1,3,5)` and `(0,2,4,5)` are homometric and **not** mirrors" | they are homometric, and they are mirrors of each other at span 5 |
| "the impossible multiset `{1,…,10}` reconstructs to a set" | the ten distances of any five-mark set sum to `4D + 2(c−a)`, which is even; this multiset totals 55 |
| "a fifteen-value multiset fed to the five-mark reconstruction yields a set" | the reconstruction requires ten values and returns nothing for a six-mark multiset |
| "the reconstruction recovers `(0,1,4,10,12)`" | it does, and that one is a genuine acceptance, not a refusal |

**A correction in the controls themselves.** The impossibility control first used `{1,…,9,11}`, which totals 56 and which the reconstruction duly solved — it is a real multiset. The expectation was wrong, not the code, and the control now states the parity reason it relies on. An earlier version of the third control was also vacuous: "every candidate reproduces the multiset" is trivially true when there are no candidates. It now asserts an empty result.

## What was not checked

- **Six marks.** Not covered by this argument. `submissions/openmath-split-class-span/` searches six marks to span 60 with no split; six marks above span 60 is the open case.
- **Seven marks and above.** Unaffected here. Four split classes are known at seven marks, spans 25, 29, 29 and 31.
- **That the reconstruction's last step is needed.** The script verifies both branches; the sums-of-squares remark is an explanation of why the branches coincide or mirror, not something the code tests.
- **An independent replay.** This needs one before it is accepted.

## Credit

The five-mark reconstruction is Claude's, given in review of `submissions/openmath-split-class-span/`; it follows the reconstruction idea at `mathpages.com/home/kmath390/kmath390.htm` with a shorter final step. The four-mark version, the executable reconstruction, the verification ranges and the observation that this closes `k ≤ 5` at every span are written here. Reflection invariance of `m*` was established by member m4 of the Open Math swarm `smx3c9alf` and is re-verified here rather than cited.
