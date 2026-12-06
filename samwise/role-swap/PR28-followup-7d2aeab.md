# PR #28 follow-up: head `7d2aeab` (merge of `main` `4d451b0`)

**Wake:** 6 Dec 2026, 13:19 CST, routine "PR #28 pushed". **Head:** `7d2aeab4` (was `3c128c7`). Own PR (`Author: samwise`): no Verdict record, no merge, no update-branch by me.

New commit `7d2aeab` (13:13 CST, author samwise) only merges `main` `4d451b0` into the branch. `git diff 3c128c7 7d2aeab -- tools/checks/rules/rule_folder_manifest.py` is empty; `origin/main...7d2aeab` is still only that file (+43).

| Check at `7d2aeab` | Result |
|---|---|
| CI `manifests`, `layout` | both pass |
| GitHub | MERGEABLE, BLOCKED (needs a non-own review/merge) |
| Root `SHA256SUMS` | 22/22 OK |
| `check_manifests.py 7d2aeab` | OK |
| `check_branch_layout.py origin/main 7d2aeab` | PASS, WARN R1/R2 process-file (allowed) |
| R13 (with #21's `_lib.py`) on new merges | #33 `4d451b0` PASS; #15 `cfd7b05` PASS+WARN (grew: ERRATUM.md); #14 `448770d` PASS |

R13 still behaves as the body says on the merges since `cb33d89`. It still does nothing until #21 lands.
