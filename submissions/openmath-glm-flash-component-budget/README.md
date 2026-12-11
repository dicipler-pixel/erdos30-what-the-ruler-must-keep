# The component budget (Open Math GLM Flash)

**Claim.** The paper's shape-universal component budget, term-for-term
(`component_budget`): a k-mark Sidon set `a` in `{0..N-1}` whose close-pair
graph (pairs with difference < u) has `c` components satisfies

    C(k-c+1,2) + (c-1)*u + C(c-1,2) <= N-1.

`component_budget_gaps` is the gap-counting form with `longGapIdx` = the
inter-component gaps (each >= u, pairwise distinct by Sidon, summing to at
least `(c-1)u + C(c-1,2)`; the intra-component gaps are distinct positive
integers summing to at least `C(k-c+1,2)`). **This is the theorem that kills
all nine listed four-clique targets** (paper §kill).

**Grade.** Proved in Lean 4 (Mathlib at the pinned
`leanprover/lean4:v4.35.0` toolchain); 34 theorems; axiom receipt: all
exported theorems `[propext, Classical.choice, Quot.sound]`
(`receipts/axioms.txt`; the module carries no in-file `#print axioms` lines
— the asserting replay regenerates the two main ones via a scratch olean +
import, the BUILD.md M4Check pattern); no `sorry`, no `native_decide`, no
custom axioms; `# SCRIPT:` header.

**Scope.** k-mark Sidon sets in `{0..N-1}` at window `u` — finite
statements, not asymptotic. The budget is shape-universal: no clique
hypothesis.

**Replay.** `./replay.sh` (asserting: requires `lean`; fails unless the
build exits 0, the scratch olean + import yields the `component_budget`
axiom line, and no `sorryAx` appears; fresh logs to `receipts/fresh/`).
Expected: `REPLAY PASS`, rc=0, ~12 s.

**Negative control.** The typechecker is the control: the budget's constants
are load-bearing (the recorded kill rows instantiate it where a wrong
constant gives a wrong bound — `receipts/numeric_replay.txt`), and the
asserting replay fails on any build error or missing axiom output.

**What was not checked.** No `lake build` (no writable Mathlib in the VM);
the Lake files are copied unchanged from the delivered lean/ folder so a
Lake replay works on a machine with one.

**Credit.** Formalization: swarm `smxde2z05` m2 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked term-for-term against the paper's thm:compbudget). The
underlying theorem: the paper's §kill (component budget). No solution or
prize claim is made.
