# The least split span at eight and nine marks, and the ruler floors they rest on

**Claim.** The least span carrying a genuine ruler is 6, 11, 17, 25, 34, 44, 55, 72, 85, 106 at four to thirteen marks. No homometry class splits at eight marks below span 35 or at nine marks below span 45; one class splits at span 35 and 237 at span 45. The (7,25) split carries a kernel-checked Lean proof term, and seven false propositions about this lane are rejected by the kernel, each paired with the true statement it negates and accepted in the same run.

**Grade.** **Computed exhaustively** for every number here: each least span is an exhaustive negative below it plus an explicit ruler at it, and each split count is an exhaustive enumeration of every mark set at that order and span. **Proved** for the Lean theorem, checked by the Lean kernel from `propext`, `Classical.choice` and `Quot.sound` together with `native_decide`'s trusted-evaluation axiom. `#print axioms Marks.split_at_25` returns exactly
`[propext, Classical.choice, Quot.sound, split_at_25._native.native_decide.ax_1_1]`: no `sorryAx`, no `admit`, and no axiom of this project. The fourth entry is the whole caveat — `native_decide` means the kernel trusts the compiled evaluator for one closed proposition, so "Proved" here means kernel-checked modulo that evaluation, not a proof from the three standard axioms alone.

**Scope.** Integer mark sets `0 = A[0] < … < A[k−1] = D` with both endpoints fixed. Least spans for k = 4..13. Split classes for k = 7 at span 25, k = 8 at spans 34 and 35, k = 9 at spans 44 and 45. Nothing is claimed for k = 10 and above on the split question, and nothing at all is claimed about `h(N)`.

---

## Why these belong together

`submissions/openmath-split-class-span/` established that split classes appear at seven marks and span 25, and searched two through six marks without finding one. It could not go higher because two things were missing: the least span at each order, below which no class *can* split, and any computation at eight or nine marks.

This folder supplies both, and they are the same computation at different stages. The least-span table gives the floor; the split census above it answers the question.

## The least span, k = 4..13

| k | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|---|---|---|
| L(k) | 6 | 11 | 17 | 25 | 34 | 44 | 55 | 72 | 85 | 106 |

The thirteen-mark row is run by `run_k13.sh`, kept out of `run.sh` because it takes
about twelve minutes against `run.sh`'s five. Its lower half is an exhaustive
negative over 5,759,734,473 nodes; its upper half is the ruler
`0 2 5 25 37 43 59 70 85 89 98 99 106`, whose 78 differences are all distinct.

Each row is settled by two runs of `least_span k D`: at `D = L(k) − 1` the search reports **NO RULER**, an exhaustive negative over every increasing sequence from 0 with span at most that bound and pairwise distinct differences; at `D = L(k)` it reports **RULER EXISTS** and prints one, for example `0 1 4 10 12 17` at six marks and `0 2 6 24 29 40 43 55 68 75 76 85` at twelve.

The search prunes only on the span bound, so a negative is a proof of nonexistence at that bound rather than a failed attempt. The four through eight rows are the same values `openmath-split-class-span` uses; the nine through thirteen rows are new to the record.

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

So the least split span is **35 at eight marks** and **45 at nine**.

An empty ruler pool rules out a split, and it rules one out *below the first ruler span only*. If no genuine ruler has `(k,D)` then no ruler agrees with any mark set of that span at level 1, so every `m*` is 1 and no class of that span can split. The argument says nothing about the first ruler span itself: there the pool is nonempty, `m*` is a maximum over real rulers, and whether a class splits is a computation. Above, the census decides it — `(8,34)` and `(9,44)` each carry 2 rulers and 0 split classes.

It is also not a law that the first split sits one span above the first ruler span. At seven marks the first ruler span **is** the least split span: span 25 carries 10 rulers and the quartet. What holds in general is only the weaker statement that the least split span is at least the least ruler span.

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

by `native_decide`. That is the central witness of this whole lane — two homometric non-rulers with different `m*` — carrying a proof term rather than a script's word. The term is checked from the three standard axioms plus `native_decide`'s trusted evaluation, as the Grade says. The same file machine-checks the reflection-orbit structure of all four seven-mark split classes.

### The seven controls

`lean/Control1.lean` … `lean/Control7.lean` are the negative controls: seven cases, one file each. Every file states one **true** proposition and then one **false** one, both by `native_decide`, so the acceptance of the first is checked in the same run that requires the second to be rejected.

