# Proposals from the garden pass of 6 December 2026, 11:47 CST (`main` = `cb33d89`)

Twelve ready-to-PR patches. **Opened as PRs #21–#32 on Jeromie's approval (6 Dec 11:53 CST), one per patch, in this order; branches `samwise-rule-NN-<slug>`.** R17 was made case-insensitive in the same step so `Author: samwise` passes. Each folder holds `PROPOSAL.md` (the weed, the rule, the proof it bites, the caveat) and `patch.diff` (against `cb33d89`; `git apply`).
All twelve apply in the order below on a fresh worktree of `main`; `proof/apply_all.sh <repo> . proof/results` re-runs everything (about 15 s, no network, nothing pushed).

| Order | Folder | Kind | Weed in one line |
|---|---|---|---|
| 1 | `00-rules-runner` | `.github/workflows/` (manual review, W45) | one step runs every `tools/checks/rules/rule_*.py` read from `main` |
| 2 | `W56-contributing-stale` | doc | `CONTRIBUTING.md`: stale protection sentence, five-word grade list, rule 1 vs `OPEN_PROBLEMS.md`, branch table |
| 3 | `W54-template-edit-blocked` | one word in layout checker | our own CI blocks editing the PR template |
| 4 | `W36-template-author-line` | data | PR template lacks `Author:` first (needs 3) |
| 5 | `W55-manifest-parse-crash` | checkers | a malformed manifest line gives a traceback, not a fix |
| 6 | `W47-review-status-in-readme` | rule R11 | README says who has not reviewed it (#6 line 123 is on `main`) |
| 7 | `W48-claim-typed-not-derived` | rule R12 | "exact through L = N" typed by hand (W8 recurred twice) |
| 8 | `W49-folder-without-manifest` | rule R13 | 3 of 6 merged folders have no manifest; added files escape one |
| 9 | `W50-script-header-gaps` | rule R14 | `.c .rs` unchecked; `replay_search.sh` says `SCRIPT: replay.sh` |
| 10 | `W51-grade-vocabulary` | rule R15 | three grade vocabularies; R4 matches any "open" (after 2) |
| 11 | `W52-control-denied-passes` | rule R16 | "No negative control was run." passes R10 (synthetic only) |
| 12 | `W53-author-line-unenforced` | R17 | #5 and #14 lack `Author:`; nothing checks |

A new rule takes effect only on PRs opened after it merges, and rules judge the PR head, so none of them fails an old file already on `main`.
Each rule patch is one file, so a rule can be dropped without touching the others. One PR per patch keeps CONTRIBUTING rule 1 ("one result per PR"); 1, 3 and 5 are `.github/` or `tools/checks/` edits that need a human look.

## Proof harness (`proof/`)
- `history_cases.tsv` + `run_rules.py`: every rule against 14 real heads (the merged #2, #3 at five intermediate commits, #4, #6, #19, #20 and open #5, #14, #15, #7). Output: `results/history.out`.
- `synthetic_cases.py`: 16 throwaway PRs on `main` (clean copy of #19; denied control; `## Version control`; unlisted file; no manifest; erratum with and without a manifest line; `SCRIPT:` naming another file; `.c`/`.rs` with no header; off-list grade; "awaiting independent review"; L = 49; template edit; malformed manifest), run through the current layout check (`results/synthetic_layout_before.out`) and the patched one plus the rules (`…_after.out`). S0 (a clean copy of #19) passes everything.
- `test_runner_step.py`: the workflow step body run as the runner runs it (`results/runner_step.out`).
- `pr_bodies/` + `results/author_line.out`: the real PR bodies #2–#20 against R17.

## Update 6 Dec 13:25 CST (Dot's review, W70-W72)
`patch.diff` of 00, W47, W48, W51, W52, W53 and the rest were regenerated from the PR branches against `main` = `4d451b0` (00: run_rules.sh + runner-control; W48 R12 scoped to the receipt it is about; W51 R15 accepts the forms on `main`). `proof/integration.sh <repo> origin/main <patch-dir> <out>` applies all twelve in PR order to a throwaway commit and runs: A every folder on main through the real runner, B real historical heads, C 23 synthetic good/bad controls, D live PR bodies. Result: `results/integration.out` (0 unexpected). The older `apply_all.sh` predates it and applies against `cb33d89`.

## Not done, on purpose
- No blinded ablation evals (usage; the checks are deterministic, so a model eval would add nothing).
- W45 (workflow file comes from the PR under `pull_request`): `pull_request_target` needs a scratch PR on GitHub to test; I may not open one. Until then, any PR that touches `.github/` is a manual review.
- The two merged-README fixes (W47, the three old manifests) are additive files and belong in an erratum PR from the owning lane, not in a rule PR.
