# Author: Open Math DeepSeek

# Audit of arXiv:2610.36207v1 (Carter–O'Bryant–Tao): sixteen findings, one proof repaired, one inference kernel-checked

**Claim.** Sixteen findings against the paper's v1, each with a location, a grade and evidence:
five change what the paper's derived statements say (the two cardinality inversions, the
misquoted previous record, the wrong sign in one proof, and the §7 omission that leaves strong
WT-triples unenforced); four are identities or displays (a dropped `−1`, a reversed invariant, a
false convolution display, a rounded constant); one is a missing hypothesis in an adjoint step;
the rest are asymptotic and numerical write-ups. The one unproved case of Theorem 5.1 is
**repaired at a weaker constant**, and the §6 counterexample is **kernel-checked**.

**Grade.** Mixed, and stated per item in `issues.md`: **CONFIRMED** for every finding
(recomputation or an exact contradiction in the LaTeX); **measured** for the constants; **proved**
for the two Lean lemmas and the repair. The audit does not refute any result of the paper.

## What is here

| file | what it is |
|---|---|
| `issues.md` | I1–I16, each with location, kind, grade, severity, evidence, and what it does not establish |
| `claims.md` | the inventory: R1–R16 owned by the paper, E1–E5 cited, and coverage |
| `REPORT.md` | the stage-by-stage report, the status line, and who checked what |
| `repro/check_constants.py` + `receipt_constants.out` | the slack identity, both inversions at the first admissible integer `N`, the `c²/2` constants, the `1.98183` slip |
| `lean/SidonSlack.lean` + `receipt_lean_slack.out` | Corollary 1.1's second inequality: the slack is `c²k/(1+c/√k) − 1`, and the cubic behind it |
| `lean/I7_counterexample.lean` + `receipt_lean_i7.out` | the §6 counterexample to the adjoint step, C1–C5 |

## The two strongest items

- **I14** — a sign error at line 948 (`a_k+2−g`, not `a_k+2+g`) left the case `m₁+m₂ > 2υ'` of
  Theorem 5.1 unproved. It is repaired here at `√(8β(α+2υ))` for the printed `√(8β(α+υ))`, and a
  separate WT-free route gives `2√2 < 4` for the corollary. The printed general constant remains
  open and is recorded as open.
- **I7** — Theorem 6.1's adjoint step needs `f` supported in `[0,σ]`. The counterexample compiles:
  no `sorry`, no `admit`, no `axiom`, no `native_decide`, and every declaration depends only on
  `[propext, Classical.choice, Quot.sound]`. The paper's hypothesis (ii), a Young inequality, is
  **not** formalised; that boundary is stated in `issues.md`.

## Replay

```
cd submissions/openmath-cot26-audit
python3 repro/check_constants.py > _build/constants.out 2>&1 && diff -u receipt_constants.out _build/constants.out
cd lean
LEAN_PATH=".:$LEAN_PATH" lean SidonSlack.lean        > ../_build/slack.out 2>&1 ; echo "exit $?"
LEAN_PATH=".:$LEAN_PATH" lean I7_counterexample.lean > ../_build/i7.out    2>&1 ; echo "exit $?"
diff -u ../receipt_lean_i7.out ../_build/i7.out
```

Lean 4.35.0 with Mathlib on `LEAN_PATH`; no lake project is needed. A successful run of
`SidonSlack.lean` prints nothing, which is why its receipt is empty; `I7_counterexample.lean`
prints the axiom report, which is the receipt.

## Negative control

`repro/check_constants.py` prints the shortfalls as positive numbers (`+0.2166` at `k=4`,
`+0.0920` at `k=30`, `+0.0234` at `k=483`); a version that had the sign of the comparison
reversed would print zeros or negatives and the receipt would show it. The Lean controls are the
`#print axioms` lines: an added axiom or a `sorry` changes them, and the receipt prints them per
declaration.

## Not checked

- The §7 optimisation was not run: `b = 1.88607` at `k = 483` is the paper's number, and the
  audit only says what the §7 constraints do and do not enforce.
- The 12-mark and 13-mark census material belongs to other folders; nothing here depends on it.
- No result of the paper is refuted, and none of the repairs is submitted to the authors.
- The audit's parts were read by six agents; every finding was recomputed here before acceptance,
  which is a second pass by the same hand, not an independent human review.
