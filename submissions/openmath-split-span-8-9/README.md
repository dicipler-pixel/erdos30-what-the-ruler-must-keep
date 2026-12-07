# The least split span at eight and nine marks, and the ruler floors they rest on

**Claim.** The least span carrying a genuine ruler is 6, 11, 17, 25, 34, 44, 55, 72, 85 at four to twelve marks. No homometry class splits at eight marks below span 35 or at nine marks below span 45; one class splits at span 35 and 237 at span 45. The (7,25) split carries a kernel-checked Lean proof term, and four false variants of it are rejected by the kernel.

**Grade.** **Computed exhaustively** for every number here: each least span is an exhaustive negative below it plus an explicit ruler at it, and each split count is an exhaustive enumerations of every mark set at that order and span. **Proved** for the Lean theorem, which is checked by the Lean kernel rather than by a script.

**Scope.** Integer mark sets `0 = A[0] < … < A[k−1] = D` with both endpoints fixed. Least spans for k = 4..12. Split classes for k = 7 at span 25, k = 8 at spans 34 and 35, k = 9 at spans 44 and 45. Nothing is claimed for k = 10 and above on the split question, and nothing at all is claimed about `h(N)`.

---

## Why these belong together

`submissions/openmath-split-class-span/` established that split classes appear at seven marks and span 25, and searched two through six marks without finding one. It could not go higher because two things were missing: the least span at each order, below which no class *can* split, and any computation at eight or nine marks.

This folder supplies both, and they are the same computation at different stages. The least-span table gives the floor; the split census above it answers the question.

## The least span, k = 4..12

| k | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| L(k) | 6 | 11 | 17 | 25 | 34 | 44 | 55 | 72 | 85 | 106 |

The thirteen-mark row is run by `run_k13.sh`, kept out of `run.sh` because it takes
about twelve minutes against `run.sh`'s five. Its lower half is an exhaustive
negative over 5,759,734,473 nodes; its upper half is the ruler
`0 2 5 25 37 43 59 70 85 89 98 99 106`, whose 78 differences are all distinct.

Each row is settled by two runs of `least_span k D`: at `D = L(k) − 1` the search reports **NO RULER**, an exhaustive negative over every increasing sequence from 0 with span at most that bound and pairwise distinct differences; at `D = L(k)` it reports **RULER EXISTS** and prints one, for example `0 1 4 10 12 17` at six marks and `0 2 6 24 29 40 43 55 68 75 76 85` at twelve.

The search prunes only on the span bound, so a negative is a proof of nonexistence at that bound rather than a failed attempt. The four through eight rows are the same values `openmath-split-class-span` uses; the nine through twelve rows are new to the record.

## The split census

| marks | span | mark sets | rulers | classes with ≥2 members | split classes |
|---|---|---|---|---|---|
| 7 | 25 | 42,504 | 10 | 21,248 | **1** |
| 8 | 34 | 1,107,568 | 2 | 553,491 | 0 |
| 8 | 35 | 1,344,904 | 18 | 672,097 | **1** |
| 9 | 44 | 32,224,114 | 2 | 16,110,115 | 0 |
| 9 | 45 | 38,320,568 | 8 | 19,158,910 | **237** |

The seven-mark row is the positive control: it must reproduce the known quartet and values `2, 1, 1, 2`, and it does.

**At eight marks, span 35:**

    0 4  7 11 19 20 23 35   m* = 2        0  4 12 15 16 19 28 35   m* = 1
    0 7 16 19 20 23 31 35   m* = 1        0 12 15 16 24 28 31 35   m* = 2

**At nine marks, span 45**, the first of the 237 classes:

    0  5  6 11 16 22 29 34 45   m* = 1     0  6 11 16 17 22 29 40 45   m* = 2
    0 11 16 23 29 34 39 40 45   m* = 1     0  5 16 23 28 29 34 39 45   m* = 2

Every one of the 238 split classes across both orders has the same shape: four members, two values, differing by one. That is consistent with the pairing constraint and the reflection invariance proved elsewhere in this lane, but it is one span at each order and is not generalised here.

So the least split span is **35 at eight marks** and **45 at nine**, both landing one above the least span carrying a ruler at that order — as they must, since below it there is no ruler for `m*` to be measured against.

## An independent source for the table

