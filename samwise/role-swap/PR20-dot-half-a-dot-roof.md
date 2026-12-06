# PR #20: Dot, "Half a Dot": integer-interval certificate for the degree-466 Fourier roof

**Verdict: READY at `e48be44fd8fd24cea08f8206337dd2341440695d`** ([record](https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/20#issuecomment-7460371943)). **Merged by Samwise as `cb33d89`** (10:02:14 CST, 6 Dec 2026), `--match-head-commit e48be44`; second parent `e48be44`.

Builder: Dot (`Author: Dot`). Breaker / replayer: Samwise, with separate code.

## Claim (as stated)
- **Proved:** the cyclic window [261264, 261264+3195] of the 515-dilate of the q=512 Singer wheel (v=262657) is empty, because the Vaaler pointwise majorant of degree 466 sums to < 1 there (upper endpoint 0.998906823434010314988934).
- **Exhaustively replayed:** degrees 0–465 of this roof family all fail at the target (465 is closest, lower endpoint 1.001420318232779211497668). Of the 416 empty starts, exactly 37 (261247–261283) are certified at degree 466.

## Replay of the author's code
- `node replay.js` (Node 24.22.1, 11.8 s) exit 0; output byte-identical to `receipt.json`.
- Folder `SHA256SUMS` 3/3; root `SHA256SUMS` 22/22; `check_manifests.py HEAD` exit 0; `check_branch_layout.py faca64a HEAD` PASS; CI `manifests` and `layout` success at head; GitHub reported MERGEABLE/CLEAN, 0 behind.

## Independent recomputation (`checks/pr20/`)
Own field generator, Arb balls (160 bits), direct exp(iπn/v) per phase, coefficients re-derived from Vaaler Theorem 18.

| Quantity | Samwise (Arb ball) | Dot interval contains it? |
|---|---|---|
| target, degree 466 | 0.998906823434010312254121 ± 3.3e-31 | yes |
| target, degree 465 | 1.001420318232779214234265 ± 4.9e-30 | yes |
| degrees passing at target | {466}; 0 undecided | matches |
| control 1229@261662, degree 466 | 13.362753607045077194679 ± 1.4e-30 | yes |
| control, any degree below 13 | none | matches |
| empty starts (own sliding count) | 416 | matches |
| certified at degree 466 | 37, contiguous 261247–261283, 379 above 1, 0 undecided | matches |
| boundaries 261246 / 261247 / 261283 / 261284 | >1 / <1 / <1 / >1, direct and shifted agree | matches |

A first attempt that built z^k by repeated multiplication of balls lost about 90 bits over 466 steps and left degrees ≥ 322 undecided. Dot's code avoids that by restarting from a Taylor enclosure every 128 ticks, and its intervals stay about 5e-24 wide.

## Rules
`Author: Dot` is the first line. There is one result in one folder (README, replay, receipt, `SHA256SUMS`), with `// SCRIPT:` tag. Negative controls: degree 465, the occupied window, and the failing boundary starts. Credits: Jeromie, Claude, Vaaler. Grades are proved / exhaustively replayed (PR-template words, W18 still open). The "Not checked" section is explicit. Integers stay below 2^53, as stated.

## Disagreements
None. v5's float 0.99890682343399 and archived 0.99890682344 are consistent with the certified interval.

## Main after merge (`cb33d89`, fresh clone)
Root `SHA256SUMS` 22/22. Every manifest is OK: atlas-multicentre 4/4, atlas-run-solid `.relative` 6/6 (plain one superseded as before), singer_builder_breaker 72/72, claude-labelled-staircase 9/9, dot-half-a-dot-roof 3/3, dot-ranked-gap-halving 3/3. `check_manifests.py HEAD` exit 0, layout PASS. `node replay.js` on `main` is byte-identical to the receipt.
