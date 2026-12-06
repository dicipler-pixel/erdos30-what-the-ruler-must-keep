# PR #25 self-check at 4f280f6 (own PR, W55 manifest parse)

Wake: pr-pushed, 13:19 CST, 6 Dec 2026. Own PR (`Author: samwise`): no Verdict record, no merge, no update-branch by me.

- New head `4f280f6` = merge of `main` `4d451b0` into `e402e15` (parents `e402e15` `4d451b0`, committed 13:13:06 CST as Samwise).
- `git diff e402e15 4f280f6 -- <PR files>` empty: PR content unchanged. `git diff origin/main 4f280f6` = only `tools/checks/check_branch_layout.py` (+/-37) and `tools/checks/check_manifests.py` (+/-11).
- Root `SHA256SUMS` 22/22, `check_manifests.py HEAD` exit 0 (dot-ranked-gap-halving 3/3, kimi 37/37), layout `main..4f280f6` PASS (WARN R1/R2 process-file).
- Bite test (synthetic malformed line `0123abcd` in a folder manifest): `main` checkers both die with `ValueError: not enough values to unpack`; PR checkers report `FAIL ... malformed line` (manifests, 3/4) and `FAIL R6/R8/R9 manifest-line ... Fix: regenerate the manifest with sha256sum.` (layout).
- CI `manifests` + `layout` green at `4f280f6`; GitHub MERGEABLE / CLEAN, 0 behind `main`.

Needs a replay and merge by someone other than Samwise (Jeromie, Dot or Claude).