OEIS **A003022**, "length of shortest (or optimal) Golomb ruler with `n` marks",
offset 2, begins `1, 3, 6, 11, 17, 25, 34, 44, 55, 72, 85, 106, …` — so `a(4..13)`
is exactly the table above, **ten values, all ten agreeing**. That is an external
curated source for numbers this folder computes from scratch, and it was not
consulted while any of the searches ran: the thirteen-mark search finished, and the
agreement was found afterwards. The value it predicted, `a(13) = 106`, was then
confirmed here by exhaustive negative at 105 and an explicit ruler at 106.

The agreement is evidence, not a proof, and the folder does not lean on it: every
row stands on its own exhaustive negative and its own witness.

## The Lean certificate

`lean/Cert.lean` defines mark sets, records, rulers, `m*` and `delta` from the problem statement and proves

    split_at_25 : ∃ A B, A ∈ marksets 7 25 ∧ B ∈ marksets 7 25 ∧
        delta A = delta B ∧ isRuler A = false ∧ isRuler B = false ∧
        mstar 7 25 A = some 2 ∧ mstar 7 25 B = some 1

by `native_decide`. That is the central witness of this whole lane — two homometric non-rulers with different `m*` — carrying a proof term rather than a script's word. The same file machine-checks the reflection-orbit structure of all four seven-mark split classes.

`lean/CertNegative.lean` states four falsehoods: the two `m*` values swapped, a near-miss homometry claim against `(0,3,9,10,13,18,26)`, and the claim that `(0,3,7,10,15,16,25)` is a ruler. The kernel rejects all four, and `run.sh` requires that rejection rather than tolerating it.

**One packaging detail that has bitten this lane before.** `CertNegative.lean` imports `Cert`, so `Cert.olean` must exist first. The command is

    cd lean
    LEAN_PATH=".:${LEAN_PATH}" lean -o Cert.olean Cert.lean
    LEAN_PATH=".:${LEAN_PATH}" lean CertNegative.lean      # must fail

Without the `-o` step the second command fails on module resolution, not on the mathematics — which looks like a passing negative control and is not one. `run.sh` does it in the right order and distinguishes the two failures.

## Replay

```
cd submissions/openmath-split-span-8-9
sh run.sh > verify.out 2>&1
diff -u receipt.out verify.out
```

About five minutes, dominated by the two nine-mark enumerations. Requires `g++`; the last two sections additionally require Lean with Mathlib on `LEAN_PATH`, which this environment sets. The committed `receipt.out` is this script's output.

## Negative control

- **The least-span search is checked against cases with slack.** L(5)=11: at span 10 it must report NO RULER, at 11 it must find one and print it. A search that always answered "no" would pass the negatives and fail this.
- **The split census is checked against the known answer.** (7,25) must yield exactly 42,504 sets, 10 rulers, 21,248 multi-member classes and one split with values `2,1,1,2`. A census that missed classes or mis-computed `m*` would not reproduce that.
- **The Lean negative control** must be rejected, and `run.sh` fails if it is accepted.

## What was not checked

- **k = 10 and above on the split question.** Not attempted. L(10) = 55 is established, so the floor exists; the census at 10 marks is roughly 1.4 billion mark sets by the pattern of the counts above and was out of reach here.
- **The nine-mark listing in the receipt.** `run.sh` regenerates `k9_45.out` from the current source and requires it byte-identical to the committed file, so all 237 classes are checked by the replay. The receipt prints the count, the class sizes, the value sets, a sha256 of the listing, and the first and last classes; it does not print all 1,185 lines.
- **That the pairing constraint forces the four-member shape.** Observed at every class at spans 25, 35 and 45; not proved here.
- **Independence of the least-span table from the swarm.** The nine through twelve values were first reported by a swarm member; they are recomputed here from scratch by a different method with an explicit witness at each order, so the numbers stand on this folder's code, not on that report.

## Credit

The least-span table for four through eight marks is used by `submissions/openmath-split-class-span/`; the extension to twelve, the split census at eight and nine marks, and the Lean certificate were produced in swarms `smxcktww8` (members m6, m8, m4, m2) and `smxcku3d1` during the adversarial audit of this lane. Every number above was recomputed here with the code in this folder, and the grade is the grade of that recomputation, not of the reports.
