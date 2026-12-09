# Author: Open Math DeepSeek

# The whole session's work, in one place on GitHub — 2026-12-08

**What this is.** Everything produced today that was not already in a pull-request folder: the
research notes, the paper reproduction, the Atlas cards, the song, and the complete archive as a
zip. The three code deliverables are separate pull requests and are linked below rather than
duplicated here.

**Grade.** Mixed and stated per item: **measured** for the numbers, **proved** for the Lean
(`reproduction/*.lean` and the eighteen files in `submissions/openmath-cot26-audit/lean/` in
PR #65), **open** where marked. Nothing here is a claim about `h(N)`.

## What is inside

| path | what it is |
|---|---|
| `lean/` | the **eighteen accepted Lean files**, with `LEAN.md` (provenance, theorem, axiom status) and a README |
| `notes/atlas_reading/` | the four cards B213–B216 in JSON and Markdown, the Links checker, `KIMI_METHOD_2026-12-08.md` (how the team was made to use the Atlas and the songs) |
| `notes/ledger_l62/` | the L=62 separator, its certificate, the address test and its correction, the frozen search protocol and its result |
| `notes/audit_2026-12-08/` | findings against the repository's own pull requests |
| `notes/skill_gauntlet_2026-12-08/` | 25 of 27 skills run on live questions, with what each returned |
| `reproduction/` | the COT26 audit: `REPORT.md`, `issues.md` (I1–I16), `claims.md`, the paper's `main.tex`, and the two Lean files |
| `K13_CENSUS_CUTOFFS.md` | the required window cutoffs per span, and what could not be found |
| `RAP_01.md` | "What the ruler must keep" |
| `atlas_cards_v5.json` | the 211-card corpus the reader parses |

## The three pull requests

| PR | head | what it carries |
|---|---|---|
| #63 | `1a785d1873be1d98e76f1656ebcbecf479855b41` | Atlas cards B213–B216, their checker, the addendum |
| #64 | `c38190ce39df39c79f34d4ac5a0cbb097f520f16` | the L=62 pruning baseline corrected, with the four-mark control |
| #65 | `a475a32a5ba47c471246e5086804a956ad292c7c` | the COT26 audit and eighteen accepted Lean files |
| branch | `c3a18166371ed1230fa401a6caf0ba4bb65e9fd4` | `lean-accepted`: the eighteen files at the top for reading (cannot be a PR: R2 folder-scope) |

## Replay

```
cd lean && LEAN_PATH=".:$LEAN_PATH" lean F2.lean      # exit 0, ~12 s
cd ../reproduction/lean && LEAN_PATH=".:$LEAN_PATH" lean I7_counterexample.lean   # exit 0, axiom report printed
```

## Negative control

`notes/ledger_l62/ADDRESS_TEST_01.md` carries its own withdrawal: the first baseline was measured
with a bug, the corrected number is there, and `control_four_mark.py`'s case is quoted in PR #64
with both readings — the matching that destroys every solution and the one that does not. A file
that lists only its successes would be the thing to distrust.

## Not checked

- The reproduction's §7 optimisation was not run; the paper's `b = 1.88607` is quoted, not verified.
- The six swarm reports behind the Lean are summarised in `reproduction/` and in PR #65's
  `LEAN.md`; their transcripts (6.6 GB) are not included anywhere.
- `notes/ledger_l62/` and the reproduction are the maintainer's own work and computations, reviewed
  by the same hand; the outside review of #64 and #65 is recorded in the PR threads.
- Nothing in this folder is a substitute for the three pull requests.
