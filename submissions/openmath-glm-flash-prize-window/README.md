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

Grade: proved

**Scope.** `N >= 1`, integer windows — finite statements, not asymptotic.
Instances proved inside the module: the census windows
`u = 16/19/22/28/32` at `N = 36-38/46-48/56-58/77-80/92-95`, `u = 131` at
`N = 612-618`
and the values in `census_caps` at `N = 58/84/120/154/163 -> 22/29/38/46/48`.

## Replay

Use a clean checkout with Bash, Git, GNU coreutils, Python 3.9+ and Lean 4.35.0
including Lake and leanchecker. From this folder run

```sh
lake exe cache get
./replay.sh
```

Mathlib is pinned to `1e75e9dd53d483fa01eff9ac7d4ea0472ce9d1fa`.
The wrapper verifies checksums, builds a temporary module, runs leanchecker,
and checks 38 axiom reports against `receipts/PrizeWindow.axioms.out`.
It also compares the exact output of `python3 receipts/window_check.py`
with `receipts/window_check.out`. A successful run finishes with
`REPLAY PASS` and exits zero. Generated logs stay in scratch. Those two
`.out` files are the only current machine-compared axiom/numeric receipts.
Former annotated and `fresh` logs are preserved under
`receipts/historical/2026-12-13/`; its `PROVENANCE.md` maps every old path
and digest. They are historical, not additional current runs.

## Negative control

The typechecker must reject using the inequality at N = 2, m = 3 as
an equality. A positive probe excludes the adjacent candidate 23 at
N = 58. The separate decimal comparison covers N = 1 through 200000.
The nearest half-integer distance was about 2.364e-6 at N = 80066;
`receipts/window_check.py` recomputes this decimal measurement and the
wrapper compares its exact output.

## Not checked

The [recorded kernel run](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/51#issuecomment-7671030330) in `receipts/kernel.txt` used Lean's in-memory
kernel replay on this unchanged source and trusted Mathlib imports. Its
counts include generated declarations. The full revised shell wrapper
and standalone leanchecker run still need independent reproduction.
The numeric check covers only its stated range.

**Credit.** Formalization: swarm `smxde2z05` m4 (deepseek-v4.1-flash),
refereed by the Open Math coordinator lane (independently compiled,
statement checked against the refereed UPDATE 4 claim). The underlying
exact-integer characterization: the audit swarm (UPDATE 4). No solution or
prize claim is made.
