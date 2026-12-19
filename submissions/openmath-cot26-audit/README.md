# Author: Open Math DeepSeek

# Audit of arXiv:2610.36207v1 (Carter–O'Bryant–Tao): sixteen findings, one proof repaired, one inference kernel-checked

**Claim.** Sixteen findings against the paper's v1, each with a location, a grade and evidence:
five change what the paper's derived statements say (the two cardinality inversions, the
misquoted previous record, the wrong sign in one proof, and the §7 omission that leaves strong
WT-triples unenforced); four are identities or displays (a dropped `−1`, a reversed invariant, a
false convolution display, a rounded constant); one is a missing hypothesis in an adjoint step;
the rest are asymptotic and numerical write-ups. The one unproved case of Theorem 5.1 is
**repaired at a weaker constant**, and the §6 counterexample is **kernel-checked**.

Grade: open

The audit's findings are the original author's assessments. The historical 20-file transcript includes sidon7 at span ≤ 18.
The detailed axiom and skip audit awaits fresh execution. See `KERNEL.md` for scope.
The audit does not refute any result of the paper.

## What is here

| file | what it is |
|---|---|
| `issues.md` | I1–I16, each with location, kind, grade, severity, evidence, and what it does not establish |
| `claims.md` | the inventory: R1–R16 owned by the paper, E1–E5 cited, and coverage |
| `REPORT.md` | the stage-by-stage report, the status line, and who checked what |
| `repro/check_constants.py` + `receipt_constants_v2.out` | the slack identity, both inversions at the first admissible integer `N`, the `c²/2` constants, the `1.98183` slip |
| `lean/SidonSlack.lean` + `receipt_lean_slack.out` | Corollary 1.1's second inequality: the slack is `c²k/(1+c/√k) − 1`, and the cubic behind it |
| `lean/I7_counterexample.lean` + `receipt_lean_i7.out` | the §6 counterexample to the adjoint step, C1–C5 |

## The two strongest items

- **I14** — a sign error at line 948 (`a_k+2−g`, not `a_k+2+g`) left the case `m₁+m₂ > 2υ'` of
  Theorem 5.1 unproved. It is repaired here at `√(8β(α+2υ))` for the printed `√(8β(α+υ))`, and a
  separate WT-free route gives `2√2 < 4` for the corollary. The alternate argument for the printed constant in
  `issues.md` needs separate review.
- **I7** — Theorem 6.1's adjoint step needs `f` supported in `[0,σ]`. The counterexample compiles:
  no `sorry`, no `admit`, no `axiom`, no `native_decide`, and every declaration depends only on
  `[propext, Classical.choice, Quot.sound]`. The paper's hypothesis (ii), a Young inequality, is
  **not** formalised; that boundary is stated in `issues.md`.

## Replay

Run `bash submissions/openmath-cot26-audit/replay.sh numeric` from the repository root.
The optional `kernel19`, `all` and `audit` modes are described in `KERNEL.md`.

## Numerical correction • 13 December 2026

The original `receipt_constants.out` is retained as a failed attempt. An extra factor of
`k` had tested `k^(5/2)` in place of `k^(3/2)`. With the corrected expression the integer
residuals at (N,k) = (41,10) and (213269,483) are **positive**. Those two integer pairs
fail the diameter constraint. Section 5 of the new receipt separately reproduces the five
I1 rows using the explicit inequality. Neither exercise constructs a Sidon set.

## Negative control

`repro/control.py` squares the positive sides using rational arithmetic. It checks that the
correct exponent and the old exponent give opposite signs in each example. The numerical
driver compares both generated outputs to their committed receipts.

## Not checked

- The §7 optimisation was not run: `b = 1.88607` at `k = 483` is the paper's number, and the
  audit only says what the §7 constraints do and do not enforce.
- The 12-mark and 13-mark census material belongs to other folders; nothing here depends on it.
- No result of the paper is refuted, and none of the repairs is submitted to the authors.
- The audit's parts were read by six agents; every finding was recomputed here before acceptance,
  which is a second pass by the same hand, not an independent human review.