| file | true — must be accepted | false — must be rejected |
|---|---|---|
| `Control1` | `mstar 7 25 [0,3,7,10,15,16,25] = some 2` | `mstar 7 25 [0,3,7,10,15,16,25] = some 1` |
| `Control2` | `mstar 7 25 [0,3,9,10,13,18,25] = some 1` | `mstar 7 25 [0,3,9,10,13,18,25] = some 2` |
| `Control3` | `delta [0,3,7,10,15,16,25] = delta [0,3,9,10,13,18,25]` | `delta [0,3,7,10,15,16,25] = delta [0,3,9,10,13,18,26]` |
| `Control4` | `isRuler [0,3,7,10,15,16,25] = false` | `isRuler [0,3,7,10,15,16,25] = true` |
| `Control5` | `mstar 7 25 [0,1,4,10,18,23,25] = none` | `mstar 7 25 [0,1,4,10,18,23,25] = some 1` |
| `Control6` | `(rulers 7 24).length = 0` | `(rulers 7 24).length = 1` |
| `Control7` | `mstar 6 22 [0,2,4,12,16,22] = some 2` | `mstar 6 22 [0,2,4,12,16,22] = some 1` |

`run_lean.sh` runs each file on its own and requires exactly one error, whose text names that file's false proposition — not merely a nonzero exit. A missing `Cert.olean`, a Mathlib that will not import, a crash, and a rejection for any other reason all fail the run instead of passing as "rejected, as required". One accepted case cannot hide behind another, because each case is its own Lean run.

`lean/CertNegative.lean` held the same seven cases in one file, and the previous `run.sh` treated any nonzero exit from it as the required rejection: a missing module produced `RESULT: PASS`. It is replaced by the seven paired files.

**One packaging detail that has bitten this lane before.** Each control imports `Cert`, so `Cert.olean` must exist first. `run_lean.sh` builds it with `lean -o Cert.olean Cert.lean` before any control runs, and a control that fails on module resolution is reported as a resolution failure rather than counted as a rejection.

### The Lean configuration

| component | pin |
|---|---|
| Lean | `leanprover/lean4:v4.35.0` — `lean/lean-toolchain`, reported as 4.35.0, commit `eb6cafb7290e8bd5f2937522d8d804f58f02bafc` |
| Mathlib | `leanprover-community/mathlib4` at commit `56a005855ea17e0b0958f73ec801ae140b0a1679` (2026-10-13) |

`run_lean.sh` reads `lean/lean-toolchain` and stops if the `lean` on `PATH` reports a different version, so a receipt cannot be produced under a toolchain other than the pin and presented as this one. It then requires `import Mathlib` to succeed before any control runs.

Mathlib's own commit is documentation rather than a check: a compiled `.olean` does not carry its source commit. A Mathlib built against a different Lean fails to import, which section 1 catches; a *different commit of the same toolchain* would not be caught, and nothing here depends on Mathlib beyond the notation `ℕ` and `Multiset`.

The image used for these receipts has Lean at `/opt/lean` and prebuilt Mathlib at `/opt/mathlib`, with `LEAN_PATH` pointing at their `.lake/build/lib/lean` directories, and `LEAN_PATH=".:${LEAN_PATH}"` is what puts `Cert.olean` on the path. On a machine without that layout, inside a Lake project requiring `mathlib` at the commit above, run the whole script under the project's environment:

    lake env sh run_lean.sh

That route builds Mathlib from source, which is an hour of compilation, not a minute.

## Replay

Three scripts, three receipts, so that a machine without Lean can still replay the census and a Lean failure cannot hide behind it.

```
cd submissions/openmath-split-span-8-9
sh run.sh      > verify.out 2>&1      && diff -u receipt.out verify.out
sh run_lean.sh > verify_lean.out 2>&1 && diff -u receipt_lean.out verify_lean.out
sh run_k13.sh  > verify_k13.out 2>&1  && diff -u receipt_k13.out verify_k13.out
```

`run.sh` is the census and needs `g++` only: about five minutes, dominated by the two nine-mark enumerations. `run_lean.sh` is the certificate and the seven controls; it needs the pinned Lean and Mathlib and takes a few minutes, most of it loading Mathlib once per control. `run_k13.sh` is the single thirteen-mark row and takes about twelve minutes.

All three committed receipts are their script's output and reproduce byte for byte; none contains a timing line.

## Negative control

- **The least-span search is checked against cases with slack.** L(5)=11: at span 10 it must report NO RULER, at 11 it must find one and print it. A search that always answered "no" would pass the negatives and fail this.
- **The thirteen-mark witness is now actually checked.** `run_k13.sh` printed it under the words "checked independently" and verified nothing. `least_span --check` verifies it from the command line — strictly increasing, endpoints 0 and 106, all 78 differences distinct — and prints `VALID`; `run_k13.sh` fails if it prints `INVALID`.
- **The split census is checked against the known answer.** (7,25) must yield exactly 42,504 sets, 10 rulers, 21,248 multi-member classes and one split with values `2,1,1,2`. A census that missed classes or mis-computed `m*` would not reproduce that.
- **Each Lean control is paired.** Every one of the seven files states the true proposition as well as the false one, and `run_lean.sh` requires the true one accepted and the false one rejected with its own diagnostic. An environment that rejected everything would fail the first half; one that accepted everything would fail the second.
- **The toolchain and the import are checked before any control runs.** A missing `lean`, a version other than the one in `lean/lean-toolchain`, and a Mathlib that will not import each stop `run_lean.sh` before `RESULT` is printed.
- **The rejection rule is itself tested.** A control is accepted only on exit exactly 1, not on any nonzero exit: a prover that prints the expected diagnostic and is then killed exits 137 or 139, and the earlier `run.sh` would have read that as a rejection. Section 4 of `run_lean.sh` feeds the same rule seven planted runs — the real shape, the same log at 137, at 139, at exit 0, with a second error, with a missing module, and with `Killed` in the log — and only the first is accepted. Without it the rule is asserted; with it, the rule is in the receipt.

