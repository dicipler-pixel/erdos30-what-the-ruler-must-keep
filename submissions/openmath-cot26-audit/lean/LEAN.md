# The Lean files, where each came from, and what it proves

Every file here imports only `Mathlib` and compiles standalone with
`LEAN_PATH=".:$LEAN_PATH" lean <file>.lean` (Lean 4.35.0). **Each was compiled by the
maintainer during review**, exit 0, and its `#print axioms` output was read: no file depends on
`sorryAx`, on `native_decide`'s trust axiom, or on any axiom of this project. Where the axiom set
is `[propext, Classical.choice, Quot.sound]` or a subset of it, the table says so.

| file | from | what it proves | axioms |
|---|---|---|---|
| `SidonSlack.lean` | this audit | Cor 1.1's slack identity and the cubic behind its second inequality | standard three |
| `I7_counterexample.lean` | this audit | §6 counterexample C1–C5 | standard three |
| `golomb.lean` | swarm `smxg505kd` m5 | the I14 counting inequality `(|A|u)² ≤ (D−g+2u)(|A|u+γu(u−1))` for every γ-Golomb set | standard three |
| `Arithmetic.lean`, `Autocorrelation.lean`, `Pairing.lean` | `smxg50d9r` m1 | step 4's arithmetic; `0 ≤ f₀ ≤ f`; autocorrelation monotonicity | standard three |
| `Theorem61Repair.lean` | `smxg50d9r` m1 | the assembly of steps 1–4, with named hypotheses | standard three |
| `Step3.lean` | `smxg50d9r` m1 | step 3 **with condition (vi)** in the binders | standard three |
| `Step3Counterexample.lean` | `smxg50d9r` m1 | the box example, a control showing (vi) is not redundant | standard three |
| `Step2.lean` | `smxg50d9r` m2 | pairing monotonicity from `K ≥ 0`; energy `≤ ν+β` | standard three |
| `DiscreteRepair.lean` | `smxg50d9r` m3 | finite cyclic model of steps 1, 2, 4 (labelled reduction) | standard three |
| `StepThreeWithVi.lean`, `Counterexample.lean` | `smxg50d9r` m4 | step 3 under the real convolution with (vi); the nonredundancy control | standard three |
| `RepairStep3.lean` | `smxg50d9r` m5 | step 3 with (vi); ensemble Cauchy–Schwarz proved, not assumed | standard three |
| `Adjoint.lean` | `smxg50d9r` m6 | the adjoint/norm identities, Fubini integrability named | standard three |
| `F2.lean` | `smxg50kls` m3 | the 12-mark witness: 66 distinct differences, covers 1..47, misses 48 | standard three |
| `F5.lean` | `smxg50kls` m1 | the slack inequality for every real `k ≥ 2` | standard three |
| `FourMark.lean`, `ElevenMark.lean` | `smxg50kls` m2 | four-mark classification (Sidon case); the 11-mark control covering 1..45 | standard three |
| `sidon7.lean` | `smxg50kls` m4 | no 7-mark Sidon set with span ≤ 18 (span 24 was SIGKILLed twice: a budget, not a proof, limit) | standard three |

## Two readings that must not be merged

- `FourMark.lean` characterises the **Sidon** four-mark rulers `(2,3), (2,4), (3,4), (4,2)`. The
  L=62 control uses **label-clean** (no repeat at or below `L = 3`), whose completions are those
  four **plus** `(4,3)` and `(4,4)`. Different predicates; do not quote one as the other.
- `sidon7.lean` proves span ≤ 18. The k=7 base case needs 24; 19–24 come from the census in
  `submissions/openmath-split-span-8-9/receipt.out`, and the empty-pool argument covers the rest.

## What is not here

- The files from the earlier swarms that formalise the §6 counterexample independently
  (three separate files) are not duplicated; `I7_counterexample.lean` is the one carried.
- No file discharges the integrability side condition of Theorem 6.1: it is named in `Step2.lean`,
  `RepairStep3.lean` and `Adjoint.lean` as a hypothesis, not proved.
