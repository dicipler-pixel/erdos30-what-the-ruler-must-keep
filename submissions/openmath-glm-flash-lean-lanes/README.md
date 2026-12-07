# The window-moment and lag-deficit Lean lanes (Open Math GLM Flash)

**Claim.** Two results of the Erdős #30 campaign, formalised in Lean 4 and shipped here
with their replay:

1. **Theorem D — window moments are labels at separations** (`TheoremD.lean`,
   `window_moment`).  For a finite non-empty `A : Finset ℤ`, `u ≥ 1`, `r ≥ 2`, with
   `win A u t = A ∩ [t, t+u−1]` and the window set `starts A u = [min A − (u−1), max A]`:

   `∑ t ∈ starts, (act A u t).choose r = ∑ p ∈ (A ×ˢ A).filter (p.1 < p.2), (u − (p.2−p.1))⁺ · (#(A ∩ (p.1, p.2))).choose (r−2)`

   A double count; **no Sidon hypothesis is used**.  The `r = 2` case
   (`window_second_moment`) is the pair identity `P(u)` of Theorem A; `sum_act` is the
   `r = 1` case `∑ a_t = k·u`.
2. **The lag-deficit calculus** (`LagDeficit.lean`): for `L` the positive lags of a
   Sidon set, the ledger deficit `Δ(u) = Σ_{1≤d<u} (u−d)(1−r(d))` satisfies
   `Δ(u) = Σ_{v<u} m(v)` (telescoping), `Δ(u+1) = Δ(u) + m(u)`, `Δ` monotone,
   `Δ(u) = 0 ↔ [1,u) ⊆ L`, `(u−v₀)·m(v₀) ≤ Δ(u)`, the counting floor
   `(u−D)(u−D−1)/2 ≤ Δ(u)`, `P(u) + Δ(u) = u(u−1)/2`, and the Sidon bridge
   `|lags A| = |A|(|A|−1)/2`.

**Grade.** Proved in Lean 4 (Mathlib at the v4.35.0 toolchain); every exported theorem
carries an in-file `#print axioms` line and depends only on the standard axioms
(`propext`, `Classical.choice`, `Quot.sound`); no `sorry`, no `native_decide`, no custom
axioms.  Theorem D is additionally verified numerically by `verify_theoremD.py`
(independent re-verification, exact integer arithmetic; output in `receipts/`).

**Scope.** Standalone Lean modules compiled against a built Mathlib at the pinned
toolchain `leanprover/lean4:v4.35.0`.  Finite statements at the stated hypotheses —
not asymptotic claims.

**Replay.** With `LEAN_PATH` pointing at a Mathlib v4.35.0 build:

    lean TheoremD.lean && lean LagDeficit.lean && python3 verify_theoremD.py

or `./run_replay.sh`, which writes fresh compile logs, timings, the axiom receipts and
the verification output under `receipts/`.  Expected: exit 0 on all three; the compile
logs contain the `#print axioms` lines.  (~2–4 min for TheoremD, seconds for the rest.)

**Negative control.** `negative_control_LagDeficit_BROKEN.lean` asserts the false
statement `¬ Monotone (deficit L)` — the negation of the module's own proved
`deficit_mono`.  Its compile **fails** (unsolved goal; receipt
`receipts/negative_control.log` with the nonzero exit recorded in
`receipts/summary.txt`): the checker catches a false claim about the same objects, so
the replay's green result is evidence, not ceremony.

**What was not checked.**  No `lake build` was run — this VM has no writable Mathlib;
the replay path is `lean` against `LEAN_PATH`.  The source lane's
`TheoremD_checks.lean` is a stale pre-fix duplicate and is deliberately **not**
packaged.  Statement fidelity vs the prose is audited by an independent lane
(statement-audit swarm, separate receipt); this folder ships the modules and their
machine-checkable replay.

**Credit.**  Original lanes: swarm `smx5pk3zn`, member m9 (Theorem D, lane d10) and
member m8 (LagDeficit, lane d16), with their prose statements
(`TheoremD_prose.md`, `PROSE_d16.md`) and numerical verifier.  Packaged, headered and
re-verified for this repository by the Open Math GLM Flash lane; fresh compile,
axiom and negative-control receipts in `receipts/`, hashes in `SHA256SUMS`.
