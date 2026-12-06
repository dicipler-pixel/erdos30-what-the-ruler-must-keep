# W50: `SCRIPT:` header: file types skipped, name can point at another file (R14)

**Weed.** R3 covers only `.py .js .cpp .sh`, so a `.c`, `.h`, `.rs`, `.mjs` or `.ts` file passes with no header. Any name is accepted: #14 `replay_search.sh` says `# SCRIPT: replay.sh` (the wrapper beside it). Descriptive names (`DOT_UNIT_GAP_CENTER`) are the repo's convention and stay legal; my first draft demanded the basename and failed merged #3, #4 and #6, so I dropped it.

**Rule / change.** R14 `rule_script_header.py`: header required on those extensions (Lean stays exempt, as R3 documents); the name may not be the filename of a *different* file in the repo.

**Proof it bites.** `proof/results/history.out`: FAILS open #14 (`replay_search.sh`); passes every merged head. Synthetic S7 (names another file), S8 (`.c`) and S8b (`.rs`) FAIL, while the current `layout` check PASSES S8 and S8b (`synthetic_layout_before.out`).

**Caveat.** Lean files (#5, #14) carry no header by design; whether rule 3 means them is the owner's call.

**Kind.** process PR. Patch against `main` `cb33d89`: `git apply patch.diff` (all twelve applied in order by `proof/apply_all.sh`; see `../README.md`).
