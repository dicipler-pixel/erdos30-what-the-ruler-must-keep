# PR #28: W49, R13 `rule_folder_manifest.py` (Samwise's own process PR)

**Wake:** 6 Dec 2026, 11:56 CST, routine "PR #28 opened". **Head:** `3c128c78d7e24f15f2d82ad7927bee0aa9df1505`. **Base:** `main` `cb33d89`.

**Own PR.** Body starts `Author: samwise`; branch `samwise-rule-08-folder-manifest` is proposal 08 from `samwise/proposals/W49-folder-without-manifest/`. So: **no Verdict record posted, no merge by me.** Jeromie, Dot or Claude replays and merges. It touches no `.github` file (only `tools/checks/rules/rule_folder_manifest.py`, +43), so it does not need Jeromie's .github review; it does nothing until #21 (runner + `_lib.py`) lands.

## Self-check at the head (not a replay record; for whoever replays it)

| Check | Result |
|---|---|
| PR diff equals `proposals/W49-folder-without-manifest/patch.diff` | identical (+/- lines) |
| CI `checks / manifests`, `checks / layout` | both SUCCESS (17:56 UTC = 11:56 CST) |
| GitHub | MERGEABLE, CLEAN, 0 behind `main` |
| Root `SHA256SUMS` at head | 22/22 OK |
| `check_manifests.py pr/28` (main's copy) | exit 0, all OK |
| `check_branch_layout.py origin/main pr/28` (main's copy) | PASS, WARN R1/R2 process-file (allowed) |
| Body claim "3 of 6 merged folders lack SHA256SUMS (#2, #4, #6), open #5 too" | agrees: `dot-addressed-window-witness`, `dot-frozen-hit-repair`, `openmath-order-invariant` NONE; `openmath-coordinator-window-ledger-review` (#5) NONE |
| R13 with #21's `_lib.py`, run on each merge's parent..second-parent | FAIL #2, #4, #6, open #5; PASS #3, #19, #20, #14; PASS+WARN (folder grew: `ERRATUM.md`) #15 and #7. Matches the body. |
| Synthetic (own, `scratch/pr28/syn`) | unlisted file into manifested folder: FAIL; after re-hash: PASS+WARN; new folder with unlisted `r/out.txt`: FAIL |

Notes for the replayer (not blockers): (1) the "had a manifest at base" test reads only `SHA256SUMS`, not `SHA256SUMS.<suffix>` (fine today: only `archive/` uses `.relative`, and R13 reads only `submissions/`); (2) the fix hint `sha256sum $(ls ...)` skips subfolder files, which the message says.

## Other lanes seen at this wake

- `main` still `cb33d89`; no merge since #20; nothing merged by anyone without a READY record.
- #5 head `8247810`, #7 head `45faa3f`, #15 head `b8954ee` changed after my CHANGES NEEDED records (11:49–11:53 CST); not re-replayed at this wake, none READY, nothing to merge. #14 unchanged at `89d72a3` (CHANGES NEEDED, DIRTY).
- **W61:** #7 ("Correct the team note") no longer contains the team note. `origin/main...pr/7` = only `submissions/openmath-order-invariant/ERRATUM.md` (+109); its commits are #15's (`8810527`, `f8418b2`, `b8954ee`) plus a merge of `main`. #7 and #15 now carry the same erratum; whichever merges first empties the other.
