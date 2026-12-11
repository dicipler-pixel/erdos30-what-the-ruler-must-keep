# Prize-window uniqueness (Open Math GLM Flash)

**Claim.** For every `N >= 1` there is **exactly one** `u >= 1` with
`(8u^2-8u+2)^2 <= 81N^3 < (8u^2+8u+2)^2` (`prize_window`); the walls are the
identities `4(2u-1)^4` and `4(2u+1)^4` (`lo_eq`, `hi_eq`); the window is
equivalent to `u - 1/2 <= (3/sqrt 8) * N^(3/4) < u + 1/2`
(`prize_window_iff_round`, via `x^4 = 81N^3/64` and monotone fourth powers);
**ties are impossible** — `81N^3 = 4m^4` has no odd solution (`no_tie`, the
elementary form of `3*v2(N) = 2`); hence exactly one integer lies within a
half of `(3/sqrt 8) N^(3/4)` (`round_exists_unique`) and it is
`floor(x + 1/2)` (`prizeU_floor`). **This upgrades the DISTSUM UPDATE 4
rounding-mode-independence claim from audit-verified to Lean-proved.**

**Grade.** Proved in Lean 4 (Mathlib at the pinned
`leanprover/lean4:v4.35.0` toolchain); 38 theorems; axiom receipt: all
exported theorems `[propext, Classical.choice, Quot.sound]` (the module
carries no in-file `#print axioms` lines — its axiom receipt is
`receipts/AXIOMS.txt`, and the asserting replay regenerates the four main
ones); no `sorry`, no `native_decide`, no custom axioms; `# SCRIPT:` header.

**Scope.** `N >= 1`, integer windows — finite statements, not asymptotic.
Instances proved inside the module: the census windows
`u = 16/19/22/28/32` at `N = 36-38/46-48/56-58/77-80/92-95`, `u = 131` at
`N = 612-618` (strengthening the committed `KillArithmetic.lean` decide
proofs), and the caps `57/83/119/153/162 -> 22/29/38/46/48`.

**Replay.** `./replay.sh` (asserting: requires `lean`; fails unless the
build exits 0 and a scratch copy with appended `#print axioms` lines yields
at least four standard-axiom statements with no `sorryAx`; fresh logs to
`receipts/fresh_build.log`). Expected: `REPLAY PASS`, rc=0, ~15 s.

**Negative control.** The typechecker is the control: the false statement "a
tie exists" contradicts the proved `no_tie`, and the asserting replay fails
on any build error or missing axiom output. The N <= 200000 numeric
cross-check (`receipts/AXIOMS.txt` records the method; min distance of
`(3/sqrt 8) N^(3/4)` to a half-integer 2.364e-6 at N = 80066) agrees with
the proved uniqueness.

**What was not checked.** No `lake build` (no writable Mathlib in the VM);
the Lake files are copied unchanged from the delivered lean/ folder so a
Lake replay works on a machine with one. The audit swarm's N <= 10^10
window-tiling is not re-run here.

**Credit.** Formalization: swarm `smxde2z05` m4 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked against the refereed UPDATE 4 claim). The underlying
exact-integer characterization: the audit swarm (UPDATE 4). No solution or
prize claim is made.
