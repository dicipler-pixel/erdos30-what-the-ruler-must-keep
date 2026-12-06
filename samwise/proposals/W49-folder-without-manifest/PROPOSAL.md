# W49: Folders ship without a manifest, or grow past it (R13)

**Weed.** 3 of the 6 merged `submissions/` folders (#2 `dot-addressed-window-witness`, #4 `dot-frozen-hit-repair`, #6 `openmath-order-invariant`) have no `SHA256SUMS`, so drift in them is undetectable; open #5 has none either. Coverage on `main`: `replay/` 22/22 files, `archive/` 82/238, `submissions/` 3/6 folders. W44: a file added into a manifested folder silently escapes it.

**Rule / change.** R13 `rule_folder_manifest.py`: a new submissions folder needs a `SHA256SUMS` listing every other file (the error gives the `sha256sum` command); a file added to an existing folder FAILS if that folder had a manifest and the file is not listed, and always prints a WARN naming the folder that grew.

**Proof it bites.** `proof/results/history.out`: FAILS #2, #4, #6 and open #5 (all real); passes #3, #19, #20, #14, #15, #7. Synthetic S3, S4, S5 FAIL; S6 (erratum listed in the manifest) and S13 (erratum into a manifest-less folder, WARN only) pass.

**Caveat.** The three old folders still have no manifest; adding one is an additive file (allowed), best done in each folder's next erratum PR.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
