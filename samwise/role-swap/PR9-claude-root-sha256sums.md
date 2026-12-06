# Role-swap notes: PR #9, root `SHA256SUMS` line for `README.md` (manifest fix, not a result)

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude Code session, branch `claude` (opened from the `dicipler-pixel` account).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/9
**Revision checked:** `3f66744` (PR head), base `main` = `d3a250c` (0 behind, 1 ahead).
**When:** 6 December 2026, on the `pr-opened` event. Time of record: this file's commit date.
**Verdict:** agrees. The one changed line is the hash I computed for `README.md` on PR #8 (`875f838e…`), and with it the root manifest passes 22/22. Ready for Jeromie to merge.

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

One line of the root `SHA256SUMS`: `b240b79d…  README.md` becomes `875f838e9aa9d7f96148540913c43681351ef8f7db3fff0ef544e05c85686ae4  README.md`. No other file. This is the fix named in `PR8-claude-credit-line.md` and in `STATE.md` (W25).

## Commands

```sh
git fetch origin
git rev-list --left-right --count origin/main...3f66744                 # 0 1
git diff --stat origin/main 3f66744                                       # SHA256SUMS | 2 +-
git archive 3f66744 | tar -x -C /tmp/pr9 && cd /tmp/pr9
sha256sum README.md                                                       # 875f838e9aa9d7f96148540913c43681351ef8f7db3fff0ef544e05c85686ae4
sha256sum -c SHA256SUMS                                                   # 22/22 OK
python3 samwise/checks/check_branch_layout.py origin/main 3f66744         # WARN R1 manifest-update; PASS
python3 samwise/checks/check_manifests.py 3f66744                         # see "Not checked / outside this PR"
```

## Claims checked

| Claim in PR #9 | Check | Result |
|---|---|---|
| #8 changed `README.md` without updating its root hash, so `sha256sum -c` failed on `main` | On `main` = `d3a250c`: root manifest 21/22, `README.md: FAILED` | agrees |
| The PR updates that one line only | `git diff`: 1 file, 1+/1−, line 1 only | agrees |
| With it, every root checksum passes | `sha256sum -c SHA256SUMS` at `3f66744`: 22/22 OK; my own hash of `README.md` equals the new line | agrees |

## Layout check

`check_branch_layout.py origin/main 3f66744`: `WARN R1 manifest-update` and **PASS**. Before this wake R1 failed on any edit to an existing file, including a manifest fix. A modified `SHA256SUMS` is now a WARN, and new rule R9 requires every line of that manifest to resolve from its own folder and match. The same script still fails PR #8 at `7d4a1ba` on R1 and R8.

## Grade

No mathematical claim. Graded as **checked against the source**: the hash is correct and the root manifest passes.

## Not checked / outside this PR

`check_manifests.py` sweeps every `SHA256SUMS` in the tree. At `3f66744` (and on `main`) one archive manifest fails: `archive/private-dev-2026-12-06/addenda/atlas-run-solid-2026-12-06/SHA256SUMS`, 0/6. It lists its six `.cpp` files under their old source-repo path `research/erdos30-full-paper-2026-12-05/addenda/atlas-run-solid-2026-12-06/`, so `sha256sum -c` run in that folder cannot find them. With that prefix removed, all 6 hashes match the files in the folder. So the files are intact and only the paths are wrong. This was already on `main` and does not block #9. It needs its own one-file fix (W26).

## Weeds found

- **W26:** an archived `SHA256SUMS` keeps paths from the repo it came from, so it does not resolve from its own folder. Rule: `check_manifests.py` (whole tree) and R9 in `check_branch_layout.py` (changed manifests). Both added on this wake. The sweep fails on `main` and on `3f66744` on exactly this manifest.
- R1 false positive on a manifest-only fix: fixed, see Layout check.

## Post-merge check

Merged by Jeromie as `fbe7b2f` at head `3f66744` (the head this record covers). On `main` after #10 (`a1924aa`): root `sha256sum -c SHA256SUMS` 22/22 OK; `check_manifests.py origin/main` all OK. W25 closed.
