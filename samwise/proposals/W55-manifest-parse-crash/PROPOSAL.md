# W55: Both checkers crash with a Python traceback on a malformed manifest line

**Weed.** A `SHA256SUMS` line without a name makes `check_branch_layout.py` and `check_manifests.py` die with `ValueError: not enough values to unpack`: red CI, but no file and no fix named. Four copies of the parser (three in the layout checker).

**Rule / change.** One `manifest_entries()` in the layout checker (R6/R8/R9 share it); `check_manifests.py` reports the line as a FAIL. Error text: `... is not '<sha256>  <name>'. Fix: regenerate the manifest with sha256sum.`

**Proof it bites.** `proof/results/synthetic_layout_before.out` S14 (traceback) vs `_after.out` S14 (named FAIL). Output of both checkers is byte-identical before and after on 13 historical diffs and on `main` (md5).

**Caveat.** None.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
