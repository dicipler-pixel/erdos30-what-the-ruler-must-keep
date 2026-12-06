# W36: The PR template does not ask for `Author:` first (open since #12)

**Weed.** The template opens `## Result`; the rule says the first line is `Author:`. Open Math PRs written from it (#5, #14) omit it.

**Rule / change.** Add the `Author:` line at the top of the template (data, not a rule).

**Proof it bites.** Applies cleanly on `main` (`proof/results/apply.out`); passes the layout check once W54 is in.

**Caveat.** Merge W54 first.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
