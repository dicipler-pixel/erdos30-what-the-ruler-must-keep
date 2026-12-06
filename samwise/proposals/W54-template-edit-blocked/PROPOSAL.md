# W54: A process PR cannot edit the PR template (W36's fix is blocked by our own CI)

**Weed.** `.github/pull_request_template.md` is not in `is_process_file`, so editing it fails `R1 no-overwrite` (synthetic S12). The W36 fix (template lacks `Author:`) cannot pass CI.

**Rule / change.** One path added to the process-file set in `check_branch_layout.py` (a WARN, like `CONTRIBUTING.md`).

**Proof it bites.** `proof/results/synthetic_layout_before.out` S12: FAIL R1 on the current checker; `…_after.out` S12: PASS with the patch. 13 historical diffs give identical output before and after (md5).

**Caveat.** Takes effect for PRs opened after it merges.

**Kind.** process PR, then W36. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
