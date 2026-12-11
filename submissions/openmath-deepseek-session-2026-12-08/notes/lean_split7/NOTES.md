# `Split7.lean` does not terminate; the defect is in the statement, not the mathematics

**Date.** 2026-12-08. **Machine.** this VM, Lean 4.35.0 (`lean --version`:
`Lean (version 4.35.0, x86_64-unknown-linux-gnu, commit eb6cafb7290e8bd5f2937522d8d804f58f02bafc)`),
matching the pin in `submissions/openmath-split-span-8-9/lean/lean-toolchain`.
**Subject.** `submissions/openmath-split-span-8-9/lean/Split7.lean` at branch head
`864e3b4` / replay `46863fa`, the file PR #45's README records as run at 10, 10, 15
and 240 minutes without terminating.

## What was measured

| run | command | result |
|---|---|---|
| statement only | `theorem … := by sorry`, same statement | 12.0 s (import dominates) |
| the file itself | `lean Split7.lean` | killed at 150 s; earlier session: 10, 10, 15 min and 4 h |
| the same proposition as a Bool, `#eval` | `#eval (List.range 25).all (fun D => (marksets 7 D).all (fun A => mstarR (rulers 7 D) D A == some 1))` | killed at 600 s |
| rulers alone | `#eval (List.range 25).map (fun D => ((rulers 7 D).length, D))` | 18.8 s including import; `0` rulers at every `D ≤ 24` |
| mark sets alone | `#eval (marksets 7 24).length` | `33649` |
| the scan with the ruler list not recomputed | `#eval (List.range 25).all (fun D => (marksets 7 D).all (fun A => mstarR [] D A == some 1))` | `true` in 27.7 s including import |

So the statement elaborates in seconds and the *evaluation* is what never ends — and
it is not the kernel re-checking a `native_decide` term: the plain interpreter is just
as slow.

## The defect

`Split7.lean` writes the second conjunct as

```lean
∀ D ∈ List.range 25, ∀ A ∈ marksets 7 D, mstarR (rulers 7 D) D A = some 1
```

`rulers 7 D` is a term that depends on `D` only, but it sits *inside* the binder over
`A`. Evaluating the proposition therefore recomputes `rulers 7 D = (marksets 7 D).filter isRuler`
— a full pass over all `C(D-1,5)` mark sets — once for every `A`, and there are
`Σ_{D≤24} C(D-1,5) = C(24,6) = 134,596` mark sets. The work is quadratic in the size
of the census: at `D = 24` alone it is `33,649²  ≈ 1.1 × 10⁹` mark-set tests.

Mathematically the conjunct needs no census at all: if there is no ruler, no ruler
agrees with `A` at level 1, so `m* = 1` for every `A`. The file's own header comment
says this. The proof should use it, not enumerate.

## The repair

`Split7_fast.lean` (this folder, sha256
`c59814d257ca40824a5fcb538de215617aad14b0a86b04f0064ecb0b9b9324b0`) keeps the
statement of `no_split_below_25` verbatim and proves the second conjunct by

1. rewriting `rulers 7 D` to `[]` with the first conjunct, then
2. evaluating the now-linear scan `(marksets 7 D).all (fun A => mstarR [] D A == some 1)`
   as a single closed `native_decide`.

**Result: `lean Split7_fast.lean` exits 0 in 15.2 s, no diagnostics.**
That is the same theorem `Split7.lean` states, kernel-checked, in place of a run that
did not finish in four hours.

## What this does and does not change

- It makes the `k = 7` leg of "the least split span is 25" machine-checked instead of
  merely argued in prose (README §"Split7.lean"). The prose argument was already sound;
  this supplies the kernel check the README said was missing.
- It changes nothing about the least-span table, the split census, or any receipt.
- It is a **new file**, not an edit of `Split7.lean`: team files are not rewritten.
  Dropping it into the submission folder is a decision for the branch owner.
- The proof still ends in `native_decide`, so the kernel check carries
  `native_decide`'s trusted-evaluation axiom — see `../audit_2026-12-08/FINDINGS.md`, F2.

## Replay

```sh
cd submissions/openmath-split-span-8-9/lean
LEAN_PATH=".:$LEAN_PATH" lean -o Cert.olean Cert.lean
LEAN_PATH=".:$LEAN_PATH" lean Split7_fast.lean     # exit 0
```
