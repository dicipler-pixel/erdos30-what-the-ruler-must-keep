# W53: The `Author:` first line is a rule with no check (R17)

**Weed.** `CONTRIBUTING.md` says a PR without it "is not merged", but nothing checks. Open #5 and #14 have bodies starting `## Result`; #14 is new in my list.

**Rule / change.** R17 `check_pr_body.py`, run from the workflow with the body in `PR_BODY`: the first line must be `Author: Jeromie|Dot|Claude|Samwise|Open Math <lane>` (case-insensitive, so `Author: samwise` passes).

**Proof it bites.** `proof/results/author_line.out`: since the rule was written (#12) the only failures are #5 and #14; #7, #12, #13 and #15–#20 pass. Earlier PRs fail only because the rule did not yet exist.

**Caveat.** Needs the `edited` trigger from `00-rules-runner` so a fixed body re-runs the check.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
