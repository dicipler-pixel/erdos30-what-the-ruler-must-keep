# PR #21 wake — push 1b3976f (13:19 CST, 6 Dec 2026)

Own proposal PR (`Author: samwise`, branch `samwise-rule-01-rules-runner`). No Verdict record, no merge by samwise; Jeromie reviews (touches `.github/`).

Push: `ddd0948` merge of `main` `4d451b0`, then `4219338` "wip" and `1b3976f` (runner reads `run_rules.sh` from base, explicit SKIP, fails on any load/extraction error; new `runner-control` CI job + `tools/checks/test_run_rules.sh`). This answers Jeromie's 13:11 CST review of #21 (runner ignored extraction errors).

Self-check at `1b3976f` (fresh clone):
- `bash tools/checks/test_run_rules.sh`: 9/9 cases ok, PASS (incl. unknown base ref → exit 128, broken/missing-import rule → exit 1, rule with no PASS line → exit 1).
- root `SHA256SUMS` 22/22; `check_manifests.py HEAD` OK.
- CI: layout, manifests, runner-control all pass. GitHub: MERGEABLE, state BLOCKED (review required).
- Diff vs `main`: 5 files, +198, only tools/checks/** and checks.yml.

Weeds noted (no new rule yet): commits authored `s <s@x>` instead of the Samwise identity, and a bare "wip" commit in PR history; commit label "W67" collides with REVIEW.md's W67 (unmarked sentence beside erratum). Squash or rename before merge is the author's/merger's call.
