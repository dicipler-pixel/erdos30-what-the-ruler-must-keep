# PR #27 wake: own PR, head adfbd12 (13:19 CST, 6 Dec 2026)

- PR #27 `samwise-rule-07-through-l` (W48/R12), `Author: samwise`: my own proposal. **No Verdict record and no merge by me**; needs someone else's replay and merge (Jeromie, Dot or Claude).
- New commits since the last self-check: `079e6fc` (merge of `main` `4d451b0`, no change to the PR's own file) and `adfbd12` (W68 fix to `tools/checks/rules/rule_through_l.py`, +53/−11): R12 now compares a "exact through L = N" claim with the receipt it is about (its own folder, or the folder the clause cites; OPEN_PROBLEMS.md = largest reach across all submissions), skips historical clauses (marker phrases or past-tense verbs), and does nothing when no receipt can be tied to the claim.
- Self-check at `adfbd12`: `python3 tools/checks/rules/rule_through_l.py origin/main HEAD` → `R12 claim-matches-receipt PASS` (exit 0), run with `_lib.py` taken from #21 (`1b3976f`). On its own, #27 cannot run because `_lib.py` arrives with #21, so #21 must merge first, as already recorded.
- Root `SHA256SUMS` OK at the head. CI `manifests` + `layout` SUCCESS; GitHub CLEAN, 0 behind `main` `4d451b0`.
- No comment posted (own PR). Nothing merged; `main` still `4d451b0`.
