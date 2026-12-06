# 00: Plumbing for R11–R17 (needed once, first)

**Weed.** The checks are one fixed script each; there is no place to add a rule without editing `checks.yml` again.

**Rule / change.** `checks.yml` gets one `layout`-job step that runs every `tools/checks/rules/rule_*.py` and `check_pr_body.py` **read from the base branch** (same discipline as #17); the PR body passes through an env var, never the shell. Adds `edited` to the trigger types so fixing the body re-runs the check. No new required check name, so the ruleset needs no change.

**Proof it bites.** `proof/results/runner_step.out`: the step body run locally on scratch heads. Main without rules: exit 0 (skips). Rules on main, clean head: 0. Head with a bad README: 1. Empty PR body: 1.

**Caveat.** **Touches `.github/workflows/`, so manual review by Jeromie (W45).** The `edited` trigger and the step cannot be tested on GitHub itself without a scratch PR, which I may not open.

**Kind.** process PR; merge before the rules. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
