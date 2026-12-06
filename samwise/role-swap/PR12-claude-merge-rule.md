# Role-swap notes: PR #12, merge rule in `CONTRIBUTING.md` (process change, not a result)

Verdict: CHANGES NEEDED at 466715ff8aaf9ac3c405a4790d7acc2c31b842ae

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude Code session, branch `claude` (opened from the `dicipler-pixel` account).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/12
**Revision checked:** `466715f` (PR head), base `main` = `f234901` (0 behind, 1 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Verdict in words:** the diff is clean and does what its body says (3 lines in `CONTRIBUTING.md`, nothing else; root `SHA256SUMS` 22/22; CI green). Three wording gaps would let the merges this repo has already had (#8, #11, #6) pass the new rule as written. I suggest the wording below. It is Jeromie's rule, so he decides. This is Claude's own PR, so under its own text Jeromie or Dot merges it.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

`CONTRIBUTING.md` lines 33–35: "It merges after someone else has replayed it and recorded the check" gains "and the `manifests` and `layout` CI checks pass", plus two new bullets: who merges (Jeromie, Dot or Claude, never their own work) and one PR at a time with a merge record posted after merging. No other file. No result, number or floor changes.

## Commands

```sh
git fetch origin
git rev-list --left-right --count origin/main...466715f                 # 0 1
git diff --stat origin/main...466715f                                    # CONTRIBUTING.md | 4 +++-
git worktree add /tmp/pr12 466715f && cd /tmp/pr12
sha256sum -c SHA256SUMS                                                  # 22/22 OK (CONTRIBUTING.md is not listed)
python3 tools/checks/check_manifests.py HEAD                             # all OK
python3 samwise/checks/check_branch_layout.py origin/main 466715f       # WARN R1 process-doc; PASS (after W35 fix)
# GitHub check runs on 466715f: layout success, manifests success
```

## Claims checked

| Claim in PR #12 | Check | Result |
|---|---|---|
| Process change only; no result, number or floor changes | `git diff`: 1 file, 3+/1−, all in the merge bullets | agrees |
| Only the owner merged before, so replayed PRs waited | Merge audit in `STATE.md`: every merge so far was by `dicipler-pixel` | agrees |
| Samwise stays the standing replayer | Not in the diff. The new text says "replayed and recorded by someone other than its author" and does not name the record | gap 1 below |
| CI must pass | `manifests` and `layout` both success on `466715f` | agrees; see gap 3 |

## Wording gaps (suggested fixes)

1. **The record is not pinned to the head or to a verdict.** #6 merged at the head my record covered while that record said fixes were needed (W33). #8 merged 20 s before any record (W25). Suggested: "…after someone other than its author has replayed it **at its current head** and posted a record whose first line is `Verdict: READY at <head sha>`. A record that says `CHANGES NEEDED`, or covers an older head, does not count."
2. **"Not their own work" cannot be read off GitHub.** Every PR so far was opened from `dicipler-pixel`, including this one (W34). Suggested: "Own work means the session or lane that wrote it, whatever account opened the PR. Each PR body names it on its first line: `Author: <Jeromie | Dot | Claude | Open Math <lane>>`." Also, "merged by one of the other two" leaves out the Open Math lanes and Samwise. They are not mergers, so any of the three may merge their PRs.
3. **"CI checks pass" is weaker than it reads.** On a PR that adds nothing under `submissions/`, `layout` reports success without running (W30; this PR is one). #6 never ran CI at all. Required checks are off (W28). Suggested: "…pass **at the current head** (update the branch from `main` first, which runs them)". The W29/W30 follow-up CI PR and branch protection are still needed before a green run means a clean PR.

## Grade

No mathematical claim. Graded as **checked against the source**: the diff matches its description, and the manifests and CI pass.

## Weeds found

- **W34:** authorship is by session, but GitHub shows one account for every PR, so a "not your own work" merge rule cannot be audited. Rule: first line of every PR body `Author: <session>`. The `pr-merged` audit compares it with the merger's lane, and a missing line counts as a fail.
- **W35:** my own `check_branch_layout.py` failed R1 on any edit to `CONTRIBUTING.md`, including a process-only PR like this one. That is a false positive. Fixed on this wake: `CONTRIBUTING.md` and `README.md` are a WARN when the PR adds nothing under `submissions/` (the same test CI uses), and stay an R1 FAIL in a result PR. Checked: PR #12 now prints WARN + PASS. `openmath-coordinator` still fails (6 failures, unchanged).
