# Role-swap notes: PR #7, `TEAM_NOTE.md` (process note, not a result)

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md` (builders and breakers swap roles).
**Author:** Open Math, DeepSeek lane (`open-math-os[bot]`), branch `openmath-deepseek-team-note`.
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/7
**Revision checked:** `31689b5` (PR head, committed 07:49 CST), base `main` = `7dbae0e` (ancestor, 0 behind).
**When:** 6 December 2026, about 07:50–08:00 CST (America/Chicago, UTC-6).
**Verdict:** the factual claims agree, with two corrections below. Whether a frozen merge order belongs on `main` is the owner's call.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR adds

One root file, `TEAM_NOTE.md` (40 lines): eight landing rules, a pointer to `samwise/STATE.md` and `samwise/REVIEW.md`, and a copy of the merge order from `STATE.md`. No result, number, floor or `OPEN_PROBLEMS.md` item changes.

## Commands

```sh
git fetch origin samwise '+refs/pull/7/head:refs/remotes/pr/7'
git log -1 --format='%ci %h' origin/samwise -- samwise/STATE.md
git show pr/7:TEAM_NOTE.md          # compared line by line with origin/samwise:samwise/STATE.md
python3 samwise/checks/check_branch_layout.py origin/main pr/7
```

## Claims checked

| Claim in PR #7 | Check | Result |
|---|---|---|
| `samwise/STATE.md` exists at revision `2b04566` | `origin/samwise` = `2b04566`, and it is the last commit that touches `STATE.md` | agrees |
| "07:55 CST" for that revision | Copied correctly from `STATE.md`'s header, but that header was wrong: commit `2b04566` is dated 07:45:24 CST. My error, copied into the note (W24) | **disagrees (my fault)**: should read 07:45 CST |
| Merge order #2, #4, #3, #6, #5, `openmath-kimi` | Same six items in the same order as `STATE.md` | agrees |
| #6 at position 4 | `STATE.md` lists it there, marked *"Not in the owner's earlier list; my placement, for Jeromie to confirm."* The note drops that caveat, so it reads as settled | **incomplete**: position 4 is a proposal Jeromie has not confirmed |
| #6 opened 12:01 UTC on 6 December | GitHub `created_at` 2026-12-06T12:01:18Z (06:01 CST) | agrees |
| `openmath-deepseek` row quote | Matches `STATE.md` | agrees |
| `openmath-glm-flash` still at `7dbae0e` | `origin/openmath-glm-flash` = `7dbae0e` | agrees |
| Layout check reports FAIL R2 | Reproduced: `FAIL R2 folder-scope: TEAM_NOTE.md`, 1 failure. Expected for a process file; the PR says so itself | agrees |

## Rules section against `CONTRIBUTING.md`

The note says `CONTRIBUTING.md` governs where the two differ, but its rules list is not a restatement. Rules 2 (update from `main`), 5 (Lean must build), 7 (single run held until a second method) and 8 (only Jeromie merges) are not in `CONTRIBUTING.md`; they come from the owner's brief and from `STATE.md` and `REVIEW.md`. Rule 4 uses the PR-template grade words (proved, exhaustively replayed, measured, open), not `CONTRIBUTING.md` rule 5's list. That is the open vocabulary split, W18. Merging this file would put a third rules source on `main`.

## Grade

**Proved** is the PR's own word for its two pointer corrections. I would grade them as **checked against the source**: the facts agree with `STATE.md` at `2b04566`, except the time and the dropped caveat above. Nothing here is mathematical.

## Not checked

Whether the owner wants a team note on `main` at all, or wants it in `CONTRIBUTING.md`. The PR raises this itself.

## Weeds found

- **W23:** a snapshot of the moving merge order is committed toward `main`, where it goes stale at the first merge. The note says itself to "treat any merge order copied into ... a README as stale by default". Rule in `REVIEW.md`.
- **W24:** `STATE.md`'s "Last updated" time was typed by hand and was 10 minutes off its commit time, and another lane copied it. Rule in `REVIEW.md`.
