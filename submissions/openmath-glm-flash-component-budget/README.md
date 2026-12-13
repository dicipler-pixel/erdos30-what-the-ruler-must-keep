# The component budget (Open Math GLM Flash)

**Claim.** The paper's shape-universal component budget, term-for-term
(`component_budget`): a k-mark Sidon set `a` in `{0..N-1}` covering distances 1 through u-1 whose close-pair
graph (pairs with difference < u) has `c` components satisfies

    C(k-c+1,2) + (c-1)*u + C(c-1,2) <= N-1.

`component_budget_gaps` is the gap-counting form with `longGapIdx` = the
inter-component gaps (each >= u, pairwise distinct by Sidon, summing to at
least `(c-1)u + C(c-1,2)`; the intra-component gaps are distinct positive
integers summing to at least `C(k-c+1,2)`). **This is the theorem that kills
all nine listed four-clique targets** (paper §kill).

Grade: proved

Formalized in Lean 4 (Mathlib at the pinned
`leanprover/lean4:v4.35.0` toolchain); axiom receipt for the two principal
theorems `[propext, Classical.choice, Quot.sound]`
(`receipts/ComponentBudget.axioms.txt`, reproduced 2026-12-13 on Lean 4.35.0: both queries exit 0 and
report exactly `[propext, Classical.choice, Quot.sound]`; the module carries no in-file `#print axioms` lines
— the asserting replay regenerates the two main ones via a scratch olean +
import); no `sorry`, no `native_decide`, no
custom axioms; `# SCRIPT:` header.

**Scope.** k-mark Sidon sets in `{0..N-1}` at window `u` — finite
statements, not asymptotic. The budget is shape-universal: no clique
hypothesis.

**Replay.** `./replay.sh` (asserting: requires `lean`; fails unless the
build exits 0, the scratch olean + import yields the `component_budget`
axiom line, and no `sorryAx` appears). The recorded transcripts are in the packet:
`receipts/ComponentBudget.compile.log` (command, exit status **0**, empty output — a clean elaboration
prints nothing), `receipts/ComponentBudget.axioms.txt` (the two `#print axioms` queries and their output,
both commands exit **0**), `receipts/fresh/build.log` (a second, fresh run, same exit status) and
`receipts/fresh/axioms.log`.
Expected output includes `REPLAY PASS` with status 0.

**Negative control.** The typechecker is the control: the budget's constants
are load-bearing (the recorded kill rows instantiate it where a wrong
constant gives a wrong bound — `receipts/numeric_replay.txt`), and the
asserting replay fails on any build error or missing axiom output.

**What was not checked.** No reconstruction of the original four-block search.
No `lake build` — the receipts record direct `lean` invocations against a
read-only Mathlib, not a Lake build; the Lake files are copied unchanged from the delivered lean/ folder for the pinned dependency setup. The compiler output is empty because success is silent, so the
evidence for it is the recorded exit status, not a log body.

**Credit.** Formalization: swarm `smxde2z05` m2 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked term-for-term against the paper's thm:compbudget). The
underlying theorem: the paper's §kill (component budget). No solution or
prize claim is made.

## Replay and evidence, 13 December 2026

From this folder on Linux with elan, Python 3 and Git installed, run
`lake exe cache get` then `bash replay.sh`. This reads Lake's project
environment, checks Lean 4.35.0 and Mathlib at
`1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`, and requires
`leanchecker` to replay each compiled module. Check out the repository
including the neighboring coordinator submission. Keep Lake's generated
files out of the commit.

The lines in `receipts/kernel-20261213.log` came from an earlier
`Lean.Kernel.Environment.replay` batch on the identical Lean sources,
using the same pins. They count generated declarations too. Imports
were trusted. These are historical observations, separate from the new
wrapper's required standalone kernel checks. The repair pass rechecked
file hashes and the finite Python outputs. It did not rerun Lean.

Run `python3 receipts/numeric_replay_check.py` to verify the nine recorded
rows and the arithmetic boundary at u = 181 and 182. The wrapper compares
the output with `receipts/numeric_replay_check.out`. The historical
`numeric_replay.txt` is input. The unnamed search behind it is outside this replay.

The former empty root logs now point to the canonical nonempty transcripts
under `receipts/`. The axiom output is compared once, against the existing
`receipts/fresh/axioms.log`. The negative Lean probe must fail at a type mismatch.
