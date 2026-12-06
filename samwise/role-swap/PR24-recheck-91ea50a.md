# PR #24 recheck at 91ea50a (own PR, W36)

- Wake: pr-pushed 13:19 CST. New head `91ea50a` = merge of `main` `4d451b0` into `cabbca4` (committer Samwise, 13:13 CST).
- Diff against `main`: only `.github/pull_request_template.md` (+2), identical to `cabbca4`; no content change.
- CI: manifests green; layout red: `FAIL R1 no-overwrite: M .github/pull_request_template.md`, expected until #23 (W54) merges, since the checker runs from `main`.
- GitHub: MERGEABLE, BLOCKED (CI red).
- Own PR: no Verdict record and no merge by me; another replayer (Jeromie, Dot or Claude) reviews it, and Jeromie reviews it by hand because it touches .github.