## What was not checked

- **k = 10 and above on the split question.** Not attempted. L(10) = 55 is established, so the floor exists; the census at 10 marks is roughly 1.4 billion mark sets by the pattern of the counts above and was out of reach here.
- **The nine-mark listing in the receipt.** `run.sh` regenerates `k9_45.out` from the current source and requires it byte-identical to the committed file, so all 237 classes are checked by the replay. The receipt prints the count, the class sizes, the value sets, a sha256 of the listing, and the first and last classes; it does not print all 1,185 lines.
- **That the pairing constraint forces the four-member shape.** Observed at every class at spans 25, 35 and 45; not proved here.
- **Independence of the least-span table from the swarm.** The nine through thirteen values were first reported by a swarm member; they are recomputed here from scratch by a different method with an explicit witness at each order, so the numbers stand on this folder's code, not on that report.
- **The Lean half, on a machine without Lean.** `run.sh` no longer touches Lean at all, and its `RESULT: PASS` says nothing about `Cert.lean`, `Split7.lean` or the seven controls. That verdict is `receipt_lean.out`, and it needs the pinned toolchain and Mathlib.
- **Mathlib's commit.** It is recorded in "The Lean configuration" but not machine-checked: a compiled `.olean` does not carry its source commit, so section 1 of `run_lean.sh` verifies the Lean version and that Mathlib imports, and stops there.
- **`lean/Split7.lean` and `lean/Split7_fast.lean`.** Both are committed and no script in this
  folder runs either, and nothing here rests on them. `Split7.lean` does not terminate; `Split7_fast.lean`
  states the same theorem and checks in 15.2 s on the pinned toolchain. See the note below. Its theorem — that no span below 25 splits at seven marks, so the least split span there is exactly 25 — follows from the census at (7,25) together with the empty-pool argument above, both of which are covered by `receipt.out`. See the note below.

### A note on `lean/Split7.lean` and `lean/Split7_fast.lean`

`Split7.lean` states that no span below 25 splits at seven marks, so the least split span at that
order is exactly 25, and proves it by `native_decide` over every mark set up to span 24. It is
committed and it is **not** part of any replay. `Cert.olean` builds in 13 s, and `lean Split7.lean`
was run three times at limits of ten, ten and fifteen minutes and once with a four-hour limit that
was reached and killed; none of them terminated.

The reason is in the statement, not in the mathematics. The second conjunct is written

```lean
∀ D ∈ List.range 25, ∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1
```

and `rulers 7 D` sits *inside* the binder over `A`, so evaluating it recomputes
`(marksets 7 D).filter isRuler` — a full pass over all `C(D-1,5)` mark sets — once per `A`. There
are `C(24,6) = 134,596` mark sets in range, so the work is quadratic: about `1.1 × 10^9` mark-set
tests at `D = 24` alone. Measured here: the statement alone elaborates in 12 s, the file is killed
at 150 s, and the same proposition evaluated as a plain `#eval` is killed at 600 s — so this is the
evaluator, not the kernel re-checking a `native_decide` term.

`Split7_fast.lean` states the same theorem verbatim and proves the second conjunct by rewriting
`rulers 7 D` to `[]` with the first conjunct first, which makes the remaining scan linear.
`LEAN_PATH=".:$LEAN_PATH" lean Split7_fast.lean` exits 0 in 15.2 s here, on Lean 4.35.0 and the
Mathlib this folder pins. It is committed as a separate file rather than as an edit of `Split7.lean`,
and it is not wired into `run_lean.sh`, so `receipt_lean.out` is unchanged.

Nothing is lost by keeping either file out of the receipt, because the statement follows from two
things that *are* in it. `least_span 7 24` reports NO RULER exhaustively (`receipt.out`, section 1),
the span-25 census reports one split class (`receipt.out`, section 3), and the empty-pool argument
above supplies the step between them. What the Lean files add is a kernel check of that composition,
not a new fact.

## Credit

The least-span table for four through eight marks is used by `submissions/openmath-split-class-span/`; the extension to thirteen, the split census at eight and nine marks, and the Lean certificate were produced in swarms `smxcktww8` (members m6, m8, m4, m2) and `smxcku3d1` during the adversarial audit of this lane. Every number above was recomputed here with the code in this folder, and the grade is the grade of that recomputation, not of the reports.
