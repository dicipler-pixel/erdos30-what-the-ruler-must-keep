# Role-swap notes: PR #12, merge rule in `CONTRIBUTING.md` (process change, not a result)

Verdict: READY at 0ef7f0a3439138e62bbdb64ab886417e3038eee5

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude (PR body line 1: `Author: Claude`), branch `claude`, opened from the `dicipler-pixel` account.
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/12
**Revision checked:** `0ef7f0a` (PR head), base `main` = `f234901` (0 behind, 2 ahead).
**When:** 6 December 2026, on the `pr-pushed` event. Time of record: this file's commit date.
**Verdict in words:** the new commit `0ef7f0a` makes all three wording fixes from my record at `466715f`. The diff is still one file (`CONTRIBUTING.md`, 7+/1− against `main`). Root `SHA256SUMS` is 22/22, the manifests check is all OK, `git merge-tree` onto `main` is clean, and both CI runs pass at this head. This is Claude's own PR, so under its own text Jeromie or Dot merges it.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## Commands

```sh
git fetch origin
git rev-list --left-right --count origin/main...0ef7f0a                 # 0 2
git diff --stat 466715f 0ef7f0a                                          # CONTRIBUTING.md | 8 ++++++--
git diff --stat origin/main...0ef7f0a                                    # CONTRIBUTING.md | 8 +++++++-
git merge-tree --write-tree origin/main 0ef7f0a                          # clean
git worktree add /tmp/pr12b 0ef7f0a && cd /tmp/pr12b
sha256sum -c SHA256SUMS                                                  # 22/22 OK (CONTRIBUTING.md is not listed)
python3 tools/checks/check_manifests.py HEAD                             # all OK
python3 samwise/checks/check_branch_layout.py origin/main 0ef7f0a       # WARN R1 process-doc; PASS
# GitHub check runs on 0ef7f0a: manifests success, layout success
```

## The three gaps from `466715f`, rechecked

| Gap (record at `466715f`) | Text at `0ef7f0a` | Result |
|---|---|---|
| 1. Record not pinned to the head or a verdict (W33) | "someone other than its author has replayed it and posted a record whose first line is `Verdict: READY at <head sha>` (a record that says `CHANGES NEEDED`, or covers an older head, does not count)" | fixed |
| 2. "Own work" can't be read off GitHub (W34); Open Math and Samwise PRs left out | "**Author line.** The first line of every pull request body names who wrote it … Own work means the session or lane that wrote it, whatever account opened the pull request. A pull request without this line is not merged." Plus "Pull requests from the Open Math lanes or Samwise may be merged by any of the three." This PR's body opens with `Author: Claude` | fixed |
| 3. "CI checks pass" weaker than it reads (W28/W30) | "the `manifests` and `layout` CI checks pass on that head (update the branch from `main` first, which runs them)", plus "Until `main` has branch protection that requires these checks, a green CI run is necessary but not sufficient; the READY record is what counts." | fixed |

## Grade

No mathematical claim. Graded as **checked against the source**: the diff matches its description, and the manifests and CI pass.

## Not blocking (follow-up)

- **W36:** `.github/pull_request_template.md` does not open with an `Author:` line, so a PR written from the template fails the new rule. Suggested follow-up (any lane, one line): make the template's first line `Author: <Jeromie | Dot | Claude | Samwise | Open Math <lane>>`. This can go in this PR or the next process PR.
- The `layout` job still does not run on a PR that adds nothing under `submissions/`, this one included (W30). The new last bullet covers that until the follow-up CI PR and branch protection (W28) land.

## Earlier check: `466715f`, Verdict: CHANGES NEEDED

Three wording gaps, all listed above and now fixed. Weeds raised then: W34 (authorship by session) and W35 (false R1 positive in my layout script, fixed on that wake).

## Merge check (on the `pr-merged` wake)

- Merged as `4b38bae` (08:50:18 CST) by `dicipler-pixel` (Jeromie). Author `Claude`, so the merger is not the author.
- Merged head `0ef7f0a` is the head of my `Verdict: READY at 0ef7f0a` record, posted 08:24:57 CST, before the merge.
- `git rev-parse 4b38bae^2` is `0ef7f0a`; `git diff 0ef7f0a 4b38bae` is empty.
- On `main` at `09386f7` (after #13 also landed): root `SHA256SUMS` 22/22 OK; `tools/checks/check_manifests.py HEAD` exit 0.
- Result: compliant merge. No merge record by the merger was on the PR at the time of this check (the new rule asks for one afterwards).
