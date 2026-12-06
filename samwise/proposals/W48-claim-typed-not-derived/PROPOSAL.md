# W48: "exact through L = N" is typed twice and drifts (R12)

**Weed.** W8 recurred: `OPEN_PROBLEMS.md` said "exact through L = 22" while the staircase receipt reached L = 47 (`9eac104`) and L = 48 (`5e736f9`). Fixed by hand later (`f709be5`); nothing stops it at L = 49.

**Rule / change.** R12 `rule_through_l.py`: every `exact through L = N` in a tracked `.md` outside `archive/` and `samwise/` must equal the largest L in `submissions/*/receipt.jsonl` rows that carry `min`; a folder README may not grade a higher L than its own receipt.

**Proof it bites.** `proof/results/history.out`: FAILS `9eac104` (22 vs 47) and `5e736f9` (22 vs 48); passes `f709be5`, `1b876cb`, `6cbeb16`, current `main` and every open head. Synthetic S11 (L = 49 against receipts at 48) FAILS. It does not catch W22 (the held L = 48 claim at `f709be5`).

**Caveat.** Whole-tree rule: a future `receipt.jsonl` for another quantity with `min` rows would be compared too; rename or extend then.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
