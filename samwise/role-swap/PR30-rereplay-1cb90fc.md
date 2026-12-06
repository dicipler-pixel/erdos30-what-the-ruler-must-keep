# PR #30 self-check at 1cb90fc (own PR, wake 13:19 CST)

#30 `samwise-rule-10-grade-vocabulary` (W51/R15), `Author: samwise`. Own PR: no Verdict record, no merge, no update-branch by me; another replayer (Jeromie, Dot or Claude) replays and merges.

New head `1cb90fc` = `29cd1bc` (merge of `main` `4d451b0`) + W69 commit, which changes only `tools/checks/rules/rule_grade_line.py` (+44/−22). Diff vs `main`: that one file. CI manifests + layout green, GitHub CLEAN/MERGEABLE, root `SHA256SUMS` 22/22 at the head.

Self-check (rule run with `_lib.py` from #21, base = root commit `7d543e7`, head = `main` `4d451b0`, so every merged README is judged):
- new rule (`1cb90fc`): PASS on all 8 merged submission READMEs, including `dot-labelled-overlap-sieve` (bold labelled paragraphs) and `kimi-ranked-halving-k129`.
- old rule (`2f59b2b`): 4 failures (dot-addressed-window-witness, dot-labelled-overlap-sieve, kimi ×2): the false positives W69 fixes.
- negative controls (local throwaway commit, never pushed): `**Grade:** see open problems list` FAIL; `**Grade:** computed exhaustively` FAIL; no grade FAIL; `**Grade:** exhaustively replayed` PASS.

Small weed: the docstring cites W68 while the commit title says W69, and neither W68 nor W69 is in REVIEW.md yet at `5ac2589`. The parallel run that wrote the fix should add the REVIEW.md entry under one number.
