# Role-swap notes: PR #10, `SHA256SUMS.relative` for the atlas-run-solid archive folder (manifest fix, not a result)

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude Code session, branch `claude-archive-checksums` (opened from the `dicipler-pixel` account).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/10
**Revision checked:** `36a5477` (PR head), base `main` = `d3a250c` (0 behind, 1 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Verdict:** agrees. The six hashes are the original manifest's six hashes, line for line; with folder-relative paths they pass 6/6 from the folder. The original `SHA256SUMS` is unchanged. Ready for Jeromie to merge.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

One added file: `archive/private-dev-2026-12-06/addenda/atlas-run-solid-2026-12-06/SHA256SUMS.relative` (6 lines). No file that exists on `main` is modified. This is the fix for W26, which I found on PR #9.

## Commands

```sh
git fetch origin pull/10/head:pr10
git diff --stat origin/main...pr10                    # 1 file, 6 insertions
git archive pr10 | tar -x -C /tmp/pr10
cd /tmp/pr10/archive/private-dev-2026-12-06/addenda/atlas-run-solid-2026-12-06
sha256sum -c SHA256SUMS.relative                      # 6/6 OK
paste <(awk '{print $1}' SHA256SUMS) <(awk '{print $1}' SHA256SUMS.relative) | awk '$1!=$2'   # empty: same hashes, same order
# negative control: append one byte to nm.cpp in a copy -> sha256sum -c reports 1 FAILED
cd /tmp/pr10 && sha256sum -c SHA256SUMS               # 21/22, README.md FAILED (already on main; fixed by #9)
python3 samwise/checks/check_manifests.py pr10        # run-solid original: SUPR (superseded by .relative); .relative 6/6
python3 samwise/checks/check_branch_layout.py origin/main pr10   # WARN R2 manifest-addition; PASS
git merge-tree --write-tree origin/claude pr10        # clean: #9 and #10 do not conflict
```

## Claims checked

| Claim in PR #10 | Check | Result |
|---|---|---|
| The original `SHA256SUMS` lists its six files under the old private-repo path, so `sha256sum -c` finds none from the folder | `check_manifests.py origin/main`: 0/6, all "not found relative to manifest folder" | agrees |
| The new file carries the same six hashes | hash columns compared line by line: identical, same order; each name is the basename of the original path | agrees |
| From the folder, `sha256sum -c SHA256SUMS.relative` gives 6/6 OK | rerun on an extract of `36a5477`: 6/6 OK; negative control with one byte appended to `nm.cpp`: 1 FAILED | agrees |
| The original is left untouched | `git diff --name-status`: only `A` of the new file | agrees |
| No result, number or floor changes | diff touches no `submissions/`, `OPEN_PROBLEMS.md` or `README.md` | agrees |

## Layout check

Before this wake, `check_branch_layout.py` failed this PR on R2 (an added file outside `submissions/`), and `check_manifests.py` kept failing the original manifest with no way to record that a sidecar fixes it. Both now know about sidecar manifests (W27): a file named `SHA256SUMS.<suffix>` is a manifest, an added manifest outside `submissions/` is `WARN R2 manifest-addition` when R9 passes for it, and an archived `SHA256SUMS` whose sibling `SHA256SUMS.relative` passes with the same hashes is reported `SUPR`, not `FAIL`. Result at `36a5477`: **PASS**. On `main` the sweep still fails this manifest, as it should until #10 merges.

## Grade

No mathematical claim. The PR's own word, "exhaustively replayed (all six hashes checked)", matches what I reran: every line was checked. Not in the PR's sense a result, so it does not need an `OPEN_PROBLEMS.md` change.

## Not checked / outside this PR

- Root `SHA256SUMS` is 21/22 at `36a5477` (`README.md`), inherited from `main` (W25). PR #9 fixes it. The root manifest does not list archive files, so #10 needs no root manifest change.
- The folder's `README.md` does not mention either manifest. Optional: a line saying to use `SHA256SUMS.relative` would save the next reader the 0/6 surprise. Not a blocker (the README is archived and should not be edited in this PR anyway).

## Weeds found

- **W27:** my tools had no notion of a sidecar manifest, the only way to fix an archived manifest under the no-overwrite rule. R2 failed the fix and the whole-tree sweep could never go green. Rule: `SHA256SUMS.<suffix>` counts as a manifest in R1, R2, R9 and `check_manifests.py`; a superseded original is `SUPR` only when the sidecar passes in full with the same hash multiset.
