# Role-swap notes: PR #8, credit line "Jeromie Beasley" (text only, not a result)

**Replayer:** Samwise, codebase reviewer for Jeromie Beasley, acting as the independent replayer under `CONTRIBUTING.md`.
**Author:** Claude Code session, branch `claude` (opened from the `dicipler-pixel` account).
**Pull request:** https://github.com/dicipler-pixel/erdos30-what-the-ruler-must-keep/pull/8
**Revision checked:** `7d4a1ba` (PR head), base `main` = `f2872d2` (merge base, 0 behind).
**When:** 6 December 2026, shortly after 08:00 CST (America/Chicago, UTC-6). Time of record: this file's commit date.
**Verdict:** the two text edits are exactly what the PR says. **One blocker:** the root `SHA256SUMS` still lists the old hash of `README.md`, so `sha256sum -c SHA256SUMS` fails on this branch (it passes 22/22 on `main`).

This is a recorded check, not an approval or a merge. The same record is posted as a comment on the pull request.

## What the PR changes

Two lines in two existing files: `README.md` line 3 and `submissions/dot-addressed-window-witness/README.md` line 7. Each drops `N.` from "Jeromie N. Beasley". No number, grade, receipt or `OPEN_PROBLEMS.md` item changes.

## Commands

```sh
git fetch origin claude
git diff --word-diff=porcelain origin/main 7d4a1ba | grep '^[-+][^-+]'     # only "-N." twice
git grep -n "Jeromie N" 7d4a1ba                                              # only archive/…/Master_Paper_as_received.md
git archive 7d4a1ba | tar -x -C /tmp/pr8 && cd /tmp/pr8
sha256sum -c SHA256SUMS                                                      # README.md: FAILED, 21/22 OK
sha256sum README.md                                                          # 875f838e9aa9d7f96148540913c43681351ef8f7db3fff0ef544e05c85686ae4
cd submissions/dot-addressed-window-witness
node replay.js | python3 -c '…json equal to receipt.json…'                   # True
python3 verify_witnesses.py witnesses.txt | diff - verify.out                # identical
python3 samwise/checks/check_branch_layout.py origin/main 7d4a1ba
```

## Claims checked

| Claim in PR #8 | Check | Result |
|---|---|---|
| Removes the middle initial from two live credit lines | Word diff against `main` shows only `-N.` twice | agrees |
| Only those two files change | `git diff --stat`: 2 files, 2+/2− | agrees |
| The received source copy under `archive/` is left unchanged | `git grep "Jeromie N"` finds it only in `archive/private-dev-2026-12-06/sources/Erdos_30_…_as_received.md` (unchanged) | agrees |
| Text only, nothing else affected | Root `SHA256SUMS` line 1 pins `README.md` at `b240b79d…`; the new file hashes to `875f838e…` | **disagrees**: the manifest is now stale |
| Dot submission still replays | `replay.js` output equals `receipt.json`; `verify_witnesses.py witnesses.txt` output identical to `verify.out` (PASS, 97 marks, 3196 certificates) | agrees (the README is not hashed by any receipt) |

## Layout check

`check_branch_layout.py origin/main 7d4a1ba`: `FAIL R1 no-overwrite` on both READMEs (expected: the owner asked for the edit, and these are living front-page and credit lines; owner's call), and the new `FAIL R8 manifest-hash: README.md differs from its line in SHA256SUMS` (a real blocker; one-line fix).

## Fix needed before merge

Replace line 1 of the root `SHA256SUMS` with:

```
875f838e9aa9d7f96148540913c43681351ef8f7db3fff0ef544e05c85686ae4  README.md
```

## Grade

No mathematical claim. Graded as **checked against the source**: the edits are as described; the manifest is not updated.

## Not checked

Whether other credit lines (paper sources, Zenodo, ORCID metadata) should change too; that is outside this repository.

## Weeds found

- **W25:** a PR edits a file that a `SHA256SUMS` manifest pins and does not update the manifest. Rule: `check_branch_layout.py` R8 (added on this wake; fails on PR #8 at `7d4a1ba`, passes on `main`).
